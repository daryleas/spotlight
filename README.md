# Spotlight

<p align="center">
  <img src="icon/icon.png" width="120" alt="Spotlight icon"/>
</p>

> **Lightweight screen spotlight for Windows. No bloat, no data collection.**

🌐 [spotlight-pi-gold.vercel.app](https://spotlight-pi-gold.vercel.app) &nbsp;·&nbsp; 🇪🇸 [Leer en Español](README.es.md)

---

## What is it?

Spotlight is a minimal tool that dims your screen and highlights the area around your cursor — useful for presentations, screen recordings, or simply focusing on a specific area.

It lives quietly in your system tray and only runs when you need it.

## Why Spotlight?

Spotlight is built around two ideas:

- **Lightweight** — a single small executable that only runs when you open it. No background service, no auto-start, no bundled extras.
- **Private** — fully offline. No network requests, no telemetry, no account, no login.

**Your data stays on your machine. Always.**

## Features

- 🔦 Smooth spotlight effect that follows your cursor
- 🖱️ Resize the spotlight on the fly with `Alt + Scroll`
- ⌨️ Press `Esc` to deactivate instantly
- 🗂️ Lives in the system tray — only runs when you open it
- 🪶 Minimal resource usage

## Controls

| Action           | How                          |
| ---------------- | ---------------------------- |
| Toggle spotlight | Left-click the tray icon     |
| Deactivate       | `Esc`                        |
| Resize           | `Alt + Scroll`               |
| Quit             | Right-click tray icon → Quit |

## Installation

### Option A — Download the executable (recommended)

No Python required. Just download and run.

1. Go to the [Releases](../../releases) page
2. Download `Spotlight.exe` from the latest release
3. Double-click `Spotlight.exe` — a tray icon will appear in the system tray (you may need to click the `^` arrow on the taskbar to find it)
4. Left-click the tray icon to toggle the spotlight on/off

<p align="center">
  <img src="docs/tray.en.png" alt="Double-click Spotlight.exe, click the tray icon, and use Quit to close" width="520"/>
</p>

### Option B — Run from source

For developers or users who prefer to run the Python script directly.

**Requirements:** Windows 10 / 11 · Python 3.10+

```bash
pip install -r requirements.txt
python spotlight.py
```

**Build the executable yourself:**

```bash
pip install -r requirements-dev.txt
python create_icon.py
pyinstaller --noconsole --onefile --name Spotlight --icon=spotlight.ico --add-data "icon;icon" spotlight.py
# output: dist/Spotlight.exe
```

## Configuration

Open `spotlight.py` and edit the config section at the top:

```python
RADIUS      = 50    # initial spotlight radius in pixels
RADIUS_MIN  = 20    # minimum radius
RADIUS_MAX  = 400   # maximum radius
RADIUS_STEP = 10    # resize step per scroll tick
DIM_ALPHA   = 190   # overlay darkness (0 = invisible, 255 = solid)
```

## Security

Spotlight was reviewed for user safety. Here is exactly what it does and does not do:

|                      | What the code does                                                                                                                                      |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Keyboard hook        | Uses a global keyboard listener only to detect `Esc` and track `Alt` state. Other key events are ignored immediately; nothing is stored or transmitted. |
| Mouse hook           | Uses a global mouse listener only for the scroll wheel delta while `Alt` is held and the spotlight is active. No cursor positions are stored.           |
| `ctypes` / Win32 API | Used exclusively to keep the overlay window on top and make it click-through. No system calls beyond that.                                              |
| Network              | **Zero** network activity. No connections, no requests, ever.                                                                                           |
| Disk writes          | **None** during normal operation.                                                                                                                       |

> ⚠️ **Antivirus note:** Some antivirus software may flag Spotlight as suspicious because `pynput` uses the same low-level Windows hooks (`SetWindowsHookEx`) that keyloggers use. This is a false positive. Since Spotlight is fully open source, you can verify every line of code yourself before running it.

## Privacy

Spotlight runs **100% locally**.

- No internet connection required
- No data collected or transmitted
- No analytics, telemetry, or tracking of any kind
- No account needed

## License

MIT — free to use, modify, and distribute. See [LICENSE](LICENSE).

The executable bundles LGPL-licensed runtime dependencies such as PySide6 and pynput. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
