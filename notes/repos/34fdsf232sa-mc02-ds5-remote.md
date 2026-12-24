# MC02-DS5-Remote: wireless remote and telemetry for DM-MC02 robots (team not stated)

<!-- source: https://github.com/34fdsf232sa/MC02-DS5-Remote -->
<!-- section: tools/debugging -->
<!-- about: Pico 2 W firmware and Android app that link a PS5 pad or phone to a DM-MC02 robot, with 50 Hz telemetry over Wi-Fi or BLE. -->

Pico 2 W bridge firmware, a DM-MC02 adapter and an Android app that drive a robot from a PS5 DualSense pad or phone and return 50 Hz telemetry over Wi-Fi or BLE. Aimed at a serial-leg wheel-legged infantry and two omni wheel robots. The robot control firmware is not in this repository.

[Repository](https://github.com/34fdsf232sa/MC02-DS5-Remote) · Kotlin · license: not stated · last change 2026-12-23

## What you need

- Raspberry Pi Pico 2 W (README also names Pico W; the build command targets `pico2_w`)
- DM-MC02 main controller (STM32H723VGT6) with UART7 or UART10 free
- PS5 DualSense pad, or the app's virtual gamepad
- Android phone, minSdk 26 (targetSdk 35)
- 1N5819 or SS14 Schottky diode for the 5 V line
- 4-pin GH1.25 cable (A1257WV-S-4P connector)
- Pico SDK, Bluepad32 and CMake (versions not given)
- Optional: WPM-PRO-V2 wireless power meter

## Build and run

1. Wire MC02 UART7 or UART10: pin 1 (5V) through the diode, cathode toward the Pico, to VSYS (pin 39); pin 2 to GND (pin 38). Never feed 5 V to the 3V3 pin (36).
2. Cross the data lines: MC02 RX (pin 3) to Pico GP0 (pin 1), MC02 TX (pin 4) to Pico GP1 (pin 2). The link is 921600 baud, 8N1, 3.3 V logic.
3. In the MC02 firmware, drive `PC15` high as a push-pull output at init; without it the UART connector has no 5 V. Integrate the adapter from `firmware/mc02_adapter/`.
4. Configure: `PICO_SDK_PATH=~/.local/opt/pico-sdk BLUEPAD32_ROOT=~/.local/opt/bluepad32 cmake -S firmware/pico_bridge -B firmware/pico_bridge/build -DPICO_BOARD=pico2_w`
5. Build with `cmake --build firmware/pico_bridge/build -j$(nproc)`, then load the resulting `.uf2` onto the Pico 2 W.
6. Get the Android APK by pushing a branch or manually triggering `.github/workflows/android-app.yml`; it runs tests and outputs release and debug APKs.
7. Join Wi-Fi `MC02-RL-XXXX` (password `mc02balance`); the bridge listens at `192.168.4.1:14550` over UDP. BLE works without changing Wi-Fi.
8. In the app, check the link page, then set axes and buttons on the key mapping page and save them to Pico flash. An offline 50 Hz simulation mode is also available.

## Where things are

| Path | What is there |
|---|---|
| `protocol/include/ds5_remote/protocol.h` | Shared frame definitions for Pico (C11), MC02 (C++20) and Android; read this first |
| `firmware/pico_bridge/` | Pico 2 W firmware: DualSense over Classic Bluetooth, key map in flash, Wi-Fi access point, BLE |
| `firmware/mc02_adapter/include/ds5_remote/` | MC02-side frame parser with resynchronization, plus watchdog adapter |
| [`android_app/`](https://github.com/34fdsf232sa/MC02-DS5-Remote/tree/main/android_app) | Kotlin and Jetpack Compose app with six pages and the 3D CAD assets |
| `docs/UI_DESIGN_SYSTEM_V3.md` | App design system specification |
| `docs/ui_preview_v3.html` | Interactive browser preview of the six app pages |
| `.github/workflows/android-app.yml` | Cloud build: unit tests, signature check and APK packaging |

## Good to know

- Frames start with `0xA5 0x5A`, are little-endian and end in CRC-16/CCITT-FALSE. Commands reach the MC02 at 100 Hz (22 B); telemetry returns at 50 Hz in 84 B and 96 B frames, kept under the MC02's 128 B DMA limit.
- A physical DualSense has priority over the phone's virtual gamepad. Virtual control is sent at 50 Hz and zeroes after a 300 ms timeout; using it on a robot requires updated Pico firmware.
- Arming and safety interlocks are decided by the MC02 firmware, not the app. The app sends 3 emergency stop frames per press, so test the stop path in your own robot code.
- The app logs 153 CSV columns: 133 from the robot, 19 from the power meter and an event marker. It keeps recording with the screen locked. It also has 5 key map presets, four of them in the style of other RoboMaster teams.
- For another robot, map the inputs in your own MC02 code; the Pico firmware is shared. The 38-link 3D model, leg views, stand-up routes and policy page are specific to the `MC02-Infantry` robot.
- Version 3.1.0 was adapted to `MC02-Infantry` commit `f3aeb4b`; 3.1.1 added the virtual gamepad. That robot firmware is only referenced; the README gives no link to it.
- IMU orientation and standing zero are calibrated by the MC02 firmware. The app's old five-step calibration wizard was removed, although the GitHub description still mentions calibration.
- The README is headed v3.1.1, while the library index lists v3.1.4 as not robot-tested. The README gives no latency, range or robot test results.
- No license is stated, so ask the author about reuse terms. The Wi-Fi password is published in the README; change it before use at an event.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
