# 使用例

[![en](https://img.shields.io/badge/lang-en-red.svg)](https://ohara-lab-su.github.io/cap_inspector/en/examples.html) [![ja](https://img.shields.io/badge/lang-ja-yellow.svg)](https://ohara-lab-su.github.io/cap_inspector/ja/examples.html)

[![GitHub](https://img.shields.io/badge/GitHub-repository-black)](https://github.com/ohara-lab-su/cap_inspector) [![GitHub Pages](https://img.shields.io/badge/GitHub-Pages-blue)](https://ohara-lab-su.github.io/cap_inspector/ja/) [![Ohara Lab](https://img.shields.io/badge/Ohara-Lab-green)](https://ohara-lab-su.github.io/)

実行用スクリプトは `examples/` にあります。使用前に各スクリプトの `HOST`、`PORT`、カメラ設定を環境に合わせて変更してください。

## ローカル検査

```python
from cap_inspector import CapInspector

inspector = CapInspector(current_mode="closed")
passed = inspector.inspect("closed")
print(passed, inspector.is_closed(), inspector.is_open())
inspector.release()
```

## gRPCサーバーとクライアント

カメラ側で `python examples/server_example.py`、
クライアント側で `python examples/client_example.py` を実行します。
`SyncCapInspectorClient` から遠隔検査と状態取得を利用できます。

## GUI

サーバー起動後に `python examples/gui_client.py` を実行します。これは運用用の遠隔ビューアーです。
ローカルビューアーと `CapInspector.run()` はテスト用です。

## パラメータ管理

`examples/parameter_client.py` はJSON設定の同期、
`examples/set_parameters_client.py` は個別・一括設定を示します。
設定例は `examples/cap_inspector_parameters.json` を参照してください。

## 同期で開栓を検査する

[接続先を設定](guide.md)してサーバーを起動します。次の例では従来の同期呼び出しを保ち、
`inspect("opened")` の判定と直近の状態を表示します。

```python
# from cap_inspector import CapInspectorClient
# from cap_inspector.server_grpc import DeviceProxy
import cap_inspector.server_grpc  # noqa: F401
from device_proxy_factory import DeviceProxy

# client = CapInspectorClient("127.0.0.1", 50051)
client = DeviceProxy("CapInspector", "127.0.0.1", 50051, async_mode=False)
result = client.inspect("opened")
print(result, client.is_open(), client.get_status())
```

## 設定の変更と保存

次は上の同期クライアントを使う続きです。`examples/roi_client.py` では瓶の基準線（px）と
換算係数（px/mm）を変更します。JSON は利用側の作業ディレクトリに保存されます。
`examples/parameter_client.py` は同じ名前のファイルを読み込み、サーバーに反映してから
現在値で上書きします。付属の設定例を使う場合は `examples/` で実行してください。

```python
client.set_parameters({
    "BOTTLE_RIM_Y": 275,
    "MM_TO_PIXEL": 4.0,
    "TARGET_CLOSE_MM": 0.5,
    "TARGET_OPEN_MM": 3.5,
    "TOLERANCE_MM": 1.0,
})
print(client.get_parameters())
client.save_parameters("cap_inspector_parameters.json")
```

## 非同期で閉栓を検査する

`async_mode` を省略すると非同期になります。クライアントの生成は通常の呼び出しです。

```python
import asyncio

import cap_inspector.server_grpc
from device_proxy_factory import DeviceProxy


async def main():
    client = DeviceProxy("CapInspector")
    passed = await client.inspect("closed")
    print(passed, await client.get_status())


asyncio.run(main())
```

## JPEG 画像と判定を受け取る

上の `main()` でクライアント生成後に次の処理を実行すると、配信の最初の1件を表示できます。
`image_stream()` は各フレームで検査状態を更新します。他の利用者と同じサーバーを共有する場合、
状態取得の結果にも影響します。同期クライアントでは `for` を使います。

```python
async for item in client.image_stream():
    print(len(item["image"]), item["is_safe"], item["reason"])
    break
```
