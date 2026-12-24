# Custom_Client: Qt 6 operator terminal with local simulator, team not stated, RM2027

<!-- source: https://github.com/rgzrj/Custom_Client -->
<!-- section: embedded/referee-ui -->
<!-- about: Windows Qt 6/QML/C++ operator client for RM2027 with a video HUD and Python simulator; local simulation and playback only, with no official protocol connected. -->

A Windows-first operator client by GitHub user rgzrj that draws a HUD over video: team health, gold, pitch and yaw, muzzle speed, projectile allowance and map. It works with local video files and a Python simulator only. Real RM2027 referee data, video link and robot control are not connected.

[Repository](https://github.com/rgzrj/Custom_Client) · C++ · 2027 · license: not stated · last change 2026-10-13

## What you need

- Windows PC
- Qt 6.9 or newer with Qt Multimedia
- MinGW build that matches the Qt install
- CMake
- Ninja
- Python, for the simulator and image tools
- Optional: wired USB camera or capture card for the operator picture

## Build and run

1. Install Qt 6.9+ with Multimedia, MinGW, CMake and Ninja. The launcher looks in `D:\Qt6` by default.
2. Double-click `run-terminal.cmd`. It builds the client on first run if no executable exists.
3. If Qt is elsewhere, add `-QtRoot "D:\OtherQt"`. After code changes, close the client and run `.\run-terminal.cmd -Build`.
4. To play a local file: `.\run-terminal.cmd -Video "D:\videos\test clip.mp4"`.
5. For simulated data, start the Python simulator in a second terminal as described in `simulator/README.md`, then run `.\run-terminal.cmd -Build -SimUdpVideo -SimMqtt`.
6. In the start panel choose a local simulation preset, or the offline rehearsal entry (`Ctrl+Shift+O`), which needs no network. `F1` reopens the panel.
7. To test, set `-DRM27_TEST_VIDEO="<full sample path>"` when configuring CMake, then run `ctest --test-dir build-gui --output-on-failure`.
8. To make a portable ZIP: `powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\package-windows.ps1`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/rgzrj/Custom_Client/blob/main/README.md) | Setup, start panel, HUD behavior and tests, in Chinese |
| [`run-terminal.cmd`](https://github.com/rgzrj/Custom_Client/blob/main/run-terminal.cmd) | Development launcher that sets Qt paths, builds and starts the client |
| [`CMakeLists.txt`](https://github.com/rgzrj/Custom_Client/blob/main/CMakeLists.txt) | Build definition |
| [`src/`](https://github.com/rgzrj/Custom_Client/tree/main/src) | C++ source; `src/core/input_mapping.*` holds the action and key table |
| [`qml/`](https://github.com/rgzrj/Custom_Client/tree/main/qml) | QML interface |
| [`simulator/`](https://github.com/rgzrj/Custom_Client/tree/main/simulator) | Python simulator for local referee data and fault cases, with its own README |
| [`tests/`](https://github.com/rgzrj/Custom_Client/tree/main/tests) | Tests run through CTest |
| [`scripts/`](https://github.com/rgzrj/Custom_Client/tree/main/scripts) | `package-windows.ps1` builds the portable ZIP and `check-windows-package.ps1` checks it |
| [`tools/`](https://github.com/rgzrj/Custom_Client/tree/main/tools) | Includes `prepare_robot_photos.py`, which makes the HUD robot drawings |
| [`pitcure/`](https://github.com/rgzrj/Custom_Client/tree/main/pitcure) | Robot images (folder name is misspelled in the repository); HUD versions are in `pitcure/hud/` |
| [`CLAUDE.md`](https://github.com/rgzrj/Custom_Client/blob/main/CLAUDE.md) | Project rules, protocol confirmation status and Chinese change notes |

## Good to know

- Not usable in a match as is: the RM2027 addresses, ports, MQTT topics, QoS and UDP video packet format were unconfirmed when the README was written, and the formal link preset is a placeholder.
- Default loopback ports: 39001 referee data, 39002 UDP probe, 39003 local MPEG-TS decode test, 39004 MQTT. These are project test ports, not official ones.
- Commands are locked in simulation and playback modes by `evaluateCommand()`, not just by disabled buttons. Open panels and dialogs also block commands.
- Referee data expires after 600 ms. The display grades data age at 300, 800 and 1500 ms, but those grades do not loosen the command lock.
- H.264 playback was checked with the author's own sample. H.265 and the official video link are untested.
- The muzzle speed gauge tops out at 16 m/s for the hero and 24 m/s for other robots. The README calls these project display settings, not official values.
- Settings are saved in `connection.ini` with a `.bak` copy. A damaged file is set aside and the backup is restored. The app does not change Windows network settings.
- The README describes a portable ZIP that needs no Qt or Python, but says it must still be checked on a PC without Qt. The text does not confirm that a release has been uploaded.
- No license is stated, so ask the author about reuse terms before copying code. Official rule PDFs are not included.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
