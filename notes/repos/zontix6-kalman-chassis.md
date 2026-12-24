# Kalman-Chassis (NSEonLu): STM32F427 A-board full-robot firmware with dual-board IMU fusion

<!-- source: https://github.com/ZONTIX6/Kalman-Chassis -->
<!-- section: embedded/robot-code -->
<!-- about: STM32F427 A-board firmware based on Hunan University's basic_framework, with power control, USB telemetry and dual-board IMU speed estimation; builds but is untested on a robot. -->

C firmware for a robot with chassis, gimbal and shooter on an STM32F427IIH6 A board, derived from Hunan University YueLu team's basic_framework. Adds power control, supercapacitor support, USB telemetry, PID auto-tuning and a Kalman chassis speed observer. It builds and passes automated checks but has not been flashed or tested on a robot.

[Repository](https://github.com/ZONTIX6/Kalman-Chassis) · C · license: MIT · last change 2026-11-22

## What you need

- STM32F427IIH6 A board as main controller
- Second A board under the robot as IMU source, for the speed fusion
- Default chassis: omni wheels in X layout; nine motors in total
- DBUS receiver on USART1; referee system on USART6 (UART7 optional)
- Power meter (enabled by default); optional supercapacitor, vision on USART3, video link on UART8
- DAPLink, J-Link or ST-Link debugger; OpenOCD or J-Flash
- Arm GNU Toolchain and MinGW Make; CMake 3.16 or newer for the CMake build
- Windows PowerShell for the supplied scripts
- Node.js for the USB dashboard; Python 3.10+ for the index scripts

## Build and run

1. Put MinGW Make on PATH. `scripts/build-board.ps1` finds the Arm GNU Toolchain on PATH or in the stm32cube bundles folder; direct Make or CMake needs it on PATH.
2. Set the target in `config/00_flash/board_flash_config.h`: 1 is the main board, 2 is the lower IMU board. The script option `-Board 1` or `-Board 2` also selects it.
3. Review wheel directions, gimbal limits and zero, PID, shooter and remote settings in `config/01_pid` to `config/05_remote`.
4. Build: `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/build-board.ps1 -Action Build`. Use `-Action Show` to print the selected configuration.
5. Connect the matching board, then run the same script with `-Action Flash`.
6. Manual build: `make -j8 PROFILE=atype-vehicle` (or `atype-bench`, `atype-direct`), then `make download_dap BUILD_DIR=build/atype-vehicle` (J-Link: `download_jlink`). Dual-board options must be passed explicitly.
7. Start the USB dashboard with `node tools/usb-telemetry/serve.cjs` and open `http://127.0.0.1:4173`.
8. Run the automated checks: `./scripts/validate-atype.ps1 -Python "<Python 3 executable>" -FirmwareMatrix -CMake`.

## Where things are

| Path | What is there |
|---|---|
| `config/README.md` | Guide to all settings, build examples and which parameter source takes priority |
| `config/00_flash/board_flash_config.h` | Board selection, build folders and programmer |
| `config/02_chassis/chassis_config.h` | Chassis dimensions, wheel directions and follow mode |
| `config/30_velocity_observation/chassis_remote_imu_config.h` | IMU mounting, noise and timing limits for the fusion |
| `docs/atype-integration.md` | Wiring, CAN, units, modules and safety conditions |
| `docs/atype-validation.md` | Verification results and hardware acceptance checklist |
| `docs/dual-a-imu-integration.md` | Second A board: CAN1/CAN2 choice, wiring, offset and axis checks |
| `docs/chassis-velocity-fusion.md` | Speed fusion: observation, calibration and verification |
| `docs/kalman-chassis-test-and-acceptance.md` | Test order and acceptance manual for the real robot |
| `docs/chassis-power-control.md` | Power model, calculation, allocation and supercapacitor |
| `tools/usb-telemetry/README.md` | USB dashboard instructions |
| [`YUELU.md`](https://github.com/ZONTIX6/Kalman-Chassis/blob/main/YUELU.md) | Original basic_framework documentation |

## Good to know

- Not flashed, bench-tested or run on a robot as delivered. The README says host tests and compilation do not replace checks of communication, wheel direction, barrel heat, power or tuning.
- The Kalman speed estimate is observation only and is output on UART7. The referee system can move to UART7, but enabling it there together with the auxiliary device causes a compile error.
- The lower A board sends IMU data on CAN2, ID `0x180`, at 50 Hz. The preset offset from chassis center to chip is (0, +0.116, 0) m, and `CHASSIS_REMOTE_IMU_CONFIG_VERIFIED=0` marks the setup as not yet verified by measurement.
- For another robot, recheck chassis dimensions, wheel directions, gimbal limits and zero, PID gains, shooter settings, and IMU offset and orientation.
- Default power source is direct supply. The supercapacitor needs `CHASSIS_POWER_SOURCE_MODE=1`. The `atype-bench` profile locks gimbal and shooter and allows a 50 W fallback without a referee system.
- PID auto-tuning runs only in the bench profile, on selected chassis wheels. Saving parameters requires all nine motors to be stopped.
- Saved parameters use flash sectors 22 and 23 and valid ones override source values. Do not do a full chip erase if you want to keep them.
- USB is used for telemetry by default. USB vision needs `VISION_USE_VCP=1 USB_TELEMETRY_ENABLE=0`.
- The repository is MIT; HAL, FreeRTOS and CMSIS keep their own licenses. The README text is Chinese, and names a Gitee repository, `blue-has-qing/NSEonLu`, as the development source.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
