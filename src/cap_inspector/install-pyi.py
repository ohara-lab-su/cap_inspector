"""共通 DeviceProxy が返す CapInspector の同期・非同期クライアント型を更新する。

導入後、補完を使う Python で python -m cap_inspector.install-pyi を実行する。
実行中の Python から出力先を決定し、他機器の型宣言を保持する。
パッケージのインストールや機器接続は行わない。
"""

# modified by K.NAKADA (kengo.nakada@gmail.com,kengo.nakada@mat.shimane-u.ac.jp)
import sys
from pathlib import Path


def main() -> None:
    """CapInspector の既存登録から型を更新する。"""
    if not __package__:
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

    from device_proxy_factory.make_pyi import update_device_stub
    from grpc_frame import get_device_proxy_entry

    import cap_inspector.server_grpc

    update_device_stub("CapInspector", get_device_proxy_entry("CapInspector"))


if __name__ == "__main__":
    main()
