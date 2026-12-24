# Code tour: Hanppie: open-source control app and Python library for DJI RoboMaster S1/EP robots

<!-- source: https://github.com/elonzh/hanppie -->
<!-- section: s1-ep/projects -->
<!-- about: Kotlin app and Python library that control DJI RoboMaster S1/EP robots over Wi-Fi without the official app, with video, telemetry and on-robot Python programs. -->

Kotlin app (Windows, Android, macOS, iOS) and Python 3.10+ library that control DJI's own RoboMaster robots over Wi-Fi by speaking the official app's UDP protocol. It is not firmware for a team-built competition robot. The Python package (1.1.0) is marked Alpha, and many app functions still await robot tests.

[Repository](https://github.com/elonzh/hanppie) · license: Apache-2.0 · commit `07b3706` of 2026-12-06

## How it runs

1. `src/hanppie/connection.py`: `AppConnection.initialize()` claims the 8-digit hex AppID, waits 0.2 s, binds local UDP port 10609 and opens an outer session with the robot. The body of `_claim_appid` was not visible for this tour.
2. `src/hanppie/connection.py`: `_send_connection_setup()` sends the app's opening commands (`APP_CONNECTION_SETUP` in `protocol.py`, 19 entries). A callback thread and the receive thread `hanppie-app` then start.
3. `src/hanppie/protocol.py`: `build_duss` builds each command frame (first byte 0x55, CRC8 and CRC16). `AppEnvelope.wrap_direct` or `wrap_control` adds the session, tick and acknowledgement fields.
4. `src/hanppie/robot.py`: `_send_setup()` plays command tables such as `_DIRECT_MODE_SETUP`, pausing 20 ms after control entries and 6 ms after direct ones. This is how the robot enters direct control.
5. `src/hanppie/robot.py`: `_require_armed()` guards direct motion. It needs a live connection, a prior `arm()` and a valid packet within 0.5 s. If the link is stale it sends zero wheel and gimbal commands and raises an error.
6. `src/hanppie/connection.py`: `_handle_packet()` checks sender IP, port 10607, header and session, then emits `video`, `audio`, `duss` and `product` events. A Wi-Fi keepalive goes out about every 1 s.
7. `src/hanppie/robot.py`: `_handle_duss()` turns frames into `Odometry` or `GimbalTelemetry` and wakes waiting callers. The gimbal subscription is fixed at 10 Hz.
8. `src/hanppie/media/camera.py`: `start_video_stream()` requests 720p or 1080p. Thread `hanppie-h264` decodes H.264 with PyAV and keeps only the latest frame for `read_video_frame()`.
9. `src/hanppie/lab.py`: `build_lab_program()` wraps Python source in a DSP XML file and `upload_lab_program()` sends it by FTP to the robot's `python` folder as `python_raw.dsp`. This file only uploads; it has no function to start the program.
10. `packages/robot-core/` holds the Kotlin robot code (sessions, protocol, telemetry, media) and `shared/` the app screens. Their source was not visible for this tour; this step rests on the file tree and README.

## Read in this order

| File | What is there |
|---|---|
| [`README.en.md`](https://github.com/elonzh/hanppie/blob/07b3706d2f64ba10a8307f0274c93ff75435ae27/README.en.md) | English README: installation, connecting a robot, and a table of app functions, many with links to pending hardware checks. |
| [`Taskfile.yml`](https://github.com/elonzh/hanppie/blob/07b3706d2f64ba10a8307f0274c93ff75435ae27/Taskfile.yml) | Developer commands, such as `sync`, `test`, `check`, `desktop:run`, `android:check` and `desktop:package`. |
| [`src/hanppie/protocol.py`](https://github.com/elonzh/hanppie/blob/07b3706d2f64ba10a8307f0274c93ff75435ae27/src/hanppie/protocol.py) | Ports, node IDs, command IDs, CRC, frame building and parsing, and the outer packet envelope. Read this first. |
| [`src/hanppie/connection.py`](https://github.com/elonzh/hanppie/blob/07b3706d2f64ba10a8307f0274c93ff75435ae27/src/hanppie/connection.py) | `AppConnection`: session, receive loop, keepalive, callbacks, motion leases and stop commands. |
| [`src/hanppie/robot.py`](https://github.com/elonzh/hanppie/blob/07b3706d2f64ba10a8307f0274c93ff75435ae27/src/hanppie/robot.py) | `Robot`, `Chassis`, `Gimbal`, telemetry decoding, and the command tables for entering and leaving direct control. |
| [`src/hanppie/media/`](https://github.com/elonzh/hanppie/tree/07b3706d2f64ba10a8307f0274c93ff75435ae27/src/hanppie/media) | `camera.py` (video and microphone), `audio.py` (speaker clips), `codec.py` (PyAV stand-in for DJI's decoder). |
| [`src/hanppie/lab.py`](https://github.com/elonzh/hanppie/blob/07b3706d2f64ba10a8307f0274c93ff75435ae27/src/hanppie/lab.py) | Packs and uploads Python programs that run on the robot. |
| [`tests/test_protocol.py`](https://github.com/elonzh/hanppie/blob/07b3706d2f64ba10a8307f0274c93ff75435ae27/tests/test_protocol.py) | Captured packets with expected bytes. The quickest way to understand the packet format. |
| [`src/robomaster/`](https://github.com/elonzh/hanppie/tree/07b3706d2f64ba10a8307f0274c93ff75435ae27/src/robomaster) | Fork of DJI's 2020 Python SDK with Chinese docstrings: `robot.py`, `chassis.py`, `robotic_arm.py`, `armor.py`, `client.py`, `config.py`. |
| [`packages/robot-core/src/commonMain/`](https://github.com/elonzh/hanppie/tree/07b3706d2f64ba10a8307f0274c93ff75435ae27/packages/robot-core/src/commonMain) | Kotlin robot code: `session`, `protocol`, `remote`, `telemetry`, `tracking`, `vision`, `media`, `maintenance`, `lab`. |
| [`shared/src/commonMain/kotlin/cn/elonzh/hanppie/`](https://github.com/elonzh/hanppie/tree/07b3706d2f64ba10a8307f0274c93ff75435ae27/shared/src/commonMain/kotlin/cn/elonzh/hanppie) | App screens (`ui`) and the AI assistant (`agent`). |
| [`shared/src/commonMain/composeResources/files/presets/`](https://github.com/elonzh/hanppie/tree/07b3706d2f64ba10a8307f0274c93ff75435ae27/shared/src/commonMain/composeResources/files/presets) | Twelve example robot programs, such as `curious_sentry` and `penalty_keeper`. |
| androidApp/, desktopApp/, iosApp/ | Small start-up projects for each platform. |
| [`docs/architecture/`](https://github.com/elonzh/hanppie/tree/07b3706d2f64ba10a8307f0274c93ff75435ae27/docs/architecture) | Design notes, including `hanppie.md` and `robomaster.md`. The README marks `hanppie.md` as Chinese. |
| [`docs/records/official-app/implementation.md`](https://github.com/elonzh/hanppie/blob/07b3706d2f64ba10a8307f0274c93ff75435ae27/docs/records/official-app/implementation.md) | Per-function progress and the hardware checks still to do. |
| [`assets/s1-system/`](https://github.com/elonzh/hanppie/tree/07b3706d2f64ba10a8307f0274c93ff75435ae27/assets/s1-system) | Python modules and system files recovered from an S1, kept for protocol research and offline tests. |

## To run it on your robot

- Robot address: pass `robot_ip` and `appid` to `AppConnection` in `src/hanppie/connection.py`. `normalize_appid` accepts exactly 8 hexadecimal characters.
- Ports: `src/hanppie/protocol.py` fixes `APP_PORT` 45678, `ROBOT_APP_PORT` 56789, `LOCAL_CONTROL_PORT` 10609, `ROBOT_CONTROL_PORT` 10607 and `ROBOT_FTP_PORT` 21. Allow them through the PC firewall.
- Wi-Fi country: `APP_CONNECTION_SETUP` in `src/hanppie/protocol.py` sends `4a5000004a5000000100` with `CMD_WIFI_AP_SET_COUNTRY_CODE`. Bytes `4a50` are ASCII "JP". A US team should review this before use.
- SDK fork: set `LOCAL_IP_STR`, `ROBOT_IP_STR` and `DEFAULT_PROTO_TYPE` in `src/robomaster/config.py`. Robot defaults are 192.168.2.1 on Wi-Fi and 192.168.42.2 on USB (RNDIS), port 20020.
- Other DJI models: check the `HOST_*` node IDs in `src/hanppie/protocol.py` and the setup tables in `src/hanppie/robot.py`. Comments say the traffic and audio route were verified on the S1.
- Team-built robots: the Python code shown has no motor CAN driver or referee system link. The robot would need its own firmware that answers these DJI commands.
- App builds: CI uses Java 25 and Git LFS. A signed Android release reads `HANPPIE_ANDROID_KEYSTORE_PATH` and related variables. macOS and iOS packages must be built and signed locally.

## Worth reusing

- `src/hanppie/media/codec.py`: `install_media_codec_compat()` stands in for DJI's `libmedia_codec`, which DJI does not publish for macOS. Needs PyAV and `audio.py`, which imports the connection code.
- `src/hanppie/protocol.py`: DJI frame builder, parser and CRC using only the Python standard library, with captured test packets in `tests/test_protocol.py`.
- `src/hanppie/connection.py`: a model for safe remote driving: motion leases of 1.0 s at most, a 0.5 s link freshness limit and stop commands registered before motion.
- `src/hanppie/lab.py`: packs and uploads on-robot Python programs. Needs only the standard library and `protocol.py`.
- `src/robomaster/`: DJI SDK for EP chassis, robotic arm, armor and Tello drone. `robot.py` imports `netaddr` and `netifaces`; the package also lists `numpy` and `opencv-python`.
- `assets/s1-system/data/dji_scratch/src/robomaster/duml_cmdset.py`: long name table of DJI command sets, command IDs and return codes for decoding traffic.

## Watch out

- Two separate Python stacks share the repository: `hanppie` speaks the app protocol, `robomaster` the DJI SDK protocol on other ports. Similar class names do not mean the same behaviour.
- The setup tables in `src/hanppie/robot.py` are bytes recovered from Windows app traffic, including fixed `_PAIR_HASH_1`, `_PAIR_HASH_2` and `_IR_GUN_CONFIG`. Most bytes have no explanation.
- Motion must be renewed: `MAX_MOTION_LEASE_SECONDS` is 1.0, so a command cannot be left running. If no valid packet arrived in the last 0.5 s, `_require_armed()` sends a stop and raises an error.
- Command IDs disagree: `CMD_RM_FC_RMC` is 0x66 in `src/hanppie/protocol.py`, but `DUSS_MB_CMD_RM_FC_RMC` is 0x60 in the recovered `duml_cmdset.py`. Check against real traffic.
- `set_hit_sensitivity` in `src/robomaster/armor.py`: the docstring says a larger value is less sensitive, but the code lowers the detection thresholds as the value rises. Test it.
- Recovered `custom_ui` code has bugs: `set_active` never sends its value, `set_pivot` and `set_order` use an undefined `d`, and `Stage.remove_widget` sends the add command.
- `Client.stop()` in `src/robomaster/client.py` calls `is_alive()` on `_thread`, which is `None` until `start()` creates it. Stopping an unstarted client raises an error.
- The repository license is Apache-2.0, but `assets/s1-system/` holds modules recovered from a DJI robot and `assets/firmware/` was not visible here. Check their terms before sharing copies.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
