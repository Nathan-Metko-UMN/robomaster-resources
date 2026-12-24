# 3SE Referee: referee system UART module for XRobot / LibXR (2025 protocol)

<!-- source: https://github.com/3SE-xrobot-dev/Referee -->
<!-- section: embedded/referee-ui -->
<!-- about: C++ referee system module for XRobot / LibXR (2025 protocol): parses serial data into topics and sends client UI, sentry and radar decisions; 3SE fork of the QDU module. -->

C++ firmware module that reads the RoboMaster referee system serial link, checks and parses the data, and publishes it as LibXR topics. It also sends client UI shapes, sentry and radar decisions, video link channel commands and custom controller data. 3SE's fork of the QDU-Robomaster module.

[Repository](https://github.com/3SE-xrobot-dev/Referee) · C++ · 2025 · license: Apache-2.0 · last change 2026-10-06

## What you need

- LibXR (provides the UART driver, threads and topics)
- XRobot module tooling (`xrobot` command)
- `QDU-Robomaster/CMD` module, a listed dependency even if `cmd` is set to `nullptr`
- A board support package that registers the UART with `XR_REGISTER`
- One UART wired to the referee system or the video link, 115200 baud by default, 8N1

## Build and run

1. Register the UART connected to the referee system or video link in your board support package with `XR_REGISTER`.
2. Add an instance. The README only shows the upstream command, `xrobot instance add QDU-Robomaster/Referee`, which names the QDU module and not this fork.
3. In the YAML config set `uart` to the registered name (example: `usart1`) and `cmd` to a CMD instance written as `'&id'`, or to `nullptr`.
4. Set `param`: the example uses `task_stack_depth_uart: 1536` (default 2048), `baudrate: 115200`, the four topic names and `thread_priority_uart` MEDIUM.
5. List modules that subscribe at construction, such as `QDU-Robomaster/SuperPower` and `QDU-Robomaster/SentryProtocol`, after the Referee instance.
6. Optional check: enable `BUILD_TESTING` in the build, then run `ctest -R referee_types_test`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/3SE-xrobot-dev/Referee/blob/main/README.md) | Chinese and English text: behavior, send functions, parameters, topics and a YAML example |
| [`Referee.hpp`](https://github.com/3SE-xrobot-dev/Referee/blob/main/Referee.hpp) | The module header: `Referee` class with parsing, topics, UI and decision sending |
| [`RefereeTypes.hpp`](https://github.com/3SE-xrobot-dev/Referee/blob/main/RefereeTypes.hpp) | Shared `RobotGameRefereePack` and its component types; can be included by host-side programs |
| [`tests/`](https://github.com/3SE-xrobot-dev/Referee/tree/main/tests) | Tests; the README describes `referee_types_test`, which checks struct size and field offsets |
| [`CMakeLists.txt`](https://github.com/3SE-xrobot-dev/Referee/blob/main/CMakeLists.txt) | CMake build file for the module |
| [`LICENSE`](https://github.com/3SE-xrobot-dev/Referee/blob/main/LICENSE) | Apache-2.0 license text |

## Good to know

- Targets the 2025 referee protocol. Compare command IDs and data layouts with the current season's protocol before use; frames with an unknown ID or a short data segment are dropped.
- Handles commands 0x0001 to 0x0310 (robot and match data), 0x0A01 to 0x0A06 (radar link) and 0x0F01 / 0x0F02 (video channel replies). Checks header CRC8 and frame CRC16.
- Publishes `chassis_ref` (power limit, buffer energy in J), `launcher_ref` (barrel heat, launcher data, buffs) and `robot_game_ref` (match state, HP, 17 mm allowance, positions). Names are configurable.
- `radar_ref` is marked "Create" while the other three topics are marked "Publish". Check in `Referee.hpp` whether radar data is actually published before relying on it.
- With `cmd` set, video-link keyboard and mouse data (0x0304) uses the same input slot as the DR16 receiver module. WASD gives +/-0.5 chassis command, doubled with Shift; the left button fires. It does not command the friction wheels.
- The receive thread sleeps 10 ms after each loop, in which it reads one frame. Check that this keeps up with your incoming frame rate.
- `RobotGameRefereePack` is a packed 92-byte struct. The documented test checks only its layout at compile time, not parsing or serial communication.
- Forked from QDU-Robomaster/Referee at commit `786d041`. The README does not list what 3SE changed, so compare with upstream, which may be newer.
- The README gives no full firmware build or flash steps, supported boards, or measured results. Apache-2.0 license.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
