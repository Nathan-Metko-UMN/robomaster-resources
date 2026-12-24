# CMD: LibXR module that merges remote and host input into robot commands, QDU RoboMaster

<!-- source: https://github.com/QDU-Robomaster/CMD -->
<!-- section: embedded/frameworks -->
<!-- about: Single-header LibXR module from Qingdao University that merges DR16, VT13 and host input into chassis, gimbal and launcher command topics. -->

A single-header C++ module by QDU-Robomaster (Qingdao University) for robots built on the LibXR framework. It takes input from the DR16 and VT13 remote controllers and from a host or automatic control source, then publishes chassis, gimbal and launcher commands. It is one building block, not full robot firmware.

[Repository](https://github.com/QDU-Robomaster/CMD) · C++ · WEILAI (Qingdao University) · license: Apache-2.0 · last change 2026-12-20

## What you need

- LibXR (no version given)
- The `xrobot` command-line tool, used to add the module instance
- Modules that write the input data, such as DR16 and VT13
- No hardware of its own

## Build and run

1. In a project that uses LibXR and `xrobot`, run `xrobot instance add QDU-Robomaster/CMD` to write an instance with default values into the YAML configuration.
2. Set `mode` to `CMD::Mode::CMD_OP_CTRL` (operator, default) or `CMD::Mode::CMD_AUTO_CTRL` (automatic). Rename the three topics if needed; defaults are `chassis_cmd`, `gimbal_cmd`, `launcher_cmd`.
3. List the CMD instance before modules that take a `CMD&` parameter (DR16, VT13, Gimbal), and give those modules its instance id, for example `cmd`.
4. Feed remote data with `FeedRC(...)` and host data with `FeedAI(...)`. `FeedRC` without a source argument counts as DR16.
5. Subscribe to the three topics in the chassis, gimbal and launcher code. Switch modes with `SetCtrlMode(...)` or by activating the mode's event ID on `GetEvent()`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/QDU-Robomaster/CMD/blob/master/README.md) | Purpose, source selection rules, interface, constructor, topics and YAML example, in Chinese and English |
| [`CMD.hpp`](https://github.com/QDU-Robomaster/CMD/blob/master/CMD.hpp) | The module's only C++ source file |
| [`CMakeLists.txt`](https://github.com/QDU-Robomaster/CMD/blob/master/CMakeLists.txt) | CMake file for the module |
| [`.github/`](https://github.com/QDU-Robomaster/CMD/tree/master/.github) | GitHub configuration; contents not shown in the file list |
| [`LICENSE`](https://github.com/QDU-Robomaster/CMD/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- A remote becomes the active source when its data has `chassis_online` true and contains an operation: a chassis or gimbal axis above 0.05 in absolute value, a `self_define` other than `NONE`, or `isfire` true.
- The active remote is kept while it is online. If it drops, CMD switches to the other remote if that one is online; if both are offline, all-zero data is used.
- In operator mode, only remote data is published. In automatic mode, chassis and gimbal commands each come from the AI data when its matching online flag is true, otherwise from the remote. The launcher fires only when both AI and remote set `isfire`.
- Each `FeedRC` or `FeedAI` call processes and publishes at once in the caller's context, and topic and event callbacks run there too. Keep callbacks short if the caller is time-critical.
- Remote state changes raise `CMD_EVENT_START_CTRL` (`0x13212508`, online) or `CMD_EVENT_LOST_CTRL` (`0x13212509`, offline) on CMD's own event, which other modules can use for start and stop logic.
- The gimbal command carries yaw, pitch and roll plus first and second derivatives. The chassis command carries x, y, z (rotation) and a `self_define` mode: `NONE`, `BOOST` or `STRETCH`. The launcher command is only `isfire`.
- The README does not cover building or flashing, installing `xrobot`, supported boards, tests, units of the control values, or whether calls from several threads are safe.
- Apache-2.0 license. Created 2025-09-19, last changed 2026-12-20. No target season or robot type is stated.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
