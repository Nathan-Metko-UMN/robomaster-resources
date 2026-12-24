# rm_client: ROS2 custom client bridge and HUD for sentry commands, Guoganglong, 2026

<!-- source: https://github.com/Doris619619/rm_client -->
<!-- section: embedded/referee-ui -->
<!-- about: ROS2 package that bridges 2026 referee system MQTT/Protobuf data to topics, sends semi-automatic sentry commands, and shows match state and a camera image in a web HUD. -->

ROS2 package by team Guoganglong (CUHK-Shenzhen) that decodes referee system MQTT/Protobuf data into ROS2 topics, sends semi-automatic sentry commands back, and shows match state in a web HUD. It has separate development and match launch scripts; the README reports no match use or test results.

[Repository](https://github.com/Doris619619/rm_client) · C++ · DragoPass (The Chinese University of Hong Kong, Shenzhen) · 2026 · license: not stated · last change 2026-04-06

## What you need

- Ubuntu 22.04 or newer (recommended)
- ROS2 humble, iron, jazzy or rolling
- C++17 compiler and colcon
- Protobuf (build and runtime)
- Eclipse Paho MQTT C and C++ libraries
- OpenCV
- Python 3 for the state bridge and the static web server
- Hikvision camera and MVS SDK in `/opt/MVS`, for the camera node only

## Build and run

1. Install the dependencies, put the package in a ROS2 workspace as `src/rm_client`, then run `colcon build --packages-select rm_client` from the workspace root.
2. Load the workspace with `source install/setup.bash`.
3. Set the MQTT address (`judge_host`, `judge_port`) and `client_id` for receiver and sender in `config/judge_params.yaml`.
4. From the package folder, start development mode with `./scripts/run_client_dev.sh` or match mode with `./scripts/run_client_match.sh`.
5. Open the HUD at `http://127.0.0.1:8081`. The JSON state is at `http://127.0.0.1:8000/api/state`.
6. To test the image path without a camera, run the `mock_custom_image_pub` node. For a real Hikvision camera use `camera_custom_image_pub`.
7. To debug one node, run it alone, e.g. `ros2 run rm_client judge_receiver --ros-args --params-file src/rm_client/config/judge_params.yaml`.
8. Stop everything with `./scripts/stop_client.sh`. Logs are in `logs/` and PID files in `logs/pids/`.

## Where things are

| Path | What is there |
|---|---|
| `config/judge_params.yaml` | Default parameters for the receiver, sender and keyboard nodes |
| `proto/judge_system.proto` | Protobuf definitions for referee system messages |
| `proto/guard_ctrl.proto` | Protobuf definitions for sentry control |
| `src/judge_receiver.cpp` | Subscribes to referee MQTT topics and publishes decoded data under /judge/ |
| `src/judge_sender.cpp` | Wraps /semi_auto/command_id as GuardCtrlCommand and sends it over MQTT |
| `src/semi_auto_keyboard.cpp` | Reads terminal key presses and publishes command IDs |
| `src/camera_custom_image_pub.cpp` | Captures, crops and compresses Hikvision images for the HUD |
| `src/mock_custom_image_pub.cpp` | Publishes test images for work without a camera |
| `scripts/state_bridge.py` | Subscribes to key ROS2 topics and serves them as HTTP JSON |
| `scripts/run_client_dev.sh` | One-command start for development; run_client_match.sh is the match version |
| [`frontend/`](https://github.com/Doris619619/rm_client/tree/main/frontend) | Static HUD page: index.html, app.js and style.css |
| [`docs/`](https://github.com/Doris619619/rm_client/tree/main/docs) | Documentation folder; the README does not describe its contents |

## Good to know

- Commands are semi-automatic: an operator presses a key, a command ID goes to a ROS2 topic, and the sender forwards it. The README describes no autonomous decision logic, although its title calls the project a sentry decision system.
- The HUD polls the API every 400 ms by default. It shows score, round, stage, time left, robot status, command replies, link freshness (ONLINE/STALE) and the auxiliary image with an estimated source frame rate.
- The camera node by default outputs a fixed 160x120 GRAY8 image on /judge/custom_byte_block. Frame rate, crop size, contrast enhancement (CLAHE) and chunk size are parameters.
- CMake looks for the Hikvision SDK in /opt/MVS and stops with an error if the Paho MQTT libraries are missing. The README does not say how to build without the camera node.
- If the HUD shows OFFLINE, check that `state_bridge.py` is running, port 8000 is free and the /judge topics carry data. If the image shows NO DATA, start the mock node or check that MVS can detect the camera.
- The authors advise separate parameter files for development and matches, so a test setup does not connect to the live field network, and testing with mock data first.
- The keyboard node limits how often commands are sent through `cooldown_ms` and `rate_limit_ms`. The README does not list which key or command ID triggers which sentry action.
- The repository includes PDFs of the RMUC 2026 rules V1.0.0 and the communication protocol V1.1.0 (2025-12-17), plus a Word table of client topics and messages. Check message definitions against the current protocol before use.
- No license is stated, so ask the authors before reusing code. The README is in Chinese, and the last change was on 2026-04-06.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
