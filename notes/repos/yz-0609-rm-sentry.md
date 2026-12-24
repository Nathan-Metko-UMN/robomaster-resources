# rm-sentry: STM32F407 sentry firmware with omni wheel chassis (team and season not stated)

<!-- source: https://github.com/yz-0609/rm-sentry -->
<!-- section: embedded/robot-code -->
<!-- about: Sentry firmware for STM32F407 and FreeRTOS with omni wheel chassis, gimbal, shooter and a CRC-checked USB link to the onboard computer; swerve code is included but not integrated. -->

Embedded control firmware in C and FreeRTOS for a sentry: chassis, gimbal, shooter, attitude estimation and a USB link to the onboard computer. Published by GitHub user yz-0609 on top of Hunan University's basic_framework. The default build is an omni wheel chassis on one board; the swerve code is unfinished.

[Repository](https://github.com/yz-0609/rm-sentry) · C · license: see repository · last change 2026-12-12

## What you need

- Main controller with STM32F407IGHx (Cortex-M4F); the exact board is not named
- BMI088 IMU on SPI1
- Chassis: 4 x M3508 on omni wheels
- Gimbal: GM6020 for yaw and GM6020 for pitch
- Shooter: 2 x M3508 friction wheels and 1 x M2006 feeder wheel
- DT7/DR16 remote control on USART3; referee system on USART6 at 115200 bit/s
- Onboard computer on USB CDC for navigation and vision (its software is not described)
- Arm GNU Toolchain and Make (`mingw32-make` in the VS Code tasks); no versions given
- DAP-Link with OpenOCD, or J-Link with J-Flash

## Build and run

1. Check the tools with `arm-none-eabi-gcc --version` and `mingw32-make --version`.
2. In `application/robot_def.h`, enable exactly one of `ONE_BOARD` (default), `CHASSIS_BOARD` or `GIMBAL_BOARD`, and set wheelbase, track width, wheel size and gimbal zero positions.
3. Set motor bus, ID, direction and PID values in the init code of each application (chassis, gimbal, shooter).
4. Build with `mingw32-make -j4` (or `make -j4` with GNU Make). Output is `build/basic_framework.elf`, `.hex` and `.bin`.
5. Flash with `mingw32-make download_dap` for DAP-Link or `mingw32-make download_jlink` for J-Link. VS Code tasks and debug configurations are in `.vscode/`.
6. Before the first test, calibrate mechanical parameters and motor directions. Then lift the chassis, remove all projectiles, and check zero-force mode, emergency stop and loss of vision data.
7. Remote modes, left/right switch: down/down zero force, down/middle friction wheels only, down/up manual fire, middle/down match mode, up/down manual driving, up/middle spinning, up/up vision gimbal and fire with chassis at zero force.
8. The remote's thumbwheel triggers the emergency stop above a threshold of 300. To recover, release it and set the right switch to up.

## Where things are

| Path | What is there |
|---|---|
| `application/robot.c` | Robot initialization and the order in which the applications run |
| `application/robot_task.h` | FreeRTOS tasks, priorities and periods |
| `application/robot_def.h` | Board selection, mechanical parameters and control data types |
| `application/cmd/robot_cmd.c` | Remote and vision input, mode switching, emergency stop |
| `application/chassis/chassis.c` | Current omni wheel chassis control |
| `application/chassis/steering.c` | Swerve candidate, off by default; settings and interface in steering.h |
| `application/gimbal/gimbal.c` | Yaw and pitch control |
| `application/shoot/shoot.c` | Friction wheels, feeder wheel and jam reversal |
| `modules/motor/DJImotor/dji_motor.c` | DJI motor driver: CAN grouping, feedback parsing and PID loops |
| `modules/motor/power_control.c` | Drive power control and supercapacitor interface |
| `modules/master_machine/master_process.c` | USB protocol with the onboard computer; data structures in usb_typdef.h |
| `modules/imu/ins_task.c` | BMI088 sampling and attitude estimation |

## Good to know

- Swerve is not ready to use: `STEERING_CANDIDATE_ENABLE=0`, `steering.c` is missing from the `Makefile`, and integration and robot testing are still open. It must replace the existing chassis entry point, not run beside it.
- The swerve design assumes direct-drive GM6020 steering with continuous rotation, 4 x M3508 drive on CAN1 and 4 x GM6020 on CAN2. Wheel positions, wheel size, reduction ratio, steering zeros, directions and PID need calibration.
- Power control covers only the four drive motors, so it does not limit total power of an eight-motor swerve chassis.
- INS and motor tasks are set to 1 ms, the robot task (command, chassis, gimbal, shooter) to 5 ms and the online monitor to 10 ms. These are `osDelay()` values; real periods also depend on execution time and scheduling.
- The USB link receives navigation speed, gimbal targets and fire commands, checked with CRC8 on the header and CRC16 on the packet. In vision control modes, 120 ms without new data sets movement and spinning to zero and stops firing.
- The robot sends attitude, match status, RFID and robot status over USB. A chassis motion packet exists but is not enabled in `UsbSendData()`, so the onboard computer gets no chassis motion data by default.
- Two-board operation over CAN exists as conditional code (`CANComm`, IDs 0x311 and 0x312), but the default is one board. A UART vision link at 921600 bit/s is also kept as an option.
- The README gives no measured results, match record, team name or season. It says some older modules remain in the repository, so check the application configuration to see what is really enabled.
- GitHub could not identify the license (NOASSERTION). Read the `LICENSE` file, and the terms of the original basic_framework, before reusing code.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
