#!/usr/bin/env python
"""gRPC経由のキャップ開閉判定例。"""
# from cap_inspector import CapInspectorClient
# from cap_inspector.server_grpc import DeviceProxy
import cap_inspector.server_grpc  # noqa: F401
from device_proxy_factory import DeviceProxy

HOST = "10.170.10.55"
PORT = 50051

if __name__ == "__main__":
    # camera = CapInspectorClient(HOST, PORT)
    camera = DeviceProxy("CapInspector", HOST, PORT, async_mode=False)
    try:
        camera.start_camera()
        print("parameters:", camera.get_parameters())
        # 基準線とmm換算係数は事前に設定した値を使用する。
        # 必要ならset_parameters()またはload_parameters()で変更する。
        camera.set_parameters({"mode": "opened"})
        print("OPEN:", camera.inspect(), camera.is_open(), camera.get_status())
        camera.set_parameters({"mode": "closed"})
        print("CLOSE:", camera.inspect(), camera.is_closed(), camera.get_status())
    finally:
        camera.stop_camera()
        camera.close()
