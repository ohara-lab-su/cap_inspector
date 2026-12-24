# Changelog

[![en](https://img.shields.io/badge/lang-en-red.svg)](CHANGELOG.md) [![ja](https://img.shields.io/badge/lang-ja-yellow.svg)](CHANGELOG.ja.md)

[![GitHub](https://img.shields.io/badge/GitHub-repository-black)](https://github.com/ohara-lab-su/cap_inspector) [![GitHub Pages](https://img.shields.io/badge/GitHub-Pages-blue)](https://ohara-lab-su.github.io/cap_inspector/en/) [![Ohara Lab](https://img.shields.io/badge/Ohara-Lab-green)](https://ohara-lab-su.github.io/en/)

## v0.2.3 (2026-12-24)

- bugfix
  <!-- modified by K.NAKADA (kengo.nakada@gmail.com,kengo.nakada@mat.shimane-u.ac.jp) -->

## v0.2.2 (2026-12-22)

- Exposed the installed distribution version through the package
  `__version__` and `version.py`'s `version()`. Manage the version in
  pyproject.toml.
  <!-- modified by Kengo NAKADA (kengo.nakada@gmail.com) -->

- Added a type update entry point for the shared Factory using the existing
  device registration. Run `install-pyi.py` as a module or directly.
  <!-- modified by Kengo NAKADA (kengo.nakada@gmail.com) -->

## 0.2.1

### Critical fix for DeviceProxy Factory type completion

- Version 0.2.0 omitted `install-pyi.py`, so users could not run
  `python -m cap_inspector.install-pyi` to update Factory type completion.
  Version 0.2.1 includes the module and requires `device-proxy-factory>=0.0.2`.
- After upgrading, run the command once with your IDE's Python interpreter.
  It updates CapInspector return types and preserves other devices' declarations.
  Runtime registration, client selection and inspection behavior are unchanged.

[Upgrading from 0.2.0](docs/en/guide.md)

## 0.2.0

### DeviceProxy Factory support

- Importing `cap_inspector.server_grpc` registers `CapInspector` with gRPC.
  Inspection scripts and the viewer can use the same `DeviceProxy` entry point.
- `DeviceProxy("CapInspector")` returns an `AsyncCapInspectorClient`. Use
  `await` for inspection and configuration and `async for` for image streams.
  Pass `async_mode=False` to keep synchronous calls with `SyncCapInspectorClient`.
- Migrated five examples covering inspection, the GUI, JSON files, rim and scale
  calibration settings, and individual and bulk updates to the shared synchronous
  entry point. Both clients read and write JSON locally and stream images with results.
- Direct construction of `CapInspectorClient` remains available. Detection criteria,
  inspection decisions and server startup are unchanged.

### Packaging and typing

- Added dependencies on `grpc-frame>=0.6.0` and `device-proxy-factory`.
- Include `py.typed` and stubs for the synchronous, asynchronous and legacy clients.
  The legacy signatures now match the argument-free `is_open()` and `is_closed()`.

## 0.1.1

- Revised both READMEs and changelogs and documented recognition, inspection state,
  configuration and examples on Pages. Added API generation from docstrings and a
  PyPI publishing workflow. The tag retained package version 0.1.0.

## 0.1.0

### Changed

- Refined the recognition pipeline around explicit geometric, tilt, bottom-edge,
  and lift criteria to improve inspection stability and reproducibility and
  reduce lighting-related recognition errors; the goal is not merely to detect a
  different cap color.

- Replaced white-cap segmentation (low saturation and high value in HSV) with
  two-range red segmentation.
- Replaced the upper-center ROI and largest-candidate selection with full-frame
  processing of all external contours above the area threshold.
- Changed morphological processing from a 3 × 3 close–open sequence to a 5 × 5
  open–close sequence.
- Changed cap geometry measurements to use the rotated minimum-area rectangle,
  including its tilt, aspect ratio, and bottom edge.
- Replaced the calibrated closed-cap reference with a configured bottle-rim line
  and fixed pixel-to-millimeter conversion.
- Changed open inspection from a one-sided displacement threshold (at least 5 mm
  above the calibrated closed position) to a target-and-tolerance check (default
  3.5 ± 1.0 mm). Closed inspection uses a 0.5 ± 1.0 mm target. Both checks also
  require valid cap geometry.
- Centralized image acquisition and inspection in `inspect(mode)`; `is_open()`
  and `is_closed()` now read the latest inspection flags without acquiring
  another image.
- Removed the reference-cap calibration procedure from the inspection API.

### Added

- gRPC server and client integration, image retrieval and streaming, and local
  and remote GUI viewers.
- Runtime parameter update methods and JSON configuration persistence.
- English and Japanese documentation and examples for local and remote operation.

## 0.0.0

### Initial implementation

- Implemented white-cap detection within a configurable region of interest using
  HSV segmentation, morphology, and contour filtering.
- Added reference-cap calibration for position, dimensions, and angle, with
  pixel-to-millimeter conversion derived from the cap width.
- Added open and closed inspection against the calibrated reference, including
  angle and size checks for closed caps.
- Added camera access, status reporting, parameter management, and image streaming.
