# RoboMasterClientWMJ: Unity operator client with offline mock server, WMJ (NWPU), 2026

<!-- source: https://github.com/dfcyyyds/RoboMasterClientWMJ -->
<!-- section: embedded/referee-ui -->
<!-- about: Unity 2022.3 operator client from WMJ (NWPU) with a match mode, an offline mode using a C++ mock server, and NVIDIA NVDEC decoding of H.264/H.265 video on Linux. -->

Custom operator client in Unity (C#) by team WMJ of Northwestern Polytechnical University. It shows live video and match data and has a robot type selection screen. Match mode connects to the referee system; simulation mode runs a local MQTT broker and a C++ mock server that streams test video. The README reports no use in a real match.

[Repository](https://github.com/dfcyyyds/RoboMasterClientWMJ) · C# · WMJ (Northwestern Polytechnical University) · 2026 · license: not stated · last change 2026-08-06

## What you need

- Ubuntu 22.04+ recommended (main development and test system)
- Unity 2022.3.x or later
- NVIDIA GPU with NVDEC support
- NVIDIA proprietary driver
- mosquitto and mosquitto-clients (MQTT broker)
- ffmpeg (video encoding in the mock server)
- CMake, make and a C++ compiler for the mock server

## Build and run

1. Install dependencies: `sudo apt update`, then `sudo apt install mosquitto mosquitto-clients ffmpeg`.
2. Build the mock server: `cd MockServerCpp/build`, `cmake ..`, `make`. The result is `MockServerCpp/build/mock_server`.
3. Open the project in the Unity Editor, open `Assets/Scenes/MainScene.unity` and press Play. A mode selection panel appears first.
4. Offline test: choose simulation mode (the button is in Chinese). The client starts mosquitto and `mock_server`, copies the `.avi` files to `MockServerCpp/run/`, and loops video to local port 3334.
5. Wait a moment for the picture to appear in the video link area of the main screen.
6. Match use: set the referee system address in `GameParamsConfig`, then choose match mode. No local processes are started.
7. If something fails, read `Log/DebugLog.txt`; broker and mock server lines are tagged `[mosquitto]` and `[mock_server]`. Separate logs are in `MockServerCpp/run/`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/dfcyyyds/RoboMasterClientWMJ/blob/master/README.md) | Features, requirements, build steps, both modes and logging (Chinese) |
| [`Assets/`](https://github.com/dfcyyyds/RoboMasterClientWMJ/tree/master/Assets) | Unity project content, including the main scene `Assets/Scenes/MainScene.unity` |
| [`MockServerCpp/`](https://github.com/dfcyyyds/RoboMasterClientWMJ/tree/master/MockServerCpp) | C++ mock server: test `.avi` videos, build folder, run folder with logs |
| [`run_process.sh`](https://github.com/dfcyyyds/RoboMasterClientWMJ/blob/master/run_process.sh) | Script the C# code uses to launch mosquitto and the mock server |
| [`NEXT_STEPS.md`](https://github.com/dfcyyyds/RoboMasterClientWMJ/blob/master/NEXT_STEPS.md) | Next steps, judging by the name; content not reviewed |
| [`ubuntu24_preflight_check.sh`](https://github.com/dfcyyyds/RoboMasterClientWMJ/blob/master/ubuntu24_preflight_check.sh) | Ubuntu 24 pre-run check, judging by the name |
| [`check_nvidia.sh`](https://github.com/dfcyyyds/RoboMasterClientWMJ/blob/master/check_nvidia.sh) | NVIDIA setup check, judging by the name |
| [`build.sh`](https://github.com/dfcyyyds/RoboMasterClientWMJ/blob/master/build.sh) | Build script; the README does not describe it |
| [`launch_built_client.sh`](https://github.com/dfcyyyds/RoboMasterClientWMJ/blob/master/launch_built_client.sh) | Launches a built client, judging by the name |
| [`Packages/`](https://github.com/dfcyyyds/RoboMasterClientWMJ/tree/master/Packages) | Unity package folder |
| [`ProjectSettings/`](https://github.com/dfcyyyds/RoboMasterClientWMJ/tree/master/ProjectSettings) | Unity project settings |

## Good to know

- This note is based on the README and the top-level file list only; the source code was not read.
- Video arrives over UDP as H.264 or H.265 and is decoded on the GPU by a native NVDEC plugin on Linux. The README claims lower CPU load and latency than software decoding but gives no measurements.
- Match data is exchanged over MQTT. The README does not list the topics or message formats.
- The README calls the client cross-platform, but gives setup steps only for Linux and describes no decoding path for Windows or for machines without an NVIDIA GPU.
- C# logic scripts can be updated at runtime without rebuilding the whole client. The README does not explain how to use this.
- The README covers running in the Unity Editor only. `build.sh` and `launch_built_client.sh` exist, but making a standalone build is not documented.
- The top level holds several fix and diagnosis scripts, an H.264 YUV stride patch and bundled x264 0.165 `.deb` packages for Ubuntu 24.04. The README does not say when they are needed.
- No license is stated, so reuse terms are unclear. Ask the authors before reusing code.
- The interface labels quoted in the README are in Chinese; no English interface is mentioned.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
