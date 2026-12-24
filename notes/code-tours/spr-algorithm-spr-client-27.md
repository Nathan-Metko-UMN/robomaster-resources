# Code tour: SPR_Client_27: RoboMaster 2027 custom operator client and simulator (SPR, CUP Beijing)

<!-- source: https://github.com/SPR-Algorithm/SPR_Client_27 -->
<!-- section: embedded/referee-ui -->
<!-- about: Qt6/QML operator client for RoboMaster 2027 with pilot HUD, command screen, MQTT and HEVC video input, and a Python match simulator, by SPR. -->

A Qt6/QML desktop client for Windows and Ubuntu that shows operators the video link, robot HUD, map and command screen, plus a Python match simulator. It is a large app built on Fudan's RM26 client. The README says builds and tests pass, but it is untested on the official 2027 engine.

[Repository](https://github.com/SPR-Algorithm/SPR_Client_27) · SPR (China University of Petroleum, Beijing) · 2027 · license: MIT (maps and media under separate licenses) · commit `82273b4` of 2026-12-21

## How it runs

1. Start: `src/main.cpp` calls `installRuntimeLogHandler()`, picks the Qt Quick backend, creates `RM::MainWindow` and plays `RM::StartupVideo`. Logs go to `tmp/runtime_<timestamp>/runtime.log` and `timeline.log`.
2. Settings: `src/config/ConfigManager.cpp` loads `config.json` through `ConfigLoader` and `ConfigValidator`. Environment variables such as `RM_MQTT_BROKER` override the file for network settings, and code defaults come last.
3. Wiring: `src/ui/MainWindow.h` declares `initializeCore()`, `setupConnections()`, `startServices()` and `finishServicesStartup()`. The window holds `GameData`, `NetworkManager` and the panels. `MainWindow.cpp` was not in the source read for this tour.
4. Match data in: `src/network/MqttClient.cpp` shows the pattern. Messages queue for 33 ms, `handlePayload()` parses Protobuf by topic (`GameStatus`, `RobotDynamicStatus`, `Event` and others), then calls `GameData` update methods.
5. Binary frames: `Protocol::parsePacket()` in `src/network/Protocol.cpp` accepts official frames (0xA5, CRC8, CRC16) or simple frames (2-byte `CmdID`, 2-byte length, no CRC) and fills a `RoboMasterMessage`.
6. Video in: HEVC arrives over UDP, port 3334 by default, for `VideoReceiver`, `HevcDecoder` and `VideoBackgroundWidget` (source not read). The industrial camera feed is H.264 in the MQTT topic `CustomByteBlock`, shown by `HeroVideoWidget`.
7. Operator input: `src/ui/InputHotkeyPolicy.cpp` classifies keys. `MainWindow` gathers keyboard and mouse state on a timer. `canUseKeyboardMouseControl()` allows robot control only when logged in and outside the command screen.
8. Custom controller: `SampleDecoder` in `src/network/ControllerProtocol.cpp` rebuilds serial samples. The same file encodes `ArmCommand` frames for the robot and decodes `ArmFeedback`. The link code itself (`ControllerLink`) was not read.
9. Optional AR overlay: `YoloDetector::detect()` in `src/core/YoloDetector.cpp` runs an ONNX model on a frame, and `src/core/TargetTracker.cpp` smooths the boxes. It is off by default.
10. Simulator, a separate process: `sim/server/main.py` starts `StateManager`, `MQTTPublisher`, `VideoStreamer` and `IndustrialCameraStreamer`, and serves a web console on port 8000. It falls back to UDP if MQTT fails to start.

## Read in this order

| File | What is there |
|---|---|
| [`README.en.md`](https://github.com/SPR-Algorithm/SPR_Client_27/blob/82273b46ce6a2ec1b45f111550c4d7d9ff9bd30f/README.en.md) | English overview: match profiles, views, shortcuts and feeds |
| [`docs/getting-started/`](https://github.com/SPR-Algorithm/SPR_Client_27/tree/82273b46ce6a2ec1b45f111550c4d7d9ff9bd30f/docs/getting-started) | Setup, configuration and keyboard shortcut guides; the user guide is in Chinese |
| [`config.example.json`](https://github.com/SPR-Algorithm/SPR_Client_27/blob/82273b46ce6a2ec1b45f111550c4d7d9ff9bd30f/config.example.json) | Template to copy to `config.json`: profile, seat, MQTT, video, AR |
| [`src/main.cpp`](https://github.com/SPR-Algorithm/SPR_Client_27/blob/82273b46ce6a2ec1b45f111550c4d7d9ff9bd30f/src/main.cpp) | Entry point, log files, Qt Quick backend choice |
| [`src/config/`](https://github.com/SPR-Algorithm/SPR_Client_27/tree/82273b46ce6a2ec1b45f111550c4d7d9ff9bd30f/src/config) | `ConfigManager` (all settings and environment overrides), `ConfigLoader`, `ConfigValidator` |
| [`src/ui/MainWindow.h`](https://github.com/SPR-Algorithm/SPR_Client_27/blob/82273b46ce6a2ec1b45f111550c4d7d9ff9bd30f/src/ui/MainWindow.h) | Central class: best single list of features, panels, timers and owned objects |
| [`src/ui/`](https://github.com/SPR-Algorithm/SPR_Client_27/tree/82273b46ce6a2ec1b45f111550c4d7d9ff9bd30f/src/ui) | Small testable rule files: `MainWindowStatePolicy.h`, `InputHotkeyPolicy.cpp`, `ExchangeCommandPolicy.cpp` |
| [`src/network/`](https://github.com/SPR-Algorithm/SPR_Client_27/tree/82273b46ce6a2ec1b45f111550c4d7d9ff9bd30f/src/network) | MQTT, UDP, video and custom controller code; start with `Protocol.h` and `ControllerProtocol.h` |
| [`src/network/proto/`](https://github.com/SPR-Algorithm/SPR_Client_27/tree/82273b46ce6a2ec1b45f111550c4d7d9ff9bd30f/src/network/proto) | Protobuf definitions (2 files, contents not read) |
| [`src/core/`](https://github.com/SPR-Algorithm/SPR_Client_27/tree/82273b46ce6a2ec1b45f111550c4d7d9ff9bd30f/src/core) | `GameData` match state, tactical analysis, `TacticalConfig.h`, `YoloDetector`, `TargetTracker` |
| [`src/qml/Tactical/`](https://github.com/SPR-Algorithm/SPR_Client_27/tree/82273b46ce6a2ec1b45f111550c4d7d9ff9bd30f/src/qml/Tactical) | QML for the command screen (33 files plus components, not read) |
| [`src/widgets/`](https://github.com/SPR-Algorithm/SPR_Client_27/tree/82273b46ce6a2ec1b45f111550c4d7d9ff9bd30f/src/widgets) | Qt widgets such as `RobotStatusPanel`, `RobotStatusWidget` and the video background |
| [`src/devhooks/ClientDevHooks.cpp`](https://github.com/SPR-Algorithm/SPR_Client_27/blob/82273b46ce6a2ec1b45f111550c4d7d9ff9bd30f/src/devhooks/ClientDevHooks.cpp) | Optional local HTTP server for state, key presses and screenshots |
| [`sim/server/main.py`](https://github.com/SPR-Algorithm/SPR_Client_27/blob/82273b46ce6a2ec1b45f111550c4d7d9ff9bd30f/sim/server/main.py) | Simulator entry point, command-line options and web console commands |
| [`sim/server/protocol.py`](https://github.com/SPR-Algorithm/SPR_Client_27/blob/82273b46ce6a2ec1b45f111550c4d7d9ff9bd30f/sim/server/protocol.py) | Simulator command IDs and binary struct formats |
| [`tests/unit/`](https://github.com/SPR-Algorithm/SPR_Client_27/tree/82273b46ce6a2ec1b45f111550c4d7d9ff9bd30f/tests/unit) | Unit tests (29 files, not read) |

## To run it on your robot

- Profile: set `competition.profile` in `config.json` (or `RM_MATCH_PROFILE`) to `rmuc2027`, `rmul3v3` or `rmul1v1`. If it is missing, `ConfigManager::getMatchProfile()` returns `legacy2026`.
- Seat: set `network.client_robot_id` in `config.json`, or `RM_CLIENT_ROBOT_ID`. Only 1 to 7 (red) and 101 to 107 (blue) are accepted. A bad environment value falls back to the file, and a bad file value to 1.
- Match server: 2027 profiles read `competition.mqtt_broker` and `competition.mqtt_port` (default 3333). The older path reads `network.mqtt_broker` and `network.mqtt_port` (code default 1883). Set the pair you use.
- Simulator: it connects to a running MQTT broker, by default 127.0.0.1:1883, while `config.example.json` uses 3333. Match them with `--mqtt-port` on the simulator or `RM_MQTT_PORT` on the client. Use the 2026 profile, `legacy2026`.
- Video: set `video.stream_url` in `config.json` (default `udp://0.0.0.0:3334`) or `RM_VIDEO_STREAM_URL`. Keep `network.video_port` on the same port, as the README advises; it also forms the URL when none is set.
- Custom controller: `src/network/ControllerProtocol.h` fixes 6 joints plus a gripper, full scale 10000, a 200 ms sample timeout and a 300 ms feedback timeout. A different arm needs changes here and in the robot firmware.
- AR model: set `ar_overlay.model_path` and `enabled` in `config.json`. `src/core/YoloDetector.h` expects 8 classes in a fixed order and YOLOv8 output. For another model, change `m_numClasses`, `m_classNames` and `inferRobotId()`.
- Field size and tactics: `src/core/TacticalConfig.h` defaults to a 28 x 15 m field and fixed threat weights. Check these for RMUL fields; whether the profile overrides them was not visible.

## Worth reusing

- `src/network/ControllerProtocol.cpp` and `.h`: framed arm protocol with CRC16, sequence checks and a stream decoder that resynchronises. Needs only Qt Core.
- `sim/server/hevc_annexb.py`: `HevcAnnexBFrameExtractor` splits an HEVC byte stream into frames. Uses only the Python standard library.
- `src/network/Protocol.h`: packed structs and command IDs for the 2026 referee system protocol. Needs Qt types and the generated `robomaster.pb.h`.
- `sim/`: match simulator with web console. Needs Python 3.11 or later, FastAPI, python-socketio, OpenCV, paho-mqtt, protobuf 6.33.2 or later (below 7) and an MQTT broker.
- `src/devhooks/`: local HTTP hooks to read state, send keys and take screenshots in UI tests. Needs Qt HttpServer and this project's `GameData`, network and video classes.
- `src/config/`: JSON settings with environment overrides and file watching. Needs Qt Core; replace the project-specific getters.

## Watch out

- `TargetTracker::update()` holds `m_mutex`, then calls `getActiveTargets()`, which locks the same non-recursive `QMutex`. As written this deadlocks on the first update. Fix it before enabling AR.
- `YoloDetector::loadModel()` stores raw pointers from `GetInputNameAllocated()` and `GetOutputNameAllocated()`. The owners are freed when the function returns, so `detect()` uses dangling pointers.
- `Protocol::parsePacket()` expects a 17 or 25 byte `GAME_STATUS` payload with scores. The official 11-byte layout in `Protocol.h` (`game_status_t`) is rejected.
- `MqttClient.cpp` calls `topic.c_str()` on a `QString`, which has no such method. The file is probably not in the normal build; check `CMakeLists.txt` and `NetworkManager` for the live MQTT path.
- `CRC8_TAB` in `sim/server/crc.py` has repeated values (121 appears several times), so it is not a valid CRC-8 table. Do not reuse it. Simple frames carry no CRC.
- `ar_overlay.smoothing_factor` appears to do nothing: `TargetTracker` stores it but never uses it. Its Kalman filter also assumes 33 ms per frame when it computes speed.
- `window.fullscreen` is a compatibility field: the template says the program always starts full screen. Qt Quick renders in software unless `RM_QT_QUICK_BACKEND=opengl` is set.
- The code is MIT, but the index lists maps and media under separate licenses. The config template ships no AR model. Only 44 of 182 text files were read here; `GameData`, `NetworkManager` and the QML were not.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
