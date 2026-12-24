# Code tour: Proteus: shared STM32F407 Type C firmware for Artemis (University of Alberta) robots, 2026

<!-- source: https://github.com/uarm-artemis-official/Proteus -->
<!-- section: embedded/frameworks -->
<!-- about: Shared C++ FreeRTOS firmware for the Type C board that runs Artemis hero, infantry and sentry robots, with per-robot config headers and PC unit tests. -->

C++ FreeRTOS firmware for the RoboMaster Type C board (STM32F407). One code base builds the hero, omni wheel infantry, swerve sentry and an auto-aim test rig. Each robot uses one chassis board and one gimbal board. Communication between boards is mid-rewrite, and the chassis code shown never sets a power limit from the referee system.

[Repository](https://github.com/uarm-artemis-official/Proteus) · Artemis (University of Alberta) · 2024 · license: not stated · commit `e5cf287` of 2026-04-06

## How it runs

1. `base/Core/Src/main.c`: `main()` sets up clocks, CAN1/CAN2, USART1/3/6, SPI, I2C and timers, calls `main_cpp()`, then `MX_FREERTOS_Init()` and `osKernelStart()`.
2. `robots/main.cpp`: static objects are wired together by constructor. `main_cpp()` runs `firmware_and_system_init()`, then `init_robot_apps()` or `init_auto_aim_apps()` depending on `robot_config::config_type`.
3. `robots/main.cpp`: `debug.get_board_config()` picks the role. Both boards run `TimerTask`. The chassis board adds `ChassisTask`, `RCTask`, `RefTask`; the gimbal board adds `GimbalTask`, `ShootTask`, `IMUTask`, `PCUARTTask`.
4. `robots/Applications/apps_interfaces.hpp`: each app runs `init()`, an optional `calibrate()` loop, then `loop()` at a fixed period. Periods are in `apps_defines.hpp`: gimbal, chassis and shooter 5 ms, IMU and RC 2 ms, timer 1 ms, referee 10 ms.
5. `robots/main.cpp` and `lib/ISRs/can_isr.cpp`: the HAL CAN callback finds the bus, then `CAN_ISR` reads the frame and runs every registered routine. One routine calls `communication.can_isr_message_pending()`. UART callbacks go through `uart_isr`.
6. `RCApp` (declared in `apps_classes.hpp`, source not shown): receives remote data by UART interrupt, maps switches to modes, checks for a lost remote, and sends gimbal, chassis and shooter commands.
7. `robots/Applications/Chassis_App.cpp`: takes `ChassisCommand` and `GimbalRelativeAngles` from the message center, rotates the velocity into the chassis frame for the active mode, limits it, and calls `drive_train.drive(vx, vy, wz)`.
8. `robots/Applications/Gimbal_App.cpp`: reads `MotorRead` and IMU headings, updates yaw and pitch targets, runs `pid2_dual_loop_control` (angle, then speed) for each axis, publishes `MotorSet`, then calls `send_rel_angles()`.
9. `ShootApp` (declared in `apps_classes.hpp`, source not shown): reads motor feedback and commands, checks for a feeder wheel stall, and computes feeder wheel and friction wheel outputs.
10. `lib/Subsystems/motors.cpp`: `set_motor_voltage()` stores outputs by CAN ID and `send_motor_voltage()` packs them into DJI or LK motor frames. `TimerApp` holds the `Motors` object, but `Timer_App.cpp` was not shown.

## Read in this order

| File | What is there |
|---|---|
| docs/ONBOARDING.md, docs/SYSTEM_DESIGN.md | Team docs; start here, since the README describes the 2023-2024 version. Contents not shown for this tour. |
| [`robots/main.cpp`](https://github.com/uarm-artemis-official/Proteus/blob/e5cf28770ef1446cc594a93ebc9717657fe344d4/robots/main.cpp) | Object wiring, task creation, board role selection, HAL callbacks |
| [`robots/Configs/robot_config.hpp`](https://github.com/uarm-artemis-official/Proteus/blob/e5cf28770ef1446cc594a93ebc9717657fe344d4/robots/Configs/robot_config.hpp) | Build macros that select robot, chassis and gimbal type |
| [`robots/Configs/`](https://github.com/uarm-artemis-official/Proteus/tree/e5cf28770ef1446cc594a93ebc9717657fe344d4/robots/Configs) | One header per robot: encoder centers, pitch limits, PID gains, speeds. Common values are in `shared_config.hpp`. |
| [`robots/messages.hpp`](https://github.com/uarm-artemis-official/Proteus/blob/e5cf28770ef1446cc594a93ebc9717657fe344d4/robots/messages.hpp) | Message center topics such as `MotorSet`, `MotorRead`, `ChassisCommand` (not shown) |
| [`robots/Applications/apps_defines.hpp`](https://github.com/uarm-artemis-official/Proteus/blob/e5cf28770ef1446cc594a93ebc9717657fe344d4/robots/Applications/apps_defines.hpp) | Task periods, wheel radius, motor reduction ratio, joystick scaling |
| [`robots/Applications/apps_types.hpp`](https://github.com/uarm-artemis-official/Proteus/blob/e5cf28770ef1446cc594a93ebc9717657fe344d4/robots/Applications/apps_types.hpp) | Mode enums and the state structs of every app |
| [`robots/Applications/apps_classes.hpp`](https://github.com/uarm-artemis-official/Proteus/blob/e5cf28770ef1446cc594a93ebc9717657fe344d4/robots/Applications/apps_classes.hpp) | Class declarations of all apps plus `OmniDrive` and `SwerveDrive` |
| [`robots/Applications/`](https://github.com/uarm-artemis-official/Proteus/tree/e5cf28770ef1446cc594a93ebc9717657fe344d4/robots/Applications) | App source files: chassis, gimbal, shooter, RC, IMU, referee system, PC UART, timer |
| [`lib/Subsystems/`](https://github.com/uarm-artemis-official/Proteus/tree/e5cf28770ef1446cc594a93ebc9717657fe344d4/lib/Subsystems) | Motors, IMU, remote, PC link, referee UI and the `Communication` class |
| [`lib/Modules/`](https://github.com/uarm-artemis-official/Proteus/tree/e5cf28770ef1446cc594a93ebc9717657fe344d4/lib/Modules) | `message_center.hpp`, `simple_comm.hpp` board-to-board protocol, debug, buzzer, OLED |
| [`lib/ISRs/`](https://github.com/uarm-artemis-official/Proteus/tree/e5cf28770ef1446cc594a93ebc9717657fe344d4/lib/ISRs) | CAN and UART interrupt dispatchers with registered callbacks |
| [`lib/Algorithms/`](https://github.com/uarm-artemis-official/Proteus/tree/e5cf28770ef1446cc594a93ebc9717657fe344d4/lib/Algorithms) | PID, ramp, Madgwick filter, Kalman filter, CRC, FIFO |
| [`robots/Firmware/Device/`](https://github.com/uarm-artemis-official/Proteus/tree/e5cf28770ef1446cc594a93ebc9717657fe344d4/robots/Firmware/Device) | C drivers for BMI088, IST8310, DJI and LK motors, SSD1306 |
| [`tests/`](https://github.com/uarm-artemis-official/Proteus/tree/e5cf28770ef1446cc594a93ebc9717657fe344d4/tests) | Host unit tests with fakes, mocks and multi-board regression tests |
| [`base/`](https://github.com/uarm-artemis-official/Proteus/tree/e5cf28770ef1446cc594a93ebc9717657fe344d4/base) | CubeMX project `Basic_Frame_TypeC_2023.ioc`, HAL setup, linker script, toolchain files |

## To run it on your robot

- `robots/Configs/`: copy the nearest robot header and set `YAW_ECD_CENTER`, `PITCH_ECD_CENTER`, `PITCH_MIN_ANGLE`, `PITCH_MAX_ANGLE` (rad), `PITCH_ORIENTATION` and the `IMU_ORIENTATION` matrix.
- `robots/Configs/robot_config.hpp`: add a build macro that sets the three type constants and includes your header. Infantry needs both `INFANTRY` and `OMNI_INFANTRY`. The macros should come from the CMake files, which were not shown.
- `robots/main.cpp`: set `omni_chassis_width` (0.40 m, also used as length) or `swerve_chassis_width` (0.352728 m). The `OmniDrive` power limit argument is 80.
- `robots/Applications/apps_defines.hpp`: set `omni_wheel_radius` (0.076 m) and `wheel_motor_reduction_ratio`. The current `3591 / 187` is integer division and gives 19, not 19.2. The hero `LOADER_GEAR_RATIO` has the same fault.
- `lib/Subsystems/motors.cpp`: `Motors::init()` and `send_motor_voltage()` fix the motor list and frame slots. Yaw, pitch and feeder wheel share the GM6020 frame, friction wheels use the M3508 frame, swerve steering uses LK IDs 0x141 to 0x144.
- Robot config headers: retune gimbal, feeder wheel, friction wheel and drive wheel PID gains. Check `FLYWHEEL_ACTIVE_TARGET_RPM` (10000 hero, 7000 infantry and sentry) and `LOADER_ACTIVE_RPM` (33 hero, 75 others).
- Robot config headers: set `MAX_TRANSLATION` (8 m/s), `MAX_ROTATION` and `GYRO_SPEED` (both 5 rad/s). In `GIMBAL_CENTER` mode a separate `ChassisApp::MAX_ROTATION` (PI) in `apps_classes.hpp` caps the turn rate.
- Hardware: set the board role input that `get_board_config()` reads (README: PF1). README wiring: CAN1 for motors, CAN2 between boards, UART3 for the remote, UART1 for the referee system.

## Worth reusing

- `SimpleCommCodec` in `lib/Modules/simple_comm.hpp`: sends payloads up to 8 bytes over CAN (routing data in the 29-bit ID) or checksummed UART. Needs C++20. `from_uart_bytes()` never sets `message_type`; fix that.
- `ExtendedRTOSApp` and `RTOSApp` in `robots/Applications/apps_interfaces.hpp`: small fixed-period task base classes. Depend only on the `MW_RTOS::IRTOS` interface.
- `lib/ISRs/`: registers several handlers for one CAN or UART interrupt. Depends on the middleware interfaces and `std::function`.
- `lib/uarm_math.cpp`: angle wrapping, limits, low-pass and moving-average filters. Needs `arm_math.h` on the board or `fake_arm_math.h` on a PC.
- `tests/`: a layout for testing firmware on a PC, with a fake message center, fake UART and mocks. Relies on the `GTEST` macro switches in `lib/`.
- `KalmanFilter` in `lib/Algorithms/maths/kalman_filters.c`: simple scalar filter. The matrix version sizes its temporaries correctly only when state, input and measurement sizes match.

## Watch out

- Power limiting is incomplete: `ChassisApp::loop()` never calls `set_max_power()`, and the `OmniDrive` model constants `a`, `k1`, `k2` are 0. `Omni_Drive.cpp` was not shown. The README lists barrel heat control as not done.
- Gimbal start-up checks are disabled: `calibrate_start_precondition()` and `exit_calibrate_cond()` always return true. The gimbal starts in `PATROL_MODE` with targets at 0, so it can move before any operator command.
- `GIMBAL_FOLLOW` is accepted as a mode, but `calc_movement_vectors()` in `Chassis_App.cpp` has no case for it, so the chassis gets zero speed.
- `RefereeUI::set_ui_data()` handles only robot IDs 1, 3, 4, 101, 103 and 104. Any other robot ID gets no operator UI.
- `robots/main.cpp` picks the drive by the `SWERVE_CHASSIS` macro, not `chassis_type`. The hero is marked `Mecanum` but gets `OmniDrive` unless that macro is set.
- Communication is mid-rewrite: `CommTask` and the v3 `CommApp` are commented out and v4 is only a stub declaration. The `Communication` object now handles CAN frames.
- `Motors::set_motor_voltage()` ignores DJI outputs beyond +/-30000 instead of clamping them, so the previous value stays active.
- No license file is listed and team files say all rights reserved. `can_isr.hpp` includes `../Middleware/middleware_interfaces.hpp`, but the file list, which leaves out vendor code, does not show that folder.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
