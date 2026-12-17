# User guide

[![en](https://img.shields.io/badge/lang-en-red.svg)](https://ohara-lab-su.github.io/cap_inspector/en/guide.html) [![ja](https://img.shields.io/badge/lang-ja-yellow.svg)](https://ohara-lab-su.github.io/cap_inspector/ja/guide.html)

[![GitHub](https://img.shields.io/badge/GitHub-repository-black)](https://github.com/ohara-lab-su/cap_inspector) [![GitHub Pages](https://img.shields.io/badge/GitHub-Pages-blue)](https://ohara-lab-su.github.io/cap_inspector/en/) [![Ohara Lab](https://img.shields.io/badge/Ohara-Lab-green)](https://ohara-lab-su.github.io/en/)

## DeviceProxy Factory setup and type completion

### 1. Choose an installation or upgrade path

Use Python 3.10 or later. Completion requires cap_inspector 0.2.1 or later
and device-proxy-factory 0.0.2 or later. Updating only the Factory leaves
cap_inspector 0.2.0 without the type update module. Choose one path below.

#### When both versions are available from your package index

For a new installation, run the following command. pip also installs the
required Factory dependency.

```bash
pip install cap_inspector
```

To upgrade an existing pip installation of 0.2.0 or earlier, run this command.

```bash
pip install --upgrade "cap_inspector>=0.2.1"
```

(upgrade)=
#### Installing or upgrading from local wheels

If your package index lacks either release, put both wheel files in one
directory and run the following command there. pip may still need your
configured index for other dependencies.

```bash
pip install --upgrade ./device_proxy_factory-0.0.2-py3-none-any.whl ./cap_inspector-0.2.1-py3-none-any.whl
```

#### Verify the installation

Check the `Version` and `Location` fields for both packages. Once the required
versions are installed in the interpreter used by your IDE, subsequent
type updates only require step 2.

```bash
python -m pip show cap_inspector device-proxy-factory
```

### 2. Update type completion

For IDE completion of the shared `DeviceProxy` return type, run the following
command once after installation, using the Python interpreter selected in
your IDE. pip does not run this step automatically.

```bash
python -m cap_inspector.install-pyi
```

This updates only CapInspector types and preserves other devices' declarations.
Repeat the command if the registration changes or you use another Python
environment. Server restarts and inspections require no type update.

Run it from any directory without arguments or paths. It writes return types
to `device_proxy_factory-stubs/core.pyi` for the selected Python interpreter.
The update needs no camera or server and does not reinstall packages.

### 3. Verify the return type in your IDE

Enter this code in the editor and inspect the inferred type of `client`.
Running it connects to the server. You can check completion without running it.

```python
import cap_inspector.server_grpc
from device_proxy_factory import DeviceProxy

client = DeviceProxy("CapInspector")
```

The expected type is `AsyncCapInspectorClient` by default and with
`async_mode=True`. With `async_mode=False`, expect `SyncCapInspectorClient`.
See the [API and typing table](api.md). Keep both imports in your application.
Importing `cap_inspector.server_grpc` registers the device in that process.

If the module is missing, check that your IDE and command use the same
Python interpreter and that cap_inspector includes `install-pyi.py`.
If `update_device_stub` cannot be imported, check that the installed
Factory version is at least 0.0.2.

## Starting the server and connecting

The source tree includes `examples/`.

Check `HOST`, `PORT` and `camera_id` in `examples/server_example.py` on the camera
host and run `python examples/server_example.py`. The default listener at
`127.0.0.1:50051` accepts local clients only. For remote access, configure the
listener and each client's destination separately. Check `HOST` in each script.
The [sync and async examples](examples.md) assume a local server.

## Purpose and operating conditions

The inspection algorithm aims to improve stability and repeatability by
combining candidate segmentation with geometric validation and explicit cap-lift
thresholds. A fixed camera viewpoint and a configured bottle-rim reference are
required. This is not an illumination-invariant detector; thresholds and
lighting must be validated for each installation. Although the project also
addresses black caps, the present `_detect_cap()` implementation segments
**red** regions only. Black-cap detection must not be assumed to be implemented
by the red HSV thresholds.

## Recognition pipeline

1. Convert the BGR image to HSV; combine the red ranges H=0–10 and H=170–180
   (S=120–255, V=70–255).
2. Apply morphological opening and closing with a 5×5 kernel, then extract
   external contours. Ignore contours with an area of 500 pixels² or less.
3. Fit `cv2.minAreaRect()` to each remaining contour; require a tilt under 3°
   and a width/height ratio between 2.3 and 2.8.
4. Find the two lowest vertices of the rotated rectangle and average their
   vertical coordinates to estimate the cap bottom.
5. Compute `lift_mm = (BOTTLE_RIM_Y - cap_bottom_y) / MM_TO_PIXEL`.
6. Test the closed target (0.5±1.0 mm) and opened target (3.5±1.0 mm)
   independently, also requiring valid geometry.

These are default parameters, not universal mechanical tolerances. Set the
reference line and scale for the camera geometry. The implementation evaluates
multiple qualifying contours and stores the last qualifying contour as the
representative result; the complete set is available from `get_detections()`.

## Inspection lifecycle

`inspect(mode)` captures one frame and updates both state flags. `is_open()`,
`is_closed()`, `is_safe()` and `get_status()` read stored results without
capturing another frame. When no qualifying cap is detected, the inspection
fails. The mode accepts `closed` and `opened`; the legacy alias `open` is
normalized to `opened`.

## Configuration

Use `get_parameters()` to inspect the current settings, `set_parameters({...})`
or individual setters to update them, and `save_parameters(path)` /
`load_parameters(path)` for JSON persistence. The gRPC client implements file
persistence on the **client** machine.
