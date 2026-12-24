# CustomClient-RM27: custom operator client in Godot and .NET, PnX (HKUST Guangzhou), 2027

<!-- source: https://github.com/PnX-HKUSTGZ/CustomClient-RM27 -->
<!-- section: embedded/referee-ui -->
<!-- about: Custom RoboMaster 2027 operator client for Windows and Ubuntu with MQTT referee data, HEVC video, an adjustable HUD, a relay between PCs and a demo mode. -->

Desktop client by team PnX that replaces the official RoboMaster 2027 player client on the operator PC. It exchanges MQTT messages with the referee system, shows the HEVC video link, and changes HUD widgets by robot type. The README gives no record of match use.

[Repository](https://github.com/PnX-HKUSTGZ/CustomClient-RM27) · C# · PnX (Hong Kong University of Science and Technology, Guangzhou) · 2027 · license: not stated · last change 2026-12-14

## What you need

- Windows 11 x64 or Ubuntu 24.04 x86_64; a separate build kit covers Ubuntu 22.04 and 24.04
- .NET 8 SDK, 8.0.428 or later recommended
- Godot 4.7.2 .NET (`4.7.2.stable.mono`), GL Compatibility renderer
- Video decoding: CUDA, VAAPI, D3D11VA or software fallback
- Only to rebuild the video library on Windows: x64 MinGW-w64 GCC, `mingw32-make`, Python 3, CMake 3.22+
- Only to rebuild the video library on Ubuntu: `g++`, `make`, Python 3, CMake, `pkg-config`, `libva-dev`, `libdrm-dev`

## Build and run

1. Install the .NET 8 SDK and Godot 4.7.2 .NET, then set the `GODOT_PATH` environment variable to the Godot executable.
2. Build with the prebuilt video library: `.\tools\build.ps1` on Windows or `bash tools/build.sh` on Linux.
3. Optional check: `.\tools\verify.ps1` runs the build, unit tests, Godot import and a headless scene test. `dotnet test RmClient.sln` runs only the C# unit tests.
4. Start in demo mode, the default, with simulated data (PowerShell): `& $env:GODOT_PATH --path "src\RmClient.App"`.
5. Connect live as red robot 3, primary PC: `& $env:GODOT_PATH --path "src\RmClient.App" -- --mqtt --mqtt-client-id=3 --role=primary --relay-port=13333`. Set the server with `--mqtt-host` and `--mqtt-port`.
6. Add a second PC: start the client with `-- --role=secondary --relay-host=<primary IP> --relay-port=13333 --video-port=3335`.
7. Change saved settings with the `P` key or in `config/client_settings.json` (exported builds use `user://config/`). Options after `--` override them for one run.
8. Make an Ubuntu 24.04 installer: `bash tools/package-ubuntu.sh --version 0.1.0`. It produces a `.deb` and a `.tar.gz` that need no Godot or .NET; start the installed client with `rm-client`.

## Where things are

| Path | What is there |
|---|---|
| `src/RmClient.App/` | Godot front end: main HUD, 10 function panels, robot-specific widgets, video link wrapper |
| `src/RmClient.Core/` | Global state, event bus, command checks, HUD slot definitions, settings model; no Godot dependency |
| `src/RmClient.Transport/` | MQTT and Protobuf code, relay between PCs, custom binary messages, simulated data source, peripherals |
| `src/RmClient.Native/rm_video/` | C++ Godot extension that receives and decodes HEVC video; its README covers packet headers and troubleshooting |
| [`proto/`](https://github.com/PnX-HKUSTGZ/CustomClient-RM27/tree/main/proto) | Four `.proto` files for RM2027 protocol V1.0.0 |
| `src/RmClient.App/scripts/Bootstrap/StartupOptionsResolver.cs` | Parser for all startup options |
| `docs/architecture.md` | Project architecture |
| `docs/operator-guide.md` | Operator guide with detailed controls |
| `docs/custom-protocol-spec.md` | Specification of custom graphics and binary messages |
| `src/RmClient.Utilities/CameraCalibration/` | Circle-grid camera calibration from live video or a video file, with an example project |
| [`tests/`](https://github.com/PnX-HKUSTGZ/CustomClient-RM27/tree/main/tests) | Unit tests for Core, Transport and CameraCalibration, plus Godot scene tree self-test notes |
| [`tools/`](https://github.com/PnX-HKUSTGZ/CustomClient-RM27/tree/main/tools) | Build, verification and Ubuntu packaging scripts, HEVC test sender, WSL2 test scripts |

## Good to know

- No license is stated for the repository. It contains LGPL notes for the prebuilt video library, which uses FFmpeg. Ask the team before reusing the code.
- The client covers all 32 MQTT messages of RM2027 protocol V1.0.0: 9 sent by the client and 23 received. Check the protocol version against your season's rules before use.
- The MQTT client ID must match the robot: red 1 or 3 to 9, blue 101 or 103 to 109. IDs 2 and 102 are reserved. An invalid ID turns MQTT off.
- Video arrives as HEVC over UDP port 3334. The README claims low latency but gives no measured delay or frame rate.
- On one robot, only the primary PC connects to the referee system. Secondary PCs get state over a local TCP relay and send commands through the primary. Different robots can share map marks and state over the LAN.
- HUD elements can be dragged and resized, and the upper left and upper right telemetry slots change with robot type. Official custom graphics commands `0x0310` and `0x0311` are supported.
- Core and Transport do not depend on Godot, so the protocol code could be reused with another interface.
- The project is new: created 2026-11-26, last changed 2026-12-14, example package versions 0.1.0 and 0.1.1. The README lists no known problems.
- Interface text and project documents are the stated exception to the English-only rule for code and comments, so expect to translate them. The README mentions no English interface.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
