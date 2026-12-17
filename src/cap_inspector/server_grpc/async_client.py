"""CapInspector の非同期 gRPC クライアント。"""

import asyncio
import json
from pathlib import Path

from grpc_frame.grpc_client import AsyncGrpcClient


class AsyncCapInspectorClient(AsyncGrpcClient):
    """CapInspector の非同期クライアント。

    検査や設定の結果を await で受け取る。画像配信は async for で読み取る。

    Args:
        host: gRPC サーバーのアドレス。
        port: サーバーの待受ポート番号。
        grpc_options: gRPC チャネルの設定。省略時の受信上限は 16 MiB。
    """

    def __init__(self, host="127.0.0.1", port=50051, grpc_options=None):
        if grpc_options is None:
            grpc_options = (("grpc.max_receive_message_length", 16 * 1024 * 1024),)
        super().__init__(host, port, grpc_options=grpc_options)

        # Describe で結合された通常の RPC より、配信と利用側のファイル操作を優先する。
        for name in ("image_stream", "save_parameters", "load_parameters"):
            self.__dict__.pop(name, None)

    async def save_parameters(self, filename: str):
        """サーバーの現在値を利用側の JSON ファイルに保存する。

        Args:
            filename: 利用側の保存先。既存ファイルは上書きする。

        Returns:
            dict: 保存した設定値。
        """
        parameters = await self.get_parameters()
        await asyncio.to_thread(
            Path(filename).write_text,
            json.dumps(parameters, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        return parameters

    async def load_parameters(self, filename: str):
        """利用側の JSON ファイルからサーバーの検査条件を変更する。

        Args:
            filename: 利用側の設定ファイルのパス。

        Returns:
            dict: 変更後にサーバーが返した設定値。
        """
        content = await asyncio.to_thread(Path(filename).read_text, encoding="utf-8")
        parameters = json.loads(content)
        return await self.set_parameters(parameters)

    def image_stream(self, jpeg_quality: int = 85, interval_sec: float = 0.1):
        """画像を連続取得し、サーバーの検査状態をフレームごとに更新する。

        Args:
            jpeg_quality: JPEG の画質（0～100）。
            interval_sec: フレーム送信後の待ち時間（秒）。

        Returns:
            JPEG バイト列（image）、合否（is_safe）、理由（reason）を含む
            辞書を順に受け取る非同期イテレーター。
        """
        stream = self.stream_call("image_stream", jpeg_quality, interval_sec)
        return self._image_stream_iterate(stream)

    @staticmethod
    async def _image_stream_iterate(stream):
        # 同期ストリームの受信待ちでイベントループを止めない。
        end = object()
        while True:
            item = await asyncio.to_thread(next, stream, end)
            if item is end:
                return
            yield item
