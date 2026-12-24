# Code tour: RM26 Custom Client: Qt operator client and match simulator, Fudan Nebula EGA, 2026

<!-- source: https://github.com/ClearWei/RM26_Client -->
<!-- section: embedded/referee-ui -->
<!-- about: Code tour of Fudan Nebula EGA's 2026 Qt operator client and Python match simulator: start-up, MQTT and UDP data paths, settings, reusable parts and known faults. -->

A Qt 6/C++17 desktop client that shows match state, a tactical map, alerts and video to the operator, plus a Python web simulator that fakes the match over MQTT, UDP and video. The README says it was used in the 2026 season. This tour saw 29 of 169 text files; `GameData`, `NetworkManager` and the QML were not among them.

[Repository](https://github.com/ClearWei/RM26_Client) · EGA (Fudan University) · 2026 · license: MIT · commit `e291f2f` of 2026-08-26

## How it runs

1. `src/main.cpp`: `installRuntimeLogHandler()` opens `runtime.log` and `timeline.log`, the Qt Quick backend is chosen (software unless `RM_QT_QUICK_BACKEND=opengl`), then `RM::MainWindow` opens full screen.
2. `src/config/ConfigManager.cpp`: the singleton loads `config.json` through `ConfigLoader`, checks it with `ConfigValidator` and watches the file for changes. Environment variables override the network values.
3. `src/ui/MainWindow.h`: declares `initializeCore()` (`GameData`, `NetworkManager`, simulator), `setupConnections()` for signals and slots, and `startServices()` for network and video. The .cpp was not shown.
4. `src/network/Protocol.cpp`: `parsePacket()` accepts official frames (start byte 0xA5, CRC8, CRC16) or a short frame of command ID, length and data without CRC, and fills a `robomaster::RoboMasterMessage`.
5. `src/network/MqttClient.cpp`: if built with Qt MQTT, queues messages, handles them in batches every 33 ms, parses Protobuf by topic name and calls `GameData` functions such as `updateGameStatus()`. `NetworkManager` (not shown) may also handle MQTT.
6. `src/ui/MainWindow.h`: slots such as `onGameStateUpdated()` and `onOfficialEventPopupRequested()` refresh panels, popups and sounds. `MainWindowStatePolicy.h` holds small rules for panel visibility and MQTT retry.
7. `src/core/YoloDetector.cpp` and `src/core/TargetTracker.cpp`: AR overlay code, off in the example config. An ONNX model finds robots in a video frame and a simple Kalman filter smooths the boxes.
8. `sim/server/main.py`: run separately. Starts `StateManager`, `MQTTPublisher`, `VideoStreamer` and `IndustrialCameraStreamer`. `UDPSender` starts only on request or when MQTT fails to start.
9. `sim/server/main.py`: the web console (default 127.0.0.1:8000) sends `referee_command` and `simulation_control` over Socket.IO. `MatchSimulationEngine` ticks at 10 Hz; console state is sent at 2 Hz.

## Read in this order

| File | What is there |
|---|---|
| [`README.en.md`](https://github.com/ClearWei/RM26_Client/blob/e291f2f65f5a5924509e4e2fe1b148ff9d4b24af/README.en.md) | English overview, dependencies and quick start; the deeper documents in `docs/` are in Chinese |
| [`config.example.json`](https://github.com/ClearWei/RM26_Client/blob/e291f2f65f5a5924509e4e2fe1b148ff9d4b24af/config.example.json) | Example settings: network, video, window, robot types, AR overlay |
| [`src/main.cpp`](https://github.com/ClearWei/RM26_Client/blob/e291f2f65f5a5924509e4e2fe1b148ff9d4b24af/src/main.cpp) | Entry point, log files, Qt Quick backend, full-screen window |
| [`src/config/`](https://github.com/ClearWei/RM26_Client/tree/e291f2f65f5a5924509e4e2fe1b148ff9d4b24af/src/config) | `ConfigManager`, `ConfigLoader`, `ConfigValidator`: settings, defaults and environment overrides |
| [`src/ui/MainWindow.h`](https://github.com/ClearWei/RM26_Client/blob/e291f2f65f5a5924509e4e2fe1b148ff9d4b24af/src/ui/MainWindow.h) | Central class: start-up order, panels, audio, shortcuts, MQTT reconnect |
| [`src/ui/MainWindowStatePolicy.h`](https://github.com/ClearWei/RM26_Client/blob/e291f2f65f5a5924509e4e2fe1b148ff9d4b24af/src/ui/MainWindowStatePolicy.h) | Small pure functions: MQTT retry, dart panel rules, dart hit view-block timing |
| [`src/network/Protocol.h`](https://github.com/ClearWei/RM26_Client/blob/e291f2f65f5a5924509e4e2fe1b148ff9d4b24af/src/network/Protocol.h) | Command IDs and packed structs for the 2026 referee system protocol, labeled V1.0.0 in the comments |
| [`src/network/Protocol.cpp`](https://github.com/ClearWei/RM26_Client/blob/e291f2f65f5a5924509e4e2fe1b148ff9d4b24af/src/network/Protocol.cpp) | `parsePacket()` and `serializePacket()` for binary frames |
| [`src/network/MqttClient.cpp`](https://github.com/ClearWei/RM26_Client/blob/e291f2f65f5a5924509e4e2fe1b148ff9d4b24af/src/network/MqttClient.cpp) | Topic-to-message mapping for a Qt MQTT client; the topic list is in `MqttClient.h` |
| [`src/network/proto/`](https://github.com/ClearWei/RM26_Client/tree/e291f2f65f5a5924509e4e2fe1b148ff9d4b24af/src/network/proto) | 2 files, not shown; the code includes a generated `robomaster.pb.h` |
| [`src/core/`](https://github.com/ClearWei/RM26_Client/tree/e291f2f65f5a5924509e4e2fe1b148ff9d4b24af/src/core) | 27 files; shown: `TacticalConfig.h` (map and threat scoring values), `YoloDetector`, `TargetTracker`. `GameData` also lives here |
| [`src/qml/Tactical/`](https://github.com/ClearWei/RM26_Client/tree/e291f2f65f5a5924509e4e2fe1b148ff9d4b24af/src/qml/Tactical) | Tactical map interface, 15 files plus `components/`; not shown |
| [`src/widgets/`](https://github.com/ClearWei/RM26_Client/tree/e291f2f65f5a5924509e4e2fe1b148ff9d4b24af/src/widgets) | Qt Widgets such as `RobotStatusPanel` and `RobotStatusWidget` (health, power, barrel heat, buffs) |
| [`src/devhooks/`](https://github.com/ClearWei/RM26_Client/tree/e291f2f65f5a5924509e4e2fe1b148ff9d4b24af/src/devhooks) | `ClientDevHooks`: optional local HTTP server for state, key presses and screenshots |
| [`sim/server/main.py`](https://github.com/ClearWei/RM26_Client/blob/e291f2f65f5a5924509e4e2fe1b148ff9d4b24af/sim/server/main.py) | Simulator entry: command-line options, web console, Socket.IO events |
| [`tests/unit/`](https://github.com/ClearWei/RM26_Client/tree/e291f2f65f5a5924509e4e2fe1b148ff9d4b24af/tests/unit) | 28 client test files; simulator tests are in `sim/tests/`. Not shown |

## To run it on your robot

- Robot identity: set `network.client_robot_id` in `config.json` or `RM_CLIENT_ROBOT_ID`. Only 1 to 7 (red) and 101 to 107 (blue) are accepted; anything else is ignored, and with no valid value the client uses 1.
- Simulator identity: give `sim/server/main.py` the same robot with `--current-robot-id` or `RM_SIM_CURRENT_ROBOT_ID` (default 1). If the client runs on another computer, set `--target-ip` for UDP and video.
- MQTT broker: set `network.mqtt_broker` and `network.mqtt_port`, or `RM_MQTT_BROKER` and `RM_MQTT_PORT`. The example points to 127.0.0.1:3333. The simulator needs the same broker through `--mqtt-host` and `--mqtt-port`.
- Main video: set `video.stream_url` or `RM_VIDEO_STREAM_URL` (example `udp://0.0.0.0:3334`). Per the example config, the industrial camera video arrives over MQTT and needs no port of its own.
- Field size and tactics: `src/core/TacticalConfig.h` holds the 28.0 by 15.0 field, threat weights, health thresholds and data age limits (300, 800 and 1500 ms). They are compiled in; a comment says loading from JSON may come later.
- New season: check command IDs and struct sizes in `src/network/Protocol.h`, the messages in `src/network/proto/` and the topic list in `src/network/MqttClient.h` against the new protocol.
- AR overlay: supply your own model in `ar_overlay.model_path`. `src/core/YoloDetector.h` expects 8 classes in a fixed order (red then blue: hero, engineer, infantry, sentry) and a square input, 640 by default.
- Branding: the application and organization names are hard-coded in `src/main.cpp` with the Fudan team name. The config holds only a few strings, under `app_settings` and `ui_text`.

## Worth reusing

- `sim/`: match simulator with web console for testing any client that uses the same topics. Needs Python, FastAPI, python-socketio, uvicorn and an MQTT broker.
- `src/network/Protocol.h`: packed structs and command IDs for the 2026 referee system. The structs use Qt integer types; the file also includes `robomaster.pb.h`.
- `src/config/`: JSON settings with environment overrides and file watching. Depends only on Qt Core; replace the accessors with your own keys.
- Log handler in `src/main.cpp`: thread-safe Qt message log plus a separate timeline of MQTT and video timing lines. Needs Qt Core and `src/core/LogFileNaming.h`.
- `src/devhooks/`: local HTTP control of a Qt program for automated interface tests. Needs Qt HttpServer; the state functions are tied to `GameData` and `NetworkManager`.
- `src/ui/MainWindowStatePolicy.h`: example of interface rules kept as testable inline functions. Needs Qt Core and `GameStage` from `GameData.h`.

## Watch out

- MQTT ports differ: `config.example.json` uses 3333, while the simulator and the `ConfigManager` fallback use 1883. With the example config and a default simulator start, the two look for the broker on different ports.
- `TargetTracker::update()` holds `m_mutex` and then calls `getActiveTargets()`, which locks the same non-recursive `QMutex`. As written, the first call blocks forever. Fix this before enabling the AR overlay.
- `YoloDetector::loadModel()` stores pointers to input and output names that are freed when the function returns; `detect()` then uses them. Keep owned copies. No model is supplied with the example config.
- `parsePacket()` needs at least 17 bytes for command 0x0001, but `game_status_t` in `Protocol.h` is the official 11-byte layout. An official-size match status packet is rejected on this path.
- `MqttClient.cpp` needs Qt MQTT, while the README lists Paho MQTT C. It also calls `c_str()` on a `QString`, which should not compile. It may be old code; check `CMakeLists.txt` and `NetworkManager`, not shown.
- `MqttClient` has no branch for some subscribed topics, such as `SentryStatusSync` and `RobotPathPlanInfo`. They fall through to trial parsing as other message types, which could put wrong data in `GameData`.
- In `sim/server/main.py` the static site is mounted at `/` before `POST /upload` is declared, so the mount may catch uploads first. Test video upload. The server also allows all web origins and shows no login.
- With `RM26_ENABLE_DEVTOOLS` built in and `RM_DEVTOOLS` set, `ClientDevHooks` accepts commands and key presses on local port 17711 with no login. Leave it off in matches. MIT covers the code; see `ASSET_LICENSES.md` for assets.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
