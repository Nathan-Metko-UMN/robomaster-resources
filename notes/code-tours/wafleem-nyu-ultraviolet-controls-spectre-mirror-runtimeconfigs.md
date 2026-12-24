# Code tour: NYU Spectre: STM32H7 firmware that configures itself per robot (Ultraviolet, 2026)

<!-- source: https://github.com/Wafleem/nyu-ultraviolet-controls-spectre-mirror-runtimeconfigs -->
<!-- section: embedded/robot-code -->
<!-- about: FreeRTOS firmware for a custom STM32H743 board that loads hero or infantry motor, PID, shooter and power settings from the referee system's robot ID. -->

C firmware on FreeRTOS for a custom STM32H743 main controller. It reads the robot ID from the referee system and loads matching motors, PID gains, shooter and supercapacitor settings. Hero and infantry ("standard") have configs; sentry, engineer and drone IDs get an empty one. Anti-jam and SD card start-up are switched off.

[Repository](https://github.com/Wafleem/nyu-ultraviolet-controls-spectre-mirror-runtimeconfigs) · Ultraviolet (New York University) · 2026 · license: MIT · commit `7b11f15` of 2026-06-21

## How it runs

1. `Core/Src/main.c`: `main()` sets clocks and peripherals, waits 1000 ms for USB, then starts the logger, IMU, both CAN managers, FlySky receiver and referee parser. CAN starts with `RobotConfig_Get(0)`, the empty fallback, so no motors exist yet.
2. `modules/referee/referee.c`: UART DMA bytes go into a FIFO in `referee_IDLE_Handler()`. `referee_unpack_fifo_data()` rebuilds frames and checks CRC8 and CRC16. `ref_structs_solve()` in `ref_structs.c` publishes `TOPIC_ROBOT_STATUS` on command 0x0201.
3. `Core/Src/freertos.c` (not shown, per README): `on_robot_status()` sees a new robot ID and calls `configure_robot()`, which rebuilds motor registries, motor driver, chassis, gimbal, shooter, command and ToF setup, and sends the supercapacitor limit.
4. `modules/can/can_manager.c`: the receive interrupt finds the motor by CAN ID in the registry and publishes `TOPIC_MOTOR_FEEDBACK` or `TOPIC_GM6020_FEEDBACK`. It also decodes PDB power (0x404), supercapacitor data (0x405, 0x406) and chassis IMU data (0x434).
5. `Core/Src/freertos.c` (not shown, per README): `StartControlTask()` runs at 200 Hz in the order command, chassis, gimbal, shooter, CAN flush. Commands come from `application/cmd/` as `ChassisCmd`, `GimbalCmd` and `ShootCmd` messages.
6. `application/chassis/chassis_controller.c`: `ChassisApp_Tick()` mixes vx, vy and wz into four mecanum wheel speeds, one speed PID each. Above 90% of the referee power limit, all currents are scaled down, except while the supercapacitor discharges.
7. `application/gimbal/gimbal_controller.c`: `GimbalApp_Tick()` moves angle targets from stick, vision error or spin-hold. Yaw runs an angle loop on `ekf_yaw` (degrees) and a motor RPM loop. Pitch uses one encoder-angle PID plus cosine gravity compensation.
8. `application/shoot/shooter_controller.c`: `ShooterApp_Tick()` blocks feeding near the barrel heat limit, ramps friction wheel and feeder wheel speeds, and runs a timer-driven pusher sequence if the config has a pusher motor.
9. `modules/motor/motor_driver.c`: `MotorDriver_SendCurrent()` stores each current in a frame buffer. `MotorDriver_FlushAll()` sends the pending 0x200, 0x1FF and 0x2FF frames on both CAN buses.
10. `modules/referee/referee.c`: `referee_send_data()` draws the operator HUD one packet per call: delete, add, then repeated edits. `modules/vision_comm/` exchanges angles, enemy color and auto-aim data with the Jetson over UART (100 Hz send, per README).

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/Wafleem/nyu-ultraviolet-controls-spectre-mirror-runtimeconfigs/blob/7b11f1579ab022ca5b578e6f78912c33546a9ffc/README.md) | Reconfiguration flow, key files and build steps. Some values are out of date, so check them against the code. |
| [`config/config_types.h`](https://github.com/Wafleem/nyu-ultraviolet-controls-spectre-mirror-runtimeconfigs/blob/7b11f1579ab022ca5b578e6f78912c33546a9ffc/config/config_types.h) | `RobotConfig_t`, `MotorConfig_t`, `PIDParams_t` and the enums for motor type, role, CAN channel, yaw source and power source. |
| [`config/robot_config.c`](https://github.com/Wafleem/nyu-ultraviolet-controls-spectre-mirror-runtimeconfigs/blob/7b11f1579ab022ca5b578e6f78912c33546a9ffc/config/robot_config.c) | `RobotConfig_Get()`: the switch from robot ID to config. IDs 3 and 4 use the 2026 infantry, ID 5 the 2025 infantry (blue: 103 to 105). |
| [`config/hero.h`](https://github.com/Wafleem/nyu-ultraviolet-controls-spectre-mirror-runtimeconfigs/blob/7b11f1579ab022ca5b578e6f78912c33546a9ffc/config/hero.h) | Hero config: 10 motors with CAN IDs, directions, PID gains, pitch limits and pusher travel. |
| [`config/standard_2026.h`](https://github.com/Wafleem/nyu-ultraviolet-controls-spectre-mirror-runtimeconfigs/blob/7b11f1579ab022ca5b578e6f78912c33546a9ffc/config/standard_2026.h) | Infantry config for 2026. Per README: 9 motors, belt-driven M3508 yaw. File not shown here; `standard_2025.h` sits beside it. |
| [`Core/Src/main.c`](https://github.com/Wafleem/nyu-ultraviolet-controls-spectre-mirror-runtimeconfigs/blob/7b11f1579ab022ca5b578e6f78912c33546a9ffc/Core/Src/main.c) | Start-up order, clock tree, memory protection setup and the UART callbacks that route bytes to remote, referee and vision. |
| [`Core/Src/freertos.c`](https://github.com/Wafleem/nyu-ultraviolet-controls-spectre-mirror-runtimeconfigs/blob/7b11f1579ab022ca5b578e6f78912c33546a9ffc/Core/Src/freertos.c) | Tasks, `configure_robot()` and the 200 Hz control loop. Read this early; it was not in the shown source. |
| [`modules/message_center/`](https://github.com/Wafleem/nyu-ultraviolet-controls-spectre-mirror-runtimeconfigs/tree/7b11f1579ab022ca5b578e6f78912c33546a9ffc/modules/message_center) | Publish and subscribe layer (`MsgCenter_Publish`, `MsgCenter_Subscribe`) that links all modules. Not shown. |
| [`modules/can/`](https://github.com/Wafleem/nyu-ultraviolet-controls-spectre-mirror-runtimeconfigs/tree/7b11f1579ab022ca5b578e6f78912c33546a9ffc/modules/can) | `can_manager.c` (receive, frame packing, supercapacitor commands), `motor_registry.c` (lookup by CAN ID), `can_comm.h` (message structs). |
| [`modules/motor/`](https://github.com/Wafleem/nyu-ultraviolet-controls-spectre-mirror-runtimeconfigs/tree/7b11f1579ab022ca5b578e6f78912c33546a9ffc/modules/motor) | `motor_driver.c`: one `MotorContext_t` per motor, `MotorDriver_FindByRole()`, current sending and flushing. |
| [`application/cmd/`](https://github.com/Wafleem/nyu-ultraviolet-controls-spectre-mirror-runtimeconfigs/tree/7b11f1579ab022ca5b578e6f78912c33546a9ffc/application/cmd) | Turns remote input into chassis, gimbal and shooter commands. Not shown. |
| [`application/chassis/`](https://github.com/Wafleem/nyu-ultraviolet-controls-spectre-mirror-runtimeconfigs/tree/7b11f1579ab022ca5b578e6f78912c33546a9ffc/application/chassis) | Mecanum wheel mixing, wheel speed PIDs, power limit and supercapacitor speed boost. |
| [`application/gimbal/`](https://github.com/Wafleem/nyu-ultraviolet-controls-spectre-mirror-runtimeconfigs/tree/7b11f1579ab022ca5b578e6f78912c33546a9ffc/application/gimbal) | Yaw and pitch control, vision tracking, spin-hold and start-up alignment using the ToF sensor. |
| [`application/shoot/`](https://github.com/Wafleem/nyu-ultraviolet-controls-spectre-mirror-runtimeconfigs/tree/7b11f1579ab022ca5b578e6f78912c33546a9ffc/application/shoot) | Friction wheels, feeder wheel, hero pusher sequence and barrel heat check. |
| [`modules/referee/`](https://github.com/Wafleem/nyu-ultraviolet-controls-spectre-mirror-runtimeconfigs/tree/7b11f1579ab022ca5b578e6f78912c33546a9ffc/modules/referee) | Referee frame parser, 2026 data structs, CRC code and HUD drawing. |
| [`modules/algorithm/`](https://github.com/Wafleem/nyu-ultraviolet-controls-spectre-mirror-runtimeconfigs/tree/7b11f1579ab022ca5b578e6f78912c33546a9ffc/modules/algorithm) | `QuaternionEKF.c` attitude filter and the general `kalman_filter.c` under it. Comments are partly in Chinese. |

## To run it on your robot

- New robot: add a config header in `config/` modeled on `hero.h`, then map its robot ID in `config/robot_config.c`. Sentry, engineer and drone IDs currently fall to `g_robot_config_unknown`, which the README says has 0 motors.
- Motor wiring: set `can_channel`, `can_rx_id`, `can_tx_id` and `direction` per motor. Per `config_types.h`, chassis, gimbal and shooter need separate CAN frames. Trust values over comments: hero pitch is on CAN2, but its comment says CAN1.
- Pitch: re-measure `angle_min` (4200), `angle_max` (5300), `initial_angle` (4700) and `gravity_compensation` (8000) in `config/hero.h`. Angles are encoder units, 8192 per turn. Vision pitch error is scaled by `angle_max`, so it also affects auto-aim.
- Yaw alignment: set `chassis_yaw_source` and `aligned_yaw` (55.0 on the hero) in the config header. The value's meaning depends on whether yaw comes from the Dev C IMU or the GM6020 encoder.
- Shooter: set `feeder_speed` (4000 on hero), `friction_wheel_speed` (10000) and pusher travel (-10 motor turns, as encoder units) in the config header. Pusher step times of 1000 and 1500 ms are in `shooter_controller.c`.
- Chassis: `ChassisController_Update()` only does four mecanum wheels. Swerve fields exist in `chassis_controller.h`, but `chassis_controller.c` never uses them. Speed limits are the `CHASSIS_SPEED_*` defines, not per-robot config.
- Power: choose `power_limit_source` and `supercap_limit` in the config header. The CAN IDs and byte layouts for NYU's PDB (0x404) and Wraith supercapacitor board (0x405 to 0x408) are fixed in `modules/can/can_manager.c`.
- Other board: change the PLL dividers in `Core/Src/main.c`, pins in `Core/Inc/main.h` and CAN pins in `Core/Src/fdcan.c` (PD0/PD1 and PB5/PB6). The IMU start-up targets an HXY ICM-42688P clone plus an MLX90393.

## Worth reusing

- `config/` with `modules/can/motor_registry.c`: motor tables chosen at runtime and looked up by CAN ID. Needs only the config types, `robot_id_t` and `motor_feedback.h`.
- `modules/referee/ref_structs.h` and `ref_protocol.h`: English-named structs and command IDs for the referee system, with size checks on HUD packets. No hardware dependency.
- `modules/referee/referee.c`: frame parser and HUD sender that redraws after a robot ID change. Needs the other referee files, `fifo`, logger, message center, `can_comm.h`, `vision_comm.h` and STM32 HAL UART.
- `modules/can/can_manager.c`: FDCAN port of a bxCAN motor manager; its header comment lists the API changes. Needs STM32H7 HAL, `motor_registry.c`, the config types and the message center.
- `modules/algorithm/QuaternionEKF.c` and `kalman_filter.c`: attitude filter with gyro bias estimate and chi-square test. Needs CMSIS-DSP (`arm_math.h`) and heap memory.
- `modules/vision_comm/seasky_protocol.c`: small float-packet protocol for the onboard computer link. Needs only its `crc8` and `crc16` files.

## Watch out

- Nothing moves until a referee frame gives a known robot ID, because the fallback config has no motors. The shown files have no override for bench tests without a referee system; check `freertos.c` before adding one.
- README and code disagree. `CHASSIS_SPEED_NORMAL` is 8000 RPM in code, 6500 in the README. Hero `enable_startup_alignment` is 0, README says yes. `can_manager.h` gives 0x404 for supercapacitor discharge; the code sends 0x407.
- Barrel heat check can fail open: `shooter_controller.c` subtracts 100 or 50 from an unsigned heat limit. While that limit is 0, as after each re-init, it wraps to about 65,000 and feeding is not blocked.
- The hero pusher moves by itself after start-up: once its feedback arrives, it is driven at a fixed current command of 500 for 2 s to find its zero. The shown code does not check whether the operator enabled the shooter.
- Changing ID without a reboot looks risky. `ShooterController_Init()` never clears old motor IDs, so hero to infantry keeps the pusher logic. `s_yaw_target_seeded` is not reset either. `configure_robot()` was not shown.
- Uneven safety checks: chassis, friction and feeder motors get 0 current after 100 ms without feedback; gimbal and pusher have no such check. The chassis current code ignores `enabled` and relies on zero speed commands.
- Anti-jam is off (`ANTIJAM_ENABLED` 0) and would not work if enabled: `ToggleJamDetection()` returns when the timer exists, so the timer never starts.
- `custom_robot_data_t` and `robot_custom_data_1_t`/`_2_t` hold a pointer, but the parser copies raw frame bytes into it. Do not dereference it. `map_robot_data_t` has a TODO to update to the 2026 protocol.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
