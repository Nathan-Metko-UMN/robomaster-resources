# Remote Control: Android BLE app and STM32H723 driver to replace the DT7 (2027)

<!-- source: https://github.com/Norlive666/remote-control -->
<!-- section: electrical/communication -->
<!-- about: Android app with joysticks, sliders and custom buttons that replaces the DT7 over a BT630 BLE module, with an STM32H723 receiver driver in C. -->

Android app that drives a robot over Bluetooth LE as a low-cost substitute for the DJI DT7 remote, plus a C receiver driver for the STM32H723VGT6. It has two joysticks, four slider channels and custom buttons (momentary, short/long press, toggle). App v1.12.2, by GitHub user Norlive666, team not stated.

[Repository](https://github.com/Norlive666/remote-control) · Kotlin · 2027 · license: MIT · last change 2026-11-19

## What you need

- Android phone, Android 8.0 or later
- Feasycom FSC-BT630 BLE module with UART pass-through firmware, 115200 baud, 8N1
- STM32H723VGT6 board with UART8 (PE0 RX, PE1 TX) and TIM5 free, 3.3 V logic
- STM32 HAL project (HAL/RCC including RCCEx, startup file, system clock)
- To build the app: JDK 17 and Android SDK 35
- To sign the APK: Python 3 and Android SDK Build Tools 35.0.0
- Optional: X5 Lite USB-C gamepad in native Android mode
- Optional tuning: VS Code, OpenOCD, DAPLink or ST-Link, rc-tune extension v0.1.1 (Windows or Linux)

## Build and run

1. Install the v1.12.2 APK from the GitHub releases page on the phone.
2. Wire PE1 (TX) to module RX and PE0 (RX) to module TX, with common ground. Power the module according to its own specification.
3. Add `remote_control.c` and `remote_control.h` from `stm32/h723/` to your HAL project.
4. After all peripheral init, call `RC_Init(115200U)` and check for `HAL_OK`. The baud rate must match the module. Direct wiring uses the default `RC_RX_INVERT=0`.
5. In your control loop call `RC_GetState(&state)` and use `axes[0..3]` and `sliders[0..3]` only if `link_valid` and `enabled` are true and `stopped` is false.
6. In the app, allow nearby devices and precise location, turn on phone location, tap the FSC-BT630 card, pick the module, then switch on enable by hand.
7. To build the app: in `android/` run `./gradlew testDebugUnitTest assembleRelease`. The APK is unsigned; sign it with `tools/sign-apk.py` and your own key.
8. To check the driver: run `tests/c/run.sh` on the host. `tools/compile-stm32.sh` does the target compile and needs a matching STM32Cube firmware folder.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Norlive666/remote-control/blob/codex/remote-control/README.md) | Features, setup, behavior on disconnect, version notes (Chinese) |
| `stm32/h723/` | Current UART8 receiver driver source for the STM32H723 |
| `docs/stm32.md` | Wiring, configuration and integration order for the driver |
| `docs/bt630-porting.md` | BT630 porting, signal inversion and troubleshooting, including BLE write error -5 |
| `protocol/README.md` | 20-byte frame format, CRC and example frames |
| `docs/rc-tune-guide.md` | Firmware setup and use of rc-tune, which lets the phone write `g_rc` on the STM32 over the local network and a debug probe |
| `docs/validation.md` | Verification records and the limits of what was tested |
| [`android/`](https://github.com/Norlive666/remote-control/tree/codex/remote-control/android) | Android app source, Gradle project |
| [`vscode/`](https://github.com/Norlive666/remote-control/tree/codex/remote-control/vscode) | VS Code related files; the README describes the rc-tune extension |
| [`tests/`](https://github.com/Norlive666/remote-control/tree/codex/remote-control/tests) | Tests, including the host C driver tests in `tests/c/` |
| [`tools/`](https://github.com/Norlive666/remote-control/tree/codex/remote-control/tools) | APK signing and STM32 compile scripts |
| [`THIRD_PARTY_NOTICES.md`](https://github.com/Norlive666/remote-control/blob/codex/remote-control/THIRD_PARTY_NOTICES.md) | Third-party sources and licenses |

## Good to know

- Nominal send rate is 50 Hz (1000 bytes/s). The app waits 20 ms after each completed write, so the real rate is lower. Old control frames are not queued.
- The driver zeroes output, disables and sets stopped after 300 ms without a valid new frame. If only the MCU timed out and the app is still enabled, output resumes with the first valid frame.
- After a Bluetooth reconnect, enable stays off until the operator turns it on again. Retries wait 1, 2, 4, 5 and 5 s. By default, moving the app to the background disconnects; a setting can keep the link alive.
- There is no acknowledgment from the STM32. Connected status and the frame count in the app only show the BLE link and submitted writes, not that the robot received anything.
- The driver does not control motors. Joystick axes range from -1000 to 1000 and sliders from 0 to 1000; your code must map them to motion.
- Only the BT630 UUIDs (service FFF0, write FFF2, notify FFF1) and the H723 are supported. Another module or MCU needs porting. `RC_Init()` returns `HAL_BUSY` if TIM5 or UART8 transfers are already in use.
- Current apps send v2 four-slider frames and need driver v3.0.0 or later. Driver v4.0.0 changed init to `RC_Init(baud)`. The v4.0.0 release zip is the older USART3 version; use the repository source for UART8.
- The README says tests and compile checks do not replace board tests. The v1.12.2 settings page fix for clipping on a Redmi Turbo 5 Max and X5 Lite gamepad support still need confirmation on real devices.
- Project code is MIT. The BLE connection code is adapted from bt_mcu under Mulan PSL v2, so check THIRD_PARTY_NOTICES.md before reuse. The README does not discuss whether the link is allowed in RoboMaster matches.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
