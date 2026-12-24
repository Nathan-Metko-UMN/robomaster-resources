# VT13: video link remote control receiver module for LibXR, QDU-Robomaster

<!-- source: https://github.com/QDU-Robomaster/VT13 -->
<!-- section: embedded/drivers -->
<!-- about: LibXR C++ module that reads VT13 video link remote control frames over UART and outputs stick, keyboard and mouse commands plus key events. -->

A single-header C++ module by QDU-Robomaster (Qingdao University) that parses the VT13 video link's remote control frames from a UART. It passes stick, keyboard and mouse input to the team's CMD module and emits events for switches, keys, dial and mouse. The README names no specific robot type.

[Repository](https://github.com/QDU-Robomaster/VT13) · C++ · WEILAI (Qingdao University) · license: Apache-2.0 · last change 2026-12-02

## What you need

- VT13 video link receiver connected over UART
- A UART that supports 921600 bit/s, registered in the board support package with `XR_REGISTER`
- LibXR firmware framework (version not stated)
- `QDU-Robomaster/CMD` module
- `xrobot` command-line tool to add the module instance

## Build and run

1. In a LibXR project, register the UART wired to the VT13 receiver with `XR_REGISTER` in the board support package.
2. Add a `QDU-Robomaster/CMD` instance to the module configuration. It must be listed before VT13.
3. Run `xrobot instance add QDU-Robomaster/VT13` to write the VT13 instance.
4. In the YAML entry, set `uart` to the registered UART name (example: `usart6`) and `cmd` to the id of the CMD instance.
5. Keep or change `task_stack_depth_uart` (default 1536) and `thread_priority_uart` (default `LibXR::Thread::Priority::HIGH`).
6. Bind robot actions to the event IDs from `GetEvent()`, for example with the EventBinder module.
7. Select the control source on the keyboard: Shift+Ctrl+Q for remote controller mode (default), Shift+Ctrl+E for keyboard and mouse mode.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/QDU-Robomaster/VT13/blob/master/README.md) | Chinese and English documentation: frame checks, control mapping, event IDs, constructor and YAML example |
| [`VT13.hpp`](https://github.com/QDU-Robomaster/VT13/blob/master/VT13.hpp) | The module source, the only C++ file in the listing |
| [`CMakeLists.txt`](https://github.com/QDU-Robomaster/VT13/blob/master/CMakeLists.txt) | CMake build file for the module |
| [`LICENSE`](https://github.com/QDU-Robomaster/VT13/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- The README already has full English text beside the Chinese, so it can be used without translation.
- The module sets the UART to 921600 bit/s, 8 data bits, no parity, 1 stop bit. Frames are 21 bytes with header `0xA9 0x53`; the last 2 bytes are a little-endian CRC-16/MCRF4XX of the first 19. Stick and dial values must lie in 364 to 1684.
- After more than 100 ms without a valid frame, it sends CMD zero controls with chassis and gimbal marked offline and clears toggle states. The first frame after recovery triggers no events.
- Remote mode: left stick drives chassis x and y, right stick X sets both chassis z and gimbal yaw, right stick Y sets pitch (nose-up negative), and the trigger fires.
- Keyboard and mouse mode: W/S set chassis `y` and A/D set `x`, the reverse of the stick axes in remote mode. Check this against your chassis code. Shift selects `BOOST`, the mouse moves the gimbal, and the left mouse button fires.
- Events cover the position switch, custom keys, pause, trigger, dial, keyboard and mouse (keyboard and mouse mode only). Shift, Ctrl and Shift+Ctrl give each keyboard key separate event IDs. Holding the dial up for 500 ms counts as a long press.
- A DR16 receiver module and VT13 can share one CMD instance, which picks the active source.
- The module depends on LibXR and the team's CMD module. For other firmware, you would need to port the parser and replace the CMD and event calls.
- The README gives no full build or flash steps, supported boards, LibXR version or test results. The license is Apache-2.0.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
