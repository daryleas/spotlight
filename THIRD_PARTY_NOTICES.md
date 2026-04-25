# Third-party notices

Spotlight's own source code is licensed under the MIT License. The Windows executable also bundles third-party runtime components:

| Component | License | Purpose |
| --- | --- | --- |
| PySide6, PySide6_Addons, PySide6_Essentials, shiboken6 | LGPL-3.0-only OR GPL-2.0-only OR GPL-3.0-only | Qt bindings and runtime UI libraries |
| pynput | LGPLv3 | Global keyboard and mouse listeners |
| six | MIT | Compatibility dependency used by pynput |

PyInstaller is used only as a build tool. It is distributed under GPLv2-or-later with a special exception for bundled applications.

The bundled LGPL components are unmodified. Spotlight's source code and build instructions are provided so users can inspect, rebuild, and modify the application and its dependency set.
