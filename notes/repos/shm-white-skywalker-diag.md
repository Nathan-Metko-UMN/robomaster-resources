# SkyWalker diagnostic console: Qt 6 plotting and parameter tool for SirinLink V2 robots

<!-- source: https://github.com/SHM-white/skywalker_diag -->
<!-- section: tools/debugging -->
<!-- about: Qt 6 app that plots, records and replays SirinLink V2 telemetry, edits parameters and shows 14 sentry motor states in 3D; real serial tests are pending. -->

Qt 6 / QML app that plots robot variables live, edits runtime parameters, records and replays CSV, and shows 14 sentry motor states on a 3D model. It builds and starts on Linux; serial tests with a real robot are still pending. The team is not named.

[Repository](https://github.com/SHM-white/skywalker_diag) · C++ · license: not stated · last change 2026-12-19

## What you need

- Qt 6.8 LTS recommended, 6.5 minimum; CI uses 6.8.3
- Qt modules: Quick, QuickControls2, QuickDialogs2, SerialPort, Quick 3D
- CMake 3.21 or newer, a C++17 compiler, Ninja for most examples
- Windows, Linux or macOS desktop; Android 9 or newer on ARM64
- For real hardware: firmware with the two-way SirinLink V2 diagnostic service on UART7
- Serial link at 921600 baud (default) or 115200, 8N1, no flow control
- Android serial: USB OTG with DAPLink, CH34x or USB CDC-ACM
- Android build: JDK 17, SDK platform 35, Build Tools 35.0.0, NDK 26.1.10909125
- Only to regenerate 3D meshes: Python 3, NumPy and the rm_sentry_sim repository

## Build and run

1. Linux: `cmake -S . -B build-linux -G Ninja -DCMAKE_BUILD_TYPE=Release -DCMAKE_PREFIX_PATH="$HOME/Qt/6.8.3/gcc_64"`, then `cmake --build build-linux --parallel` and `./build-linux/skywalker_diag`.
2. Windows, in a developer PowerShell: `cmake -S . -B build-msvc -G "Visual Studio 17 2022" -A x64 "-DCMAKE_PREFIX_PATH=C:\Qt\6.8.3\msvc2022_64"`, then `cmake --build build-msvc --config Release --parallel`.
3. Still on Windows, add the Qt kit's `bin` folder to PATH and start `.\build-msvc\Release\skywalker_diag.exe`. `cmake --install` can collect the app and its Qt files in one folder.
4. Without compiling: if a GitHub Actions Build run has a current artifact, download `skywalker-diag-windows-x64`, unzip it and run `bin/skywalker_diag.exe`.
5. Try it without hardware: on the connection page choose the built-in simulated device, which offers 16 variables, and connect. The example view selects the first 8 at 100 Hz.
6. Real robot: choose desktop serial (USB serial on Android), refresh, pick the port and the baud rate used by the firmware, then connect and check the protocol version and catalog hash.
7. Set a rate for each variable in 5 Hz steps and apply the subscription. Orange marks changes that are not applied yet.
8. To record, choose a folder and start. Each session gets `telemetry.csv`, `rx.bin` and `metadata.json`; the replay page opens the CSV at 0.25x to 4x speed.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SHM-white/skywalker_diag/blob/main/README.md) | Build, connection, recording, UDP and MCP instructions (Chinese) |
| [`docs/protocol.md`](https://github.com/SHM-white/skywalker_diag/blob/main/docs/protocol.md) | SirinLink V2 fields, status codes, paging, timeouts and file formats |
| [`src/protocol/`](https://github.com/SHM-white/skywalker_diag/tree/main/src/protocol) | COBS, CRC32, framing, messages and the protocol client |
| [`src/transport/`](https://github.com/SHM-white/skywalker_diag/tree/main/src/transport) | Desktop and Android serial, simulated device, CSV replay, session handling |
| [`src/model/`](https://github.com/SHM-white/skywalker_diag/tree/main/src/model) | Variable and parameter models, view configuration, CSV format, recorder |
| [`src/ui/`](https://github.com/SHM-white/skywalker_diag/tree/main/src/ui) | App controller, plot drawing and chassis geometry in C++ |
| [`src/mcp/`](https://github.com/SHM-white/skywalker_diag/tree/main/src/mcp) | Local MCP server for AI clients |
| [`qml/`](https://github.com/SHM-white/skywalker_diag/tree/main/qml) | App pages and shared controls; interface text is Chinese |
| [`configs/example_view.json`](https://github.com/SHM-white/skywalker_diag/blob/main/configs/example_view.json) | Example view with variable selection and plot settings |
| [`assets/chassis/`](https://github.com/SHM-white/skywalker_diag/tree/main/assets/chassis) | Converted 3D sentry models in low-detail and CAD versions |
| [`tools/bake_chassis_meshes.py`](https://github.com/SHM-white/skywalker_diag/blob/main/tools/bake_chassis_meshes.py) | Regenerates the 3D meshes from rm_sentry_sim |
| [`.github/workflows/build.yml`](https://github.com/SHM-white/skywalker_diag/blob/main/.github/workflows/build.yml) | CI builds for Linux, Windows, macOS, Android and iOS |

## Good to know

- Not yet verified per the README: real serial link, long recordings, reconnect after unplugging, smooth drawing, starting the Windows build and use on physical phones. 16 channels at 100 Hz is a design goal, not a measurement.
- The robot firmware is not included. The app cannot switch firmware from VOFA, log or off mode to SirinLink, so another robot must implement the protocol in `docs/protocol.md` first.
- Bandwidth: 8 four-byte values at 100 Hz need 160 kbit/s for samples alone, too much for 115200 baud. The protocol also caps all channels together at 8000 values per second.
- The 3D page fits one sentry: 4 steering and 4 drive motors, big yaw, small yaw, pitch, 2 friction wheels and a feeder wheel. Channel names such as `swerve.steer0_angle` are fixed, so another robot needs matching names or code changes.
- Parameter writes last only at runtime: the device side does not support save or load. The app sends no motion commands and does no firmware updates, authentication or encryption.
- A read-only UDP JSON source on `127.0.0.1:9870` plots up to 64 numeric or boolean fields without SirinLink. It has no recording or parameter editing, and conflicts with PlotJuggler if both use that port.
- An optional MCP server at `http://127.0.0.1:19870/mcp` lets AI clients read telemetry and parameters. It is off and read-only by default; with write access enabled, any program on the same computer can use it.
- iOS has no USB serial support, only simulation and replay, and the default IPA is unsigned. Default Android packages get a new temporary signature per build, so one cannot update another.
- No license is stated, so ask the author about reuse terms. The repository was created on 2026-12-12 and last changed on 2026-12-19.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
