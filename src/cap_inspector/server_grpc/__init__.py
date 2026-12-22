"""CapInspector の gRPC クライアントを登録する。

このモジュールを読み込むと、共通の device_proxy_factory.DeviceProxy から
登録名 ``"CapInspector"`` を利用できる。省略時と ``async_mode=True`` では
AsyncCapInspectorClient、``async_mode=False`` では SyncCapInspectorClient を返す。
従来の CapInspectorClient も直接生成できる。
"""

from typing import TYPE_CHECKING, Any, Literal, overload, Optional, Union

from grpc_frame import register_device_proxy

from cap_inspector.server_grpc.async_client import AsyncCapInspectorClient
from cap_inspector.server_grpc.client import CapInspectorClient
from cap_inspector.server_grpc.server import cap_inspector_server
from cap_inspector.server_grpc.sync_client import SyncCapInspectorClient

register_device_proxy(
    "CapInspector",
    async_client_cls=AsyncCapInspectorClient,
    sync_client_cls=SyncCapInspectorClient,
    default_async_mode=True,
)

# grpc-frame 0.6.3 の Proxy 型生成は省略時の戻り型を同期に固定する。
# 実行時はフレームの関数をそのまま公開し、型検査時だけ登録の既定を示す。
if TYPE_CHECKING:
    @overload
    def DeviceProxy(
        device_class: Literal["CapInspector"],
        *args,
        async_mode: Optional[Literal[True]] = None,
        forward_logs: bool = True,
        **kwargs,
    ) -> AsyncCapInspectorClient: ...

    @overload
    def DeviceProxy(
        device_class: Literal["CapInspector"],
        *args,
        async_mode: Literal[False],
        forward_logs: bool = True,
        **kwargs,
    ) -> SyncCapInspectorClient: ...

    @overload
    def DeviceProxy(
        device_class: Literal["CapInspector"],
        *args,
        async_mode: Optional[bool] = None,
        forward_logs: bool = True,
        **kwargs,
    ) -> Union[AsyncCapInspectorClient, SyncCapInspectorClient]: ...

    @overload
    def DeviceProxy(device_class: str, *args, **kwargs) -> Any: ...
else:
    from grpc_frame import DeviceProxy as DeviceProxy
