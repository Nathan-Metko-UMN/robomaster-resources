# Referee: referee system UART module for LibXR robots, Qingdao University (2025 protocol)

<!-- source: https://github.com/QDU-Robomaster/Referee -->
<!-- section: embedded/referee-ui -->
<!-- about: Qingdao University C++ module for LibXR that parses the 2025 referee serial protocol, publishes topics, and sends client UI, sentry and radar commands. -->

A C++ module by Qingdao University's RoboMaster team that reads the referee system serial link, checks and parses each frame, and publishes the data as topics. It also sends client UI drawings plus sentry and radar decisions. It is one module of a larger LibXR-based code base, not a complete robot program.

[Repository](https://github.com/QDU-Robomaster/Referee) · C++ · WEILAI (Qingdao University) · license: Apache-2.0 · last change 2026-12-06

## What you need

- LibXR (provides `LibXR::UART`, threads and topics; version not stated)
- `QDU-Robomaster/CMD` module, for keyboard and mouse forwarding
- The `xrobot` command-line tool, used to add the module instance
- A board support package that registers the UART through `XR_REGISTER`
- A UART wired to the referee system or the video link, 115200 baud by default, 8N1

## Build and run

1. Run `xrobot instance add QDU-Robomaster/Referee` in your XRobot project to write an instance into the robot YAML configuration.
2. Set `uart` to a UART name registered by your board support package, for example `usart1`.
3. Set `cmd` to a `QDU-Robomaster/CMD` instance, written as `'&id'`, to accept video-link keyboard and mouse input. Use `nullptr` to disable it; `BindCMD(CMD&)` can attach one later.
4. Check `param`: `baudrate` 115200, `task_stack_depth_uart` (default 2048, the example uses 1536), the four topic names and `thread_priority_uart`.
5. List modules that subscribe to its topics at construction, such as `SuperPower` and `SentryProtocol`, after this instance.
6. Subscribe to `chassis_ref`, `launcher_ref` or `robot_game_ref` in your own modules.
7. To send sentry decisions, update the stored 0x0120 data with setters such as `SetNeedBullet` or `SetSwitchMode`, then call `SendSentryPack()`. Use `SendStudentCmd` for robot interaction frames (0x0301).
8. Optional layout check: enable `BUILD_TESTING` in the build, then run `ctest -R referee_types_test`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/QDU-Robomaster/Referee/blob/master/README.md) | Chinese and English text: behavior, message layout, constructor parameters, topics and a YAML example |
| [`Referee.hpp`](https://github.com/QDU-Robomaster/Referee/blob/master/Referee.hpp) | The `Referee` module class; there is no separate .cpp file at the top level |
| [`RefereeTypes.hpp`](https://github.com/QDU-Robomaster/Referee/blob/master/RefereeTypes.hpp) | Shared types, including the 117-byte `RobotGameRefereePack`; host-side programs can include it directly |
| [`tests/`](https://github.com/QDU-Robomaster/Referee/tree/master/tests) | Test folder; the README describes `referee_types_test`, a compile-time check of struct size and field offsets |
| [`CMakeLists.txt`](https://github.com/QDU-Robomaster/Referee/blob/master/CMakeLists.txt) | CMake build file for the module |
| [`LICENSE`](https://github.com/QDU-Robomaster/Referee/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- Targets the 2025 referee protocol. Compare command IDs and data layouts with the current season's protocol document before use. Frames with an unknown command ID or a short data segment are dropped.
- Handles 0x0001 to 0x0310 (robot and game data), 0x0A01 to 0x0A06 (radar link) and 0x0F01/0x0F02 (video channel replies). Headers are checked with CRC8 and whole frames with CRC16.
- The receive thread sleeps 10 ms after each loop. The README gives no measured latency or frame loss, so test this at your real message rate.
- `robot_game_ref` has no timestamp, and fields stay 0 until their first frame arrives. Record arrival time yourself, and compare `shot_seq` or `hurt_seq` between packets to detect new shots or damage.
- The README lists `radar_ref` as "Create" while the other three topics are "Publish". Check `Referee.hpp` to see whether radar data is actually published before relying on it.
- Video-link control (0x0304) uses the same CMD input slot as the team's `DR16` module. W/A/S/D give chassis commands of 0.5, doubled with Shift; the mouse moves the gimbal and the left button fires.
- Client UI helpers build lines, rectangles, circles, ellipses, arcs, numbers and text. They are sent singly or in groups of 2, 5 or 7. `GetRobotID()` and `GetClientID(robot_id)` supply the IDs.
- The README gives no supported board list, LibXR version or full build and flash steps. Its example parameters come from `User/RobotConfig/omni_infantry_3.yaml` in the team's bsp-dev-c project, a useful reference for a full setup.
- Licensed under Apache-2.0. Created 2026-01-24, last changed 2026-12-06. The README is already bilingual, so its English half can be used directly.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
