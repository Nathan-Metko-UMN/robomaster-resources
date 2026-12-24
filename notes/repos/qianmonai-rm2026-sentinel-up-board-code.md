# Sentry gimbal-board firmware on STM32H723, Fuzhou Wetland (Fuzhou University), 2026

<!-- source: https://github.com/QianmoNai/RM2026_sentinel_up_board_code -->
<!-- section: embedded/robot-code -->
<!-- about: STM32H723 gimbal-board firmware for Fuzhou University's 2026 sentry: dual-yaw gimbal, shooter with heat check, USB vision link and auto-scan, built on Hunan University's basic_framework. -->

C and FreeRTOS firmware for the upper (gimbal) board of the Fuzhou University sentry. It runs a dual-yaw gimbal, a two-wheel shooter, remote input and a USB vision link. It sends chassis commands over CAN to a separate board; chassis control is not started here. Based on Hunan University's basic_framework.

[Repository](https://github.com/QianmoNai/RM2026_sentinel_up_board_code) · C · FZSD (Fuzhou University) · 2026 · license: MIT · last change 2026-12-05

## What you need

- Main controller with STM32H723VGT6 (LQFP100, Cortex-M7)
- 2x DJI GM6020 on FDCAN1: yaw1 (ID 1) and pitch (ID 2)
- Damiao DM8006 for yaw2 on FDCAN2 (tx 8, rx 18)
- 2x DJI M3508 friction wheel motors on FDCAN3 (tx IDs 1 and 8)
- DJI M2006 feeder wheel motor on FDCAN1 (ID 3)
- External CAN IMU on FDCAN3 (IDs 0x30, 0x31, 0x33, 0x34), plus BMI088
- ET remote receiver on UART5
- Onboard computer for vision over USB CDC, and a separate chassis board on FDCAN2
- `arm-none-eabi-gcc` and `make`; FreeRTOS through CMSIS-RTOS

## Build and run

1. Install the Arm GNU toolchain and put `arm-none-eabi-gcc` on `PATH`.
2. Check `application/robot_def.h`: `GIMBAL_BOARD` must be the active board macro and `VISION_USE_VCP` selects USB vision. Set encoder offsets, pitch limits and feeder wheel values for your robot.
3. Match motor types, CAN buses and IDs in `application/gimbal/gimbal.c` and `application/shoot/shoot.c`.
4. Run `make` in the repository root. Output goes to `build/`. The default is a debug build (`DEBUG` = 1, `-Og`).
5. Flash and debug with your own probe setup. The tree includes `openocd.cfg`, `stm32h7x_openocd.cfg` and the Ozone project `h723ozone.jdebug`, but the README gives no exact flash command for this board.
6. Connect the chassis board on FDCAN2: this board sends commands on ID 0x06 and receives chassis data on ID 0x05.
7. On the ET remote, `switch_right_2 == 1` enables control; any other value turns off chassis, gimbal and shooter. `switch_left_3 == 1` selects the automatic sentry mode.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/QianmoNai/RM2026_sentinel_up_board_code/blob/test/README.md) | English description of this board, followed by the original Chinese framework README |
| `application/robot_def.h` | Board macro, vision link choice, robot dimensions, limits, modes and message structs |
| `application/robot_task.h` | Creates the five FreeRTOS tasks and sets their loop delays |
| [`application/`](https://github.com/QianmoNai/RM2026_sentinel_up_board_code/tree/test/application) | Command (robot_cmd.c), gimbal, shoot and chassis applications; robot_cmd.c is the place to look for remote mapping and SentinelSet() |
| `application/gimbal/gimbal.c` | Registration and control of yaw1, pitch and yaw2 |
| `application/shoot/shoot.c` | Friction wheels, feeder wheel modes and barrel heat check |
| `modules/master_machine/master_process.h` | Vision packet layouts, header 0xA5 |
| `modules/imu/xrobot_imu_driver.c` | CAN IMU driver that supplies gimbal angle and speed feedback |
| `modules/can_comm` | CAN link between the gimbal board and the chassis board |
| [`bsp/`](https://github.com/QianmoNai/RM2026_sentinel_up_board_code/tree/test/bsp) | Peripheral wrappers for CAN, USART, SPI, I2C, USB, PWM and others |
| [`Basic_Framework_MC02.ioc`](https://github.com/QianmoNai/RM2026_sentinel_up_board_code/blob/test/Basic_Framework_MC02.ioc) | STM32CubeMX project for the pin and peripheral setup |
| [`.Doc/`](https://github.com/QianmoNai/RM2026_sentinel_up_board_code/tree/test/.Doc) | Chinese guides from the original framework: tool setup, architecture, PID tuning, debugging |

## Good to know

- Automatic mode follows vision `aimYaw`/`aimPitch` while tracking is 1 and error is within 45 deg yaw, 20 deg pitch. After the tracking timer expires, and only while `game_process == 4`, it scans. `fire == 1` shoots only if friction is already on.
- Burst rate is `shoot_rate - rest_heat * 0.1`, floored at 0, with `shoot_rate` set to 30. The feeder wheel stops when `rest_heat` is above 220. Despite its name, `rest_heat` is commented as the current barrel heat, not the remaining heat.
- The muzzle speed `switch` has no lasting effect: both friction wheel references are overwritten with 35000 afterward. Retune this value for your shooter.
- Yaw1 and pitch take angle and speed feedback from the CAN IMU; yaw2 feedback comes from its Damiao motor. The INS task still initializes the BMI088, but yaw1 and pitch do not use it, so a robot without the CAN IMU needs a code change.
- Some settings in `robot_def.h` mislead: `ROBOT_HERO` is active and `ROBOT_SENTRY` is commented out, but no other source reads either. The yaw alignment value 5244 is commented as belonging to infantry no. 2.
- The referee UI call is commented out, as are the VOFA debug output and the DBUS remote. Match data such as heat and game progress arrives from the chassis board over CAN.
- The Chinese half of the README describes the original framework on an STM32F407 C-board infantry robot. Its hardware list and `app/` paths do not match this tree.
- The README gives no test results, wiring diagram or PID tuning notes for this robot, and does not link the matching chassis-board or vision code.
- MIT license, Copyright (c) 2024 LitzJ. Source headers also carry the Hunan University YueLu 2022 notice, so keep both when reusing files.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
