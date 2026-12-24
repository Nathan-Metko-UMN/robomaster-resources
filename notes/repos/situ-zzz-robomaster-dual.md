# RoboMaster Dual: third-party desktop client for DT07 and VT13 remotes (v1.4.0)

<!-- source: https://github.com/Situ-zzz/RoboMaster-Dual -->
<!-- section: embedded/referee-ui -->
<!-- about: Unofficial Windows and Ubuntu client for DT07 and VT13 remotes with keyboard and mouse control, VT13 USB video, automatic device routing and command-line protocol tools. -->

Unofficial Windows x64 and Ubuntu client that puts keyboard and mouse control, VT13 USB video and device status in one window. It is operator-side software, not robot firmware. Written by GitHub user Situ-zzz; no team or season is stated. Version 1.4.0 has packaged releases.

[Repository](https://github.com/Situ-zzz/RoboMaster-Dual) · Python · license: MIT · last change 2026-11-28

## What you need

- DT07 remote (USB `fff0:0008`), VT13 remote (USB `2ca3:1020`), or both; video needs the VT13
- Windows x64, or Ubuntu x64 (tested on 26.04.1 in an X11 virtual machine)
- Python 3.12 or newer; not needed for the Windows portable build
- PySide6-Essentials 6.12.0 (Qt Quick / QML)
- pyserial for the control links
- PyUSB and PyAV for receiving and decoding HEVC video
- Ubuntu: X11 or XWayland with XInput 2.1+ for mouse capture
- Ubuntu: internet access and `sudo` rights for the first install

## Build and run

1. Windows, no Python: download the v1.4.0 portable ZIP from the GitHub release, extract everything, and start `RoboMaster-Dual.exe`.
2. Windows from source: run `python -m venv .venv-qt`, then `.\.venv-qt\Scripts\python.exe -m pip install -r requirements.txt`, then `.\.venv-qt\Scripts\python.exe -m robomaster_dual gui`.
3. Ubuntu: as a normal desktop user run `bash install-ubuntu.sh`, then `bash launch.sh`. If told you were added to the `dialout` group, log out and back in, then replug the devices.
4. Close other clients using the same serial ports. `python -m robomaster_dual ports` lists ports; `diagnose` checks the setup. Replace `python -m robomaster_dual` with `RoboMaster-Tools.exe` (portable) or `bash launch.sh` (Ubuntu).
5. To set ports by hand: `python -m robomaster_dual gui --profile auto --dt07-port COM3 --vt13-port COM4`.
6. In the window, press `F9` to connect video, `Esc` to open settings, `F8` to start or stop control, and `F10` for full screen.
7. To try the interface without hardware: `python -m robomaster_dual gui --demo --no-video`.
8. To build the Windows portable version: `powershell -ExecutionPolicy Bypass -File packaging/windows/build.ps1`. Output goes to `dist/windows/RoboMaster-Dual-Windows-x64/`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Situ-zzz/RoboMaster-Dual/blob/main/README.md) | Setup, shortcuts, command-line examples, device table and known limits (Chinese) |
| `docs/PROTOCOL.md` | DT07 protocol details |
| `docs/VT13_PROTOCOL.md` | VT13 protocol details |
| [`robomaster_dual/`](https://github.com/Situ-zzz/RoboMaster-Dual/tree/main/robomaster_dual) | Python package shared by Windows and Ubuntu |
| [`install-ubuntu.sh`](https://github.com/Situ-zzz/RoboMaster-Dual/blob/main/install-ubuntu.sh) | Installs dependencies, creates `.venv-qt`, sets device permissions, adds a menu entry |
| [`launch.sh`](https://github.com/Situ-zzz/RoboMaster-Dual/blob/main/launch.sh) | Starts the client on Ubuntu and accepts the command-line subcommands |
| `packaging/windows/README-build.md` | Windows build instructions |
| `packaging/windows/build.ps1` | Script that builds the Windows portable version |
| `packaging/windows/vendor/` | USB user-space libraries with source, checksums and licenses |
| [`requirements.txt`](https://github.com/Situ-zzz/RoboMaster-Dual/blob/main/requirements.txt) | Python dependencies |
| [`NOTICE.md`](https://github.com/Situ-zzz/RoboMaster-Dual/blob/main/NOTICE.md) | Third-party sources and redistribution notes |

## Good to know

- Not an official client. The author says the protocol work is based on analysis of the official client's behavior. The README does not say whether it is allowed at competitions, so check the rules first.
- Automatic routing uses the DT07 for control when present and the VT13 as backup. Video always comes from the VT13. The old link is stopped and released before the new one starts.
- Both control links default to 961200 baud, 8N1. DT07 frames are 22 bytes with header `0x5A`; VT13 frames are 26-byte DUML with header `0x55`. VT13 video arrives on USB interface 0, bulk IN `0x81`.
- Control is released on lost focus, minimizing, resizing, opening settings, link faults and exit, plus a 250 ms input watchdog. A sent release frame does not prove the wireless receiver got it.
- Slow machines or software rendering can trip the 250 ms watchdog while decoding video and switching pages. Control then has to be started again.
- Native Wayland cannot capture relative mouse motion, so control will not start there. Ubuntu checks were done only in an X11 virtual machine, with offline video.
- Local display defaults to at most 540p at 30 FPS; options go up to 1080p, original size and 60 FPS. These settings do not change the remote's encoding.
- Supported keys are W S A D Shift Ctrl Q E R F G Z X C V B, plus mouse motion, left and right buttons and wheel. No latency measurements are given, and test files are not included.
- Project code is MIT. Qt/PySide, FFmpeg/PyAV and the USB libraries keep their own licenses; keep the bundled license files and notices when sharing the portable build.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
