# cap_inspector

[![en](https://img.shields.io/badge/lang-en-red.svg)](https://ohara-lab-su.github.io/cap_inspector/en/index.html) [![ja](https://img.shields.io/badge/lang-ja-yellow.svg)](https://ohara-lab-su.github.io/cap_inspector/ja/index.html)

[![GitHub](https://img.shields.io/badge/GitHub-repository-black)](https://github.com/ohara-lab-su/cap_inspector) [![GitHub Pages](https://img.shields.io/badge/GitHub-Pages-blue)](https://ohara-lab-su.github.io/cap_inspector/en/) [![Ohara Lab](https://img.shields.io/badge/Ohara-Lab-green)](https://ohara-lab-su.github.io/en/)

A Python package for inspecting bottle-cap opening states using contour
geometry, tilt and bottom-edge position, with explicit numerical lift
tolerances. Its purpose is stable, reproducible inspection with fewer failures
under varying illumination. The project considers both red and black caps; the
current color-segmentation implementation is configured for red caps.

## Documentation structure

- **User guide:** camera setup, detection algorithm, acceptance criteria and
  configuration.
- **API guide:** responsibilities and usage of inspection, status, imaging,
  parameters and gRPC.
- **Examples:** local and remote inspection, GUI and JSON settings.
- **Generated Python API:** class and method reference generated from source docstrings.

```{toctree}
:maxdepth: 2
:caption: Contents

guide
api_guide
api
examples
api/modules
```

## Version history

DeviceProxy Factory support began in v0.2.0. Use `"CapInspector"` to select
a synchronous or asynchronous gRPC client. Both use the same inspection
criteria as local operation. Version 0.2.1 restores the missing module for
updating Factory type completion.

[Upgrade from 0.2.0 and enable type completion](en/guide.md)
