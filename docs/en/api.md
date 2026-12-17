# API and configuration

[![en](https://img.shields.io/badge/lang-en-red.svg)](https://ohara-lab-su.github.io/cap_inspector/en/api.html) [![ja](https://img.shields.io/badge/lang-ja-yellow.svg)](https://ohara-lab-su.github.io/cap_inspector/ja/api.html)

[![GitHub](https://img.shields.io/badge/GitHub-repository-black)](https://github.com/ohara-lab-su/cap_inspector) [![GitHub Pages](https://img.shields.io/badge/GitHub-Pages-blue)](https://ohara-lab-su.github.io/cap_inspector/en/) [![Ohara Lab](https://img.shields.io/badge/Ohara-Lab-green)](https://ohara-lab-su.github.io/en/)

`CapInspector.inspect(mode)` performs frame acquisition and recognition, updates
the latest state, and returns a boolean for the selected mode. `is_open()`,
`is_closed()`, `is_safe()` and `get_status()` query the stored state without
reprocessing.

`get_image()` and `image_stream()` provide image access. The server exposes
public methods through `grpc_frame`; no per-method gRPC service implementation
is required.

Use `get_parameters()` to read settings, `set_parameters()` to update a subset,
or individual setters (`set_camera_id`, `set_bottle_rim_y`, `set_mm_to_PIXEL`,
`set_target_close_mm`, `set_target_open_mm`, `set_tolerance_mm`, `set_mode`).
The initial settings may be supplied to the constructor. `save_parameters()` and
`load_parameters()` support JSON-based configuration.

## DeviceProxy and typing

Importing `cap_inspector.server_grpc` registers `CapInspector` once.
`device_proxy_factory.DeviceProxy` delegates construction to the loaded provider.
The device registration and the caller's `async_mode` select the client.

| Construction | Client | Stub |
|---|---|---|
| `DeviceProxy("CapInspector")` or `async_mode=True` | `AsyncCapInspectorClient` | `async_client.pyi` |
| `DeviceProxy("CapInspector", async_mode=False)` | `SyncCapInspectorClient` | `sync_client.pyi` |
| `CapInspectorClient(...)` | `CapInspectorClient` | `client.pyi` |

The package includes `py.typed` and these stubs. After a public API change,
maintainers run `python -m cap_inspector.server_grpc.make_pyi` to regenerate all
three declarations through `grpc_frame.make_pyi`. Users can use them directly.

### DeviceProxy Factory return types

As described in the [user guide](guide.md), run `python -m cap_inspector.install-pyi`.
The module reads the gRPC registration and passes it to
`device_proxy_factory.make_pyi.update_device_stub`, introduced in Factory 0.0.2.
The generated `device_proxy_factory-stubs/core.pyi` maps the name and
`async_mode` to the dedicated clients in the table. Method signatures come
from the device package. Updating completion leaves runtime selection unchanged.
