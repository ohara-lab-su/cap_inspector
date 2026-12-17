"""共通 DeviceProxy が返す CapInspector の同期・非同期クライアント型を更新する。

導入後、補完を使う Python で python -m cap_inspector.install-pyi を実行する。
実行中の Python から出力先を決定し、他機器の型宣言を保持する。
パッケージのインストールや機器接続は行わない。
"""

from grpc_frame import get_device_proxy_entry

import cap_inspector.server_grpc  # CapInspector を gRPC に登録する。


if __name__ == "__main__":
    from device_proxy_factory.make_pyi import update_device_stub

    name = "CapInspector"
    entry = get_device_proxy_entry(name)
    update_device_stub(name, entry)
