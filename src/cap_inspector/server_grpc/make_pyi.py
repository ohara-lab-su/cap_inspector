#!/usr/bin/env python
"""CapInspector の公開操作から3種類の gRPC クライアントの型宣言を生成する。"""

from pathlib import Path

import grpc_frame
from grpc_frame import get_device_proxy_entry
from grpc_frame.make_pyi import generate_client_pyi

from cap_inspector.server_grpc import CapInspectorClient


def main() -> None:
    """登録済みの非同期・同期クライアントと従来版の型宣言を各実装の隣に書き出す。"""
    server_grpc_dir = Path(__file__).resolve().parent
    package_dir = server_grpc_dir.parent
    grpc_frame_dir = Path(grpc_frame.__file__).resolve().parent

    entry = get_device_proxy_entry("CapInspector")
    for client, async_mode in (
        (entry.async_client_cls, True),
        (entry.sync_client_cls, False),
        (CapInspectorClient, False),
    ):
        module = client.__module__.split(".")[-1]
        generate_client_pyi(
            client_py=server_grpc_dir / f"{module}.py",
            client_class=client.__name__,
            ctrl_py=package_dir / "cap_inspector.py",
            ctrl_class="CapInspector",
            base_py=grpc_frame_dir / "grpc_client.py",
            base_class="GrpcClient",
            out_path=server_grpc_dir / f"{module}.pyi",
            ctrl_async=async_mode,
        )


if __name__ == "__main__":
    main()
