# DR16: remote control receiver module for LibXR firmware, QDU RoboMaster

<!-- source: https://github.com/QDU-Robomaster/DR16 -->
<!-- section: embedded/drivers -->
<!-- about: LibXR C++ module from Qingdao University that parses DR16 receiver DBUS data into chassis, gimbal and fire commands, with key, switch and mouse events. -->

A single-header C++ module from QDU RoboMaster (Qingdao University) that reads DBUS frames from a DR16 receiver over UART and turns them into chassis, gimbal and fire commands for the team's CMD module. It is built on LibXR and also publishes key, switch and mouse events.

[Repository](https://github.com/QDU-Robomaster/DR16) · C++ · WEILAI (Qingdao University) · license: Apache-2.0 · last change 2026-12-24

## What you need

- DR16 receiver with its DBUS output wired to a UART
- Main controller whose board support package registers that UART with `XR_REGISTER`
- LibXR (no version given)
- `QDU-Robomaster/CMD` module, which receives the parsed data
- `xrobot` command-line tool to add the module instance

## Build and run

1. Register the UART connected to the receiver in your board support package with `XR_REGISTER`.
2. Add a `QDU-Robomaster/CMD` instance to the configuration. It must come before DR16 in the `modules:` list.
3. Run `xrobot instance add QDU-Robomaster/DR16` to write the DR16 instance.
4. In that instance, set `uart` to the registered UART name (example: `usart3`) and `cmd` to the id of the CMD instance (example: `cmd`).
5. Optionally change `task_stack_depth_uart` (default 2048, example uses 1536) and `thread_priority_uart` (default `LibXR::Thread::Priority::HIGH`).
6. To react to keys, switches or mouse buttons, bind the event IDs from `GetEvent()`, for example with the EventBinder module.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/QDU-Robomaster/DR16/blob/master/README.md) | Chinese and English documentation: input mapping, event IDs, constructor, YAML example |
| [`DR16.hpp`](https://github.com/QDU-Robomaster/DR16/blob/master/DR16.hpp) | The module source, the only C++ file in the repository |
| [`CMakeLists.txt`](https://github.com/QDU-Robomaster/DR16/blob/master/CMakeLists.txt) | CMake build file for the module |
| [`.github/`](https://github.com/QDU-Robomaster/DR16/tree/master/.github) | GitHub configuration folder; contents not listed |
| [`LICENSE`](https://github.com/QDU-Robomaster/DR16/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- The README is already bilingual, so an English reader can use it directly.
- The module sets the UART itself: 100000 bit/s, even parity, 8 data bits, 1 stop bit. Its thread reads one 18-byte frame every 5 ms with a 4 ms timeout.
- Frames are dropped if a stick channel is outside 364 to 1684 or a switch reads 0. After more than 100 ms without a valid frame, it sends zero commands and marks chassis and gimbal offline.
- Chassis: left stick plus WASD sets x and y, and the negated right stick X sets z. Values are limited to -1 to 1. The negated right stick X also drives gimbal yaw.
- Gimbal: negated right stick minus mouse movement scaled by 20/32768. Nose-up pitch is negative.
- C or the wheel at minimum (364) selects `STRETCH` chassis mode, which wins over `BOOST` (Shift or the wheel at maximum, 1684). The wheel at minimum also fires, as does the left mouse button.
- Key events trigger on press. Holding Shift, Ctrl or both shifts the event ID, so one key can carry four actions. Mouse buttons also have release events.
- The only listed `Param` settings are stack depth and thread priority. The README shows no option for changing the input mapping, so a different layout probably means editing `DR16.hpp`.
- The README gives no full firmware build or flash steps, supported board list, LibXR version or test results. License is Apache-2.0.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
