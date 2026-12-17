# Examples

[![en](https://img.shields.io/badge/lang-en-red.svg)](https://ohara-lab-su.github.io/cap_inspector/en/examples.html) [![ja](https://img.shields.io/badge/lang-ja-yellow.svg)](https://ohara-lab-su.github.io/cap_inspector/ja/examples.html)

[![GitHub](https://img.shields.io/badge/GitHub-repository-black)](https://github.com/ohara-lab-su/cap_inspector) [![GitHub Pages](https://img.shields.io/badge/GitHub-Pages-blue)](https://ohara-lab-su.github.io/cap_inspector/en/) [![Ohara Lab](https://img.shields.io/badge/Ohara-Lab-green)](https://ohara-lab-su.github.io/en/)

The `examples/` directory contains executable scripts. Adjust the `HOST`, `PORT`
and camera settings in each script before use.

## Local inspection

```python
from cap_inspector import CapInspector

inspector = CapInspector(current_mode="closed")
passed = inspector.inspect("closed")
print(passed, inspector.is_closed(), inspector.is_open())
inspector.release()
```

## gRPC server and client

Run `python examples/server_example.py` on the camera host and `python
examples/client_example.py` on the client. The client uses
`SyncCapInspectorClient`, which exposes remote inspection and state queries.

## GUI

Run `python examples/gui_client.py` after starting the server. This is the
remote operational viewer. The local viewer and `CapInspector.run()` are for
testing.

## Parameters

`examples/parameter_client.py` demonstrates JSON synchronization, while
`examples/set_parameters_client.py` demonstrates individual and bulk parameter
updates. See `examples/cap_inspector_parameters.json` for a configuration
sample.

## Synchronous open-cap inspection

[Configure the server](guide.md) and start it. This example keeps synchronous
calls and displays the result of `inspect("opened")` and the latest status.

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

## Change and save settings

Continue with the synchronous client above. `examples/roi_client.py` changes the
rim position (px) and scale (px/mm). The JSON file is saved in the client's
working directory. `examples/parameter_client.py` loads the file, applies it to
the server and overwrites it with current values. Run it from `examples/` to use
the bundled file.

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

## Asynchronous closed-cap inspection

Omitting `async_mode` selects the asynchronous client. Construct it without `await`.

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

## Receive JPEG data and results

Inside `main()`, after creating the client, use this loop to report the first
item. Each frame updates the inspection state, which affects other clients
reading the same server's status. Use `for` with a synchronous client.

```python
async for item in client.image_stream():
    print(len(item["image"]), item["is_safe"], item["reason"])
    break
```
