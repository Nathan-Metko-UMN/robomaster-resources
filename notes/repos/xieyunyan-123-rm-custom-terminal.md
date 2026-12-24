# RM-Custom-Terminal: RM2026 custom client and simulator for Windows, Nanjing University

<!-- source: https://github.com/xieyunyan-123/RM-Custom-Terminal -->
<!-- section: embedded/referee-ui -->
<!-- about: Windows build of Fudan's RM26_Client from Nanjing University, with one-click start, a local match simulator and an onboard bridge for Hikrobot H.264 video over VT03. -->

Windows build of Fudan University's RM26_Client, adapted at Nanjing University for developing and testing a RoboMaster custom client. It runs against a local match simulator and can show Hikrobot camera video sent over the VT03/VT13 video link. Video output on real hardware is reported as verified.

[Repository](https://github.com/xieyunyan-123/RM-Custom-Terminal) · C++ · Nanjing University · 2026 · license: not stated · last change 2026-11-23

## What you need

- Windows PC with PowerShell
- MSYS2 UCRT64 toolchain, located at `%USERPROFILE%\RMTools\msys64` on the author's PC
- Qt 6
- Protobuf
- Paho MQTT
- FFmpeg
- Python with venv and pip, for the simulator
- Image, audio and demo media files from Fudan's RM26_Client at the pinned commit
- For real video: Hikrobot camera, onboard computer, USB-to-TTL adapter, VT03 and VT13 video link modules, official player client

## Build and run

1. Check out Fudan's `ClearWei/RM26_Client` at commit `e291f2f65f5a5924509e4e2fe1b148ff9d4b24af`, then copy this repository's `RM26_Client` files over it. This supplies the missing media files.
2. Create a local `config.json` from `config.example.json`.
3. In PowerShell at the repository root, create the simulator environment: `python -m venv .\RM26_Client\sim\.venv`
4. Install the simulator: `& .\RM26_Client\sim\.venv\Scripts\python.exe -m pip install -e .\RM26_Client\sim`
5. Build the client: `powershell -NoProfile -ExecutionPolicy Bypass -File .\deployment\build-windows.ps1`
6. Double-click `Start-Local.cmd` to start the client, local MQTT service and match simulator, then open the simulator console at `http://127.0.0.1:8000/`.
7. For real camera video, follow `onboard/README.md` to apply the onboard bridge patch. Press F6 in the client to switch between the Hikrobot video and the main video link.
8. Double-click `Stop-Local.cmd` to stop. If an older copy is still running, use that copy's stop script first to free the ports.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/xieyunyan-123/RM-Custom-Terminal/blob/main/README.md) | Overview, local setup commands, video path and source of the missing media files |
| [`RM26_Client/`](https://github.com/xieyunyan-123/RM-Custom-Terminal/tree/main/RM26_Client) | Client source based on Fudan's project, plus the upstream MIT license and media authorization list |
| `RM26_Client/sim/` | Python match simulator, installed with pip |
| `deployment/README.md` | Deployment notes with further dependencies |
| `deployment/build-windows.ps1` | Windows build script |
| `deployment/start-same-pc-client.ps1` | Windows start script for the same-PC setup used with the real video link |
| `onboard/README.md` | Onboard video bridge patch and the steps to apply it |
| `tools/armcam_simulate.py` | Protocol simulation script for bench testing |
| [`Start-Local.cmd`](https://github.com/xieyunyan-123/RM-Custom-Terminal/blob/main/Start-Local.cmd) | One-click start for the client, MQTT service and simulator |
| [`Stop-Local.cmd`](https://github.com/xieyunyan-123/RM-Custom-Terminal/blob/main/Stop-Local.cmd) | One-click stop for the local services |

## Good to know

- Video path: the onboard bridge encodes Hikrobot frames as H.264 and writes them to the VT03 serial port as 0x0310 data. VT13 receives them, the official player client forwards them as MQTT `CustomByteBlock`, and this client decodes them.
- Reported settings on real hardware: color, full 4:3 view, effective 360x270, 8 FPS, 80 kbps, with a send limit of 50 packets per second. Latency and packet loss are not given.
- Defaults are MQTT at `127.0.0.1:3333` and robot ID 1.
- Fix made here: sentry health on the results page kept jumping to 0 because its validity was judged by a faster-updating match status timestamp. It now uses the last received health value.
- The author reports that, in the original deployment, three related tests passed and the health area stayed stable over 20 consecutive sampled frames on the results page.
- Upstream images, audio and demo media are not in this repository and must be fetched separately from the pinned Fudan commit.
- The build cache, Python environment and local configuration are not included, so a first run needs a full setup. The README gives no MSYS2 install steps or exact library versions and points to `deployment/README.md` for dependencies.
- The README says the upstream MIT license and media authorization list are kept in the client folder. GitHub shows no license for this repository, and the README states none for the added bridge and scripts.
- The repository was created and last changed on 2026-11-23. The README does not mention use in a match.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
