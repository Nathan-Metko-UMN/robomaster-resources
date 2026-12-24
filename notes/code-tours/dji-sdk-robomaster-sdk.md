# Code tour: DJI RoboMaster Python SDK: remote control of EP robots and Tello drones

<!-- source: https://github.com/dji-sdk/RoboMaster-SDK -->
<!-- section: s1-ep/sdk -->
<!-- about: DJI's Python library for controlling RoboMaster EP robots and Tello EDU drones from a PC, with motion, telemetry, hit events, video and multi-robot groups. -->

Python library that runs on a PC (Python 3.6.5 or later) and controls a RoboMaster EP robot or Tello EDU drone over the network. It covers motion, sensor data, armor hits, video, audio and groups of robots. The API is broad with many examples, but the multi-robot layer has visible bugs.

[Repository](https://github.com/dji-sdk/RoboMaster-SDK) · license: Apache-2.0 · commit `ff6646e` of 2022-11-10 · [README notes](../repos/dji-sdk-robomaster-sdk.md)

## How it runs

1. Start: a script creates `robot.Robot()` and calls `initialize(conn_type, proto_type)`. The examples use `sta` (shared network) or `ap` (direct link), with `udp` or `tcp`. File: `src/robomaster/robot.py` (the body of `initialize` was not visible).
2. Addresses: `src/robomaster/config.py` sets robot Wi-Fi IP 192.168.2.1, USB (RNDIS) IP 192.168.42.2, device port 20020, proxy port 30030 and local ports 10100 to 10500. The default protocol is `udp`.
3. Link: `Client.start()` in `src/robomaster/client.py` opens the connection and starts the `_recv_task` thread. That thread passes each message to waiting senders, then handlers, then the event dispatcher.
4. Commands: a module such as `Chassis` in `src/robomaster/chassis.py` fills a `Proto...` object. `Client.send_sync_msg` sends it and waits up to 3.0 s for a reply matched by device, command set, command ID and sequence number.
5. Long moves: `ChassisMoveAction.encode()` in `src/robomaster/chassis.py` builds the request. The robot pushes progress, `update_from_push()` stores percent and state, and the script blocks in `wait_for_completed()`.
6. Data: `sub_position`, `sub_imu`, `sub_esc` and others in `src/robomaster/chassis.py` register a `Subject` at 1, 5, 10, 20 or 50 Hz. `decode()` unpacks the bytes and your callback gets the tuple from `data_info()`.
7. Events: `Armor.sub_hit_event` in `src/robomaster/armor.py` listens for command set 0x3f, ID 0x02, and returns armor ID 1 to 6 plus `water` or `ir`. `sub_ir_event` uses ID 0x10 and returns a running hit count.
8. Media: `config.py` sets TCP ports 40921 (video) and 40922 (audio). `lib/libmedia_codec/src/media_codec.h` decodes H.264 to BGR or RGB frames and Opus to 16-bit audio, by default 48 kHz mono.
9. Several robots: `MultiEP` in `src/multi_robomaster/multi_robot.py` scans the network and makes one `Client` and `Robot` per IP. `number_id_by_sn()` assigns IDs, `build_group()` groups them and `run()` starts one thread per group.
10. Drones: `Drone` in `src/robomaster/robot.py` uses `te_conf` from `config.py`: text commands to 192.168.10.1:8889, local port 8890, video on UDP port 11111. `TextClient` in `client.py` handles text replies and state messages.

## Read in this order

| File | What is there |
|---|---|
| [`examples/01_robot/`](https://github.com/dji-sdk/RoboMaster-SDK/tree/ff6646e115ab125af3207a4ed3df42cc76c795b2/examples/01_robot) | Connection examples. Start with `07_tcp_protocol.py` (`sta`, TCP) and `08_udp_protocol.py` (`ap`, UDP); both print the robot version. |
| [`examples/02_chassis/`](https://github.com/dji-sdk/RoboMaster-SDK/tree/ff6646e115ab125af3207a4ed3df42cc76c795b2/examples/02_chassis) | Position moves, wheel speeds, body speeds, and attitude, position and IMU subscriptions. |
| [`examples/03_gimbal/`](https://github.com/dji-sdk/RoboMaster-SDK/tree/ff6646e115ab125af3207a4ed3df42cc76c795b2/examples/03_gimbal) | Gimbal angle moves, speed control, suspend and resume, recenter, angle subscription. |
| [`src/robomaster/config.py`](https://github.com/dji-sdk/RoboMaster-SDK/blob/ff6646e115ab125af3207a4ed3df42cc76c795b2/src/robomaster/config.py) | All default IP addresses, ports and protocols for EP (`ep_conf`) and Tello (`te_conf`). |
| [`src/robomaster/robot.py`](https://github.com/dji-sdk/RoboMaster-SDK/blob/ff6646e115ab125af3207a4ed3df42cc76c795b2/src/robomaster/robot.py) | `Robot` and `Drone` classes, sound IDs, robot modes, version, serial number, audio playback, Tello state parsing. |
| [`src/robomaster/client.py`](https://github.com/dji-sdk/RoboMaster-SDK/blob/ff6646e115ab125af3207a4ed3df42cc76c795b2/src/robomaster/client.py) | `Client` for the binary EP protocol and `TextClient` for Tello: threads, reply matching, timeouts. |
| [`src/robomaster/protocol.py`](https://github.com/dji-sdk/RoboMaster-SDK/blob/ff6646e115ab125af3207a4ed3df42cc76c795b2/src/robomaster/protocol.py) | Binary message definitions (`Msg`, `Proto...` classes, `host2byte`). Imported everywhere; contents were not visible for this tour. |
| [`src/robomaster/dds.py`](https://github.com/dji-sdk/RoboMaster-SDK/blob/ff6646e115ab125af3207a4ed3df42cc76c795b2/src/robomaster/dds.py) | Subscription base class `Subject` and the UID map for data topics. Contents were not visible for this tour. |
| [`src/robomaster/chassis.py`](https://github.com/dji-sdk/RoboMaster-SDK/blob/ff6646e115ab125af3207a4ed3df42cc76c795b2/src/robomaster/chassis.py) | `Chassis` module, `ChassisMoveAction` and decoders for position, attitude, velocity, ESC, IMU, SBUS and status data. |
| [`src/robomaster/armor.py`](https://github.com/dji-sdk/RoboMaster-SDK/blob/ff6646e115ab125af3207a4ed3df42cc76c795b2/src/robomaster/armor.py) | Hit and infrared events, armor ID and name conversion, hit sensitivity. |
| [`src/robomaster/robotic_arm.py`](https://github.com/dji-sdk/RoboMaster-SDK/blob/ff6646e115ab125af3207a4ed3df42cc76c795b2/src/robomaster/robotic_arm.py) | Arm `move`, `moveto` and `recenter` in mm, plus position subscription. |
| [`src/multi_robomaster/`](https://github.com/dji-sdk/RoboMaster-SDK/tree/ff6646e115ab125af3207a4ed3df42cc76c795b2/src/multi_robomaster) | Multi-robot layer: `multi_robot.py` (scan, IDs, run), `multi_group.py` (groups), `multi_module.py` (fan-out calls), `tool.py` (Tello sockets). |
| [`examples/15_multi_robot/`](https://github.com/dji-sdk/RoboMaster-SDK/tree/ff6646e115ab125af3207a4ed3df42cc76c795b2/examples/15_multi_robot) | Separate example folders for several EPs (`multi_ep/`) and several drones (`multi_drone/`). |
| [`examples/plaintext_sample_code/RoboMasterEP/connection/`](https://github.com/dji-sdk/RoboMaster-SDK/tree/ff6646e115ab125af3207a4ed3df42cc76c795b2/examples/plaintext_sample_code/RoboMasterEP/connection) | Network and UART samples for the plain-text protocol, usable without the SDK. See `network/robot_connection.py`. |
| [`lib/libmedia_codec/`](https://github.com/dji-sdk/RoboMaster-SDK/tree/ff6646e115ab125af3207a4ed3df42cc76c795b2/lib/libmedia_codec) | C++ H.264 and Opus decoder with Python bindings. `src/media_codec.h` holds the code; the rest is mostly bundled pybind11 and FFmpeg. |
| [`docs/source/`](https://github.com/dji-sdk/RoboMaster-SDK/tree/ff6646e115ab125af3207a4ed3df42cc76c795b2/docs/source) | Developer guide source, including `python_sdk/`, `text_sdk/` and `extension_module/`. |

## To run it on your robot

- Network: if the PC has several adapters, set `LOCAL_IP_STR` and `ROBOT_IP_STR` in `src/robomaster/config.py`. Both are `None` by default.
- Connection mode: most examples use `conn_type="sta"`, so PC and robot must share a network. Change it to `ap` in each script for a direct link.
- Custom robots: modules address EP devices by fixed IDs. Chassis and arm moves go to `host2byte(3, 6)`; armor uses `host2byte(24, 1)`. A team-built robot must answer the same protocol, or each module must be rewritten.
- Wheel order: `drive_wheels` in `src/robomaster/chassis.py` takes w1 front right, w2 front left, w3 rear left, w4 rear right, in rpm. Positive drives forward. Remap this for another mecanum wheel chassis.
- Speed limits: `ChassisMoveAction.encode()` clamps `spd_xy` to 0.5 to 2.0 and `spd_z` to 10 to 540, then scales them for EP firmware (`160 * spd_xy - 70`). Replace these for another chassis.
- Decoder build: `setup.py` does not build `libmedia_codec`. Use `setup_with_lib.py`, which needs CMake (3.1.0 or later on Windows). On Windows it also needs FFmpeg and Opus DLL folders that the file list for this tour did not show.
- Multi-drone scan: `get_subnets()` in `src/multi_robomaster/tool.py` only searches networks with netmask 255.255.255.0. Edit it for any other network layout.

## Worth reusing

- `RobotConnection` in `examples/plaintext_sample_code/RoboMasterEP/connection/network/robot_connection.py`: plain-text EP control using only the Python standard library.
- `PyH264Decoder` and `PyOpusDecoder` in `lib/libmedia_codec/src/media_codec.h`: stream decoding for Python. Needs FFmpeg (4.2.2 headers bundled), Opus and pybind11.
- `Client.send_sync_msg` and its `_ack_*` helpers in `src/robomaster/client.py`: request and reply matching with a timeout but no resend. Depends on `protocol.Msg` and `conn.Connection`.
- `Subject` classes in `src/robomaster/chassis.py`: a clear pattern for typed telemetry with `struct.unpack`. Depends on `dds.py` and the scaling checkers in `util.py`.
- `MultiRobotBase.run` in `src/multi_robomaster/multi_robot.py`: small pattern that runs one task thread per robot group and joins them all.

## Watch out

- Runaway risk: `drive_wheels` defaults to `timeout=None`, and `02_wheel.py` passes no timeout. Pass `timeout` as `03_speed.py` does, and send zero speed at the end.
- Turn signs differ: by the example comments, a left turn is `z=+90` in `chassis.move` but `z=-30` in `chassis.drive_speed`. The gimbal example comments also disagree on which yaw sign is left. Test at low speed.
- Errors are quiet: `send_sync_msg` logs a timeout and returns `None`, and calls such as `get_version` and `get_sn` catch exceptions and also return `None`. Check every return value.
- Group speed bug: `MultiRmModule.drive_speed` in `src/multi_robomaster/multi_module.py` calls `drive_wheels` instead of `drive_speed`.
- More group bugs: `RMGroup.play_sound` always returns `False`, `RMGroup.sensor` asks for a module that is never registered, and `MultiEP.number_id` calls `_number_prompt`, which its classes do not define.
- Arm position: `ArmSubject.decode` in `src/robomaster/robotic_arm.py` reads x and y as unsigned integers, so a negative position would show as a very large number.
- Hit sensitivity: the `set_hit_sensitivity` comment says a larger value is less sensitive, but the code lowers the peak thresholds as the value rises. Test it on the robot.
- Licenses are mixed: the SDK is Apache-2.0, the bundled FFmpeg headers are LGPL 2.1 or later, and pybind11 is BSD-style. Check each before redistributing the decoder.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
