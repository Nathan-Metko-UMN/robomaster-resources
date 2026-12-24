# PIP-Client-2027: custom operator client for RMUL, team PIP, season 2027

<!-- source: https://github.com/PIP-AlgorithmGroup/PIP-Client-2027 -->
<!-- section: embedded/referee-ui -->
<!-- about: Qt 6.12 / C++20 operator client by team PIP for RMUL 2027 with MQTT, HEVC video and custom controller input; HUD telemetry is not connected yet. -->

Desktop operator client by team PIP for the RoboMaster 2027 protocol V1.0.0. It receives HEVC video over UDP, sends keyboard, mouse and custom controller input over MQTT, and draws an RMUL HUD. Pre-release v0.4.0-rc.1: match telemetry is not connected to the HUD, and RMUC is a placeholder page.

[Repository](https://github.com/PIP-AlgorithmGroup/PIP-Client-2027) · C++ · PIP (Beijing University of Technology) · 2027 · license: Apache-2.0 · last change 2026-11-26

## What you need

- Windows or Ubuntu PC (discrete GPU not required)
- C++20 compiler matching the Qt kit: MinGW or MSVC on Windows, GCC or Clang on Ubuntu
- CMake 3.25+
- Qt 6.12.0 exactly, with Quick Controls 2, SVG, ShaderTools and GuiPrivate headers
- Qt MQTT 6.12.0 and Qt SerialPort 6.12.0
- Protobuf 3.20.3 (same version for protoc and runtime)
- FFmpeg 7.x shared development SDK
- Ubuntu: EGL headers, for example libegl1-mesa-dev
- Wired (RJ45) network link carrying both MQTT and UDP video

## Build and run

1. To try it without building, download the Windows or Ubuntu package from the GitHub Releases page, tag `v0.4.0-rc.1`.
2. To build, install Qt 6.12.0 with the listed modules. Set `CMAKE_PREFIX_PATH` to the kit; if installed separately, set `PIP_MQTT_ROOT`, `PIP_SERIALPORT_ROOT` and `Qt6ShaderTools_DIR`.
3. Install Protobuf 3.20.3 with the same toolchain under `third_party/installed/<Windows or Linux>/protobuf-3.20.3`, or set `PIP_PROTOBUF_ROOT`.
4. Install the FFmpeg 7.x shared SDK and set `PIP_FFMPEG_ROOT` to the prefix holding `include`, `lib` and `bin`. CMake does not download dependencies.
5. Open the root `CMakeLists.txt` in CLion or Qt Creator, use build folder `build/windows/qt612-debug` or `build/linux/qt612-debug`, and run `PIPClient`.
6. Run the tests with `ctest --test-dir <build folder> --output-on-failure`. The GUI tests need the Qt `offscreen` plugin.
7. Choose RMUL on the welcome page and press Esc. Set network card, local IPv4, MQTT address and port, then pick side and robot type; the client maps the robot ID, saves and connects.
8. Turn on video by hand in settings. Set the custom controller serial port, then enable keyboard and mouse output and complete the input check. Output is off by default each match.

## Where things are

| Path | What is there |
|---|---|
| `docs/README.md` | Index of all documents |
| `docs/protocol/protocol_2027.md` | 2027 custom client protocol notes |
| `docs/development/local_integration.md` | Connection setup and local acceptance test |
| `docs/modules/data_pipeline.md` | Data link entry points, configuration limits and how to add new data |
| `docs/modules/video_receiver.md` | UDP HEVC video: setup, dependencies and limits |
| `docs/modules/serial_controller.md` | Custom controller serial port and forwarding |
| `docs/modules/keyboard_mouse_input.md` | Keyboard and mouse input, with platform limits |
| `docs/validation/video/gpu_pipeline.md` | GPU video path and its validation |
| `docs/releases/v0.4.0-rc.1.md` | Release notes: changes and what was verified |
| [`proto/`](https://github.com/PIP-AlgorithmGroup/PIP-Client-2027/tree/main/proto) | Folder named for the Protobuf message definitions |
| [`src/`](https://github.com/PIP-AlgorithmGroup/PIP-Client-2027/tree/main/src) | Source code folder |
| [`CMakeLists.txt`](https://github.com/PIP-AlgorithmGroup/PIP-Client-2027/blob/main/CMakeLists.txt) | Build entry point for both IDEs |

## Good to know

- The RMUL HUD has health cards for robots 1, 3 and 7, timer, control, barrel heat, minimap and economy. Fields without data show as unknown, and the minimap is only a static image.
- Custom controller input uses serial frames with command `0x0311`, forwarded to MQTT `CustomControl`. Default is 921600 baud, 8N1, no flow control; payload is at most 60 bytes. Old commands are not buffered while MQTT is offline.
- Controller commands are parsed locally but not forwarded while settings or the self-check are open.
- Video is presented on its own thread through Qt RenderControl/QRhi, so it keeps updating when the GUI is busy. This covers Windows D3D11 and OpenGL on Windows and Ubuntu; other paths fall back to the normal Qt loop.
- CMake rejects any Qt version other than 6.12.0. The code uses private Qt headers, so changing the Qt build means recompiling and retesting. Distribution packages of FFmpeg 6 or 8 cannot be used.
- Tested on Windows D3D11/OpenGL and WSLg OpenGL. Not yet tested on real hardware: Intel/AMD integrated GPUs, hybrid graphics, native Ubuntu VAAPI, driver recovery and runs of several hours.
- The README gives no latency or frame rate results. It points to the video receiver document for the limits of its statistics and of exact UDP packet loss counts.
- The in-app update check exists only on the development branch, not in v0.4.0-rc.1. Portable builds are updated by hand.
- The repository is Apache-2.0, but the README lists Qt MQTT as GPL-3.0-only or commercial. Check those terms before distributing a build. The README is in Chinese.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
