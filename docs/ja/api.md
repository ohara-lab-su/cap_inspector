# APIと設定

[![en](https://img.shields.io/badge/lang-en-red.svg)](https://ohara-lab-su.github.io/cap_inspector/en/api.html) [![ja](https://img.shields.io/badge/lang-ja-yellow.svg)](https://ohara-lab-su.github.io/cap_inspector/ja/api.html)

[![GitHub](https://img.shields.io/badge/GitHub-repository-black)](https://github.com/ohara-lab-su/cap_inspector) [![GitHub Pages](https://img.shields.io/badge/GitHub-Pages-blue)](https://ohara-lab-su.github.io/cap_inspector/ja/) [![Ohara Lab](https://img.shields.io/badge/Ohara-Lab-green)](https://ohara-lab-su.github.io/)

`CapInspector.inspect(mode)` がフレーム取得と画像認識を実行し、直近の状態を更新して指定モードの真偽値を返します。
`is_open()`、`is_closed()`、`is_safe()`、`get_status()` は保持済みの状態を参照し、再認識しません。

`get_image()` と `image_stream()` は画像を提供します。gRPC公開は `grpc_frame` が担当し、個別のgRPCサービス実装は不要です。

設定取得は `get_parameters()`、一括変更は `set_parameters()`、個別変更は `set_camera_id`、
`set_bottle_rim_y`、`set_mm_to_PIXEL`、`set_target_close_mm`、`set_target_open_mm`、
`set_tolerance_mm`、`set_mode` を使用します。コンストラクタ引数は初期値です。
JSON保存・読込には `save_parameters()` と `load_parameters()` を使用します。

## DeviceProxy と型情報

`cap_inspector.server_grpc` が `CapInspector` を登録します。
`device_proxy_factory.DeviceProxy` は読み込み済みの登録元に生成を委ねます。
同期方式は機器の登録と呼び出し時の `async_mode` で決まり、利用側で再登録する必要はありません。

| 生成方法 | クライアント | 型宣言 |
|---|---|---|
| `DeviceProxy("CapInspector")` または `async_mode=True` | `AsyncCapInspectorClient` | `async_client.pyi` |
| `DeviceProxy("CapInspector", async_mode=False)` | `SyncCapInspectorClient` | `sync_client.pyi` |
| `CapInspectorClient(...)` | `CapInspectorClient` | `client.pyi` |

配布物には `py.typed` と上記の型宣言を含めます。開発時に公開操作を変更した場合は、
`python -m cap_inspector.server_grpc.make_pyi` で `grpc_frame.make_pyi` を呼び出し、
3クライアントの宣言を再生成します。通常の利用時にこの操作は不要です。
共通 Factory で登録名から戻り型を推論できる範囲は、Factory 側の型情報に依存します。

Factory 0.0.1 の `core.pyi` では、`"CapInspector"` の引数省略時と
`async_mode=False` の戻り型が従来の `CapInspectorClient` です。
IDE がこの宣言を参照すると、実際に選ばれるクライアントと補完候補が異なる場合があります。
機器側の `from cap_inspector.server_grpc import DeviceProxy` には上表に対応する型宣言があります。
