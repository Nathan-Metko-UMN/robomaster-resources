# Code tour: RM2025 hero robot firmware: STM32 gimbal board and HPM6750 swerve chassis board (2025)

<!-- source: https://github.com/starliliko/RM2025-Hero-Robot -->
<!-- section: embedded/robot-code -->
<!-- about: RM2025 hero firmware: an STM32F407 C board runs operator input, gimbal and shooter, and an HPM6750 runs an 8-motor swerve chassis with power limiting and a supercapacitor link. -->

Two-board firmware for a 2025 hero robot. An STM32F407 C board handles operator input, gimbal, shooter and vision USB. An HPM6750 drives a swerve chassis with 8 M3508 motors, power limiting and a supercapacitor link. It is a full post-season snapshot; shared library headers credit CNU W.PIE.

[Repository](https://github.com/starliliko/RM2025-Hero-Robot) · 2025 · license: not stated · commit `b022c20` of 2026-07-26 · [README notes](../repos/starliliko-rm2025-hero-robot.md)

## How it runs

1. `rm2025_c_board/Src/main.c` sets up CAN1, CAN2, USART, SPI and I2C, calls `rflCanInit()`, `rc_bsp_init()` and the referee parser init, then starts FreeRTOS through `MX_FREERTOS_Init()`. The task creation code was not shown.
2. `rm2025_c_board/application/behavior_task.c`: `BehaviorTask` runs with a 10 ms delay. It reads DT7 switches and keys and sets gimbal, chassis and shooter modes. Right switch down disables, middle is follow, up is spinning.
3. `gimbal_task.c` and `fire_control_task.c` in `rm2025_c_board/application/` run the yaw/pitch loops, friction wheels and feeder wheel, according to the README. Their source was not shown for this tour.
4. `rm2025_c_board/application/chassis_task.c` turns sticks or keys into vx and vy (3 m/s max) and a fixed wz of 10 rad/s. It sends them with relative yaw, mode and flags on CAN2 as 0x311 and 0x312, with a 5 ms delay.
5. `rm2025_hpm/app/core0/main.c` creates `Detect_task`, `Referee_task`, `Chassis_task`, `Print_task`, `test_task` and `Communication_task` on core 0. The core 1 start, `Dualcore_task` and `INS_task` are commented out.
6. `rm2025_hpm/task/core0/communication_task.c` receives 0x311 and 0x312 on CAN2, returns barrel heat, heat limit, muzzle speed and robot HP as 0x400, and exchanges power limit and stored energy with the supercapacitor on CAN1.
7. `rm2025_hpm/task/core0/chassis_task.c`: `Chassis_task` sets up 8 motors and 4 MA600 encoders, then waits for all motors, both gimbal flags and a nonzero robot HP from the referee system before it enters its loop.
8. The same file loops with a 2 ms delay: `ChassisUpdate`, `chassis_set_mode`, `chassis_speed_vector_set`, `chassis_motor_control`, `chassis_power_control`, `Chassis_output`. Most of these bodies were cut from the source shown.
9. `rm2025_hpm/task/core0/referee_task.c` reads the power management module UART by DMA, fills `refree_data`, and sends the operator UI: friction wheel, spinning, supercapacitor and buffer energy indicators.
10. `rm2025_hpm/task/detect_task.c` flags devices whose heartbeat is too old. `rm2025_hpm/task/print_task.c` streams power limit, buffer energy, real power and supercapacitor energy as text on `BOARD_UART6` for tuning.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/starliliko/RM2025-Hero-Robot/blob/b022c20b7f9432658eb5416ea2d9462246e70959/README.md) | Chinese overview: board split, key files, build steps, and which folders are team or vendor code |
| [`rm2025_c_board/application/behavior_task.c`](https://github.com/starliliko/RM2025-Hero-Robot/blob/b022c20b7f9432658eb5416ea2d9462246e70959/rm2025_c_board/application/behavior_task.c) | Operator controls and mode switching for the whole robot; start here |
| [`rm2025_c_board/config/can_config.h`](https://github.com/starliliko/RM2025-Hero-Robot/blob/b022c20b7f9432658eb5416ea2d9462246e70959/rm2025_c_board/config/can_config.h) | CAN IDs for friction wheels, feeder wheel, yaw, pitch and the link between boards |
| [`rm2025_c_board/application/chassis_task.c`](https://github.com/starliliko/RM2025-Hero-Robot/blob/b022c20b7f9432658eb5416ea2d9462246e70959/rm2025_c_board/application/chassis_task.c) | Stick and key input to chassis speeds; packs 0x311 and 0x312; receives 0x400 |
| [`rm2025_c_board/application/gimbal_task.c`](https://github.com/starliliko/RM2025-Hero-Robot/blob/b022c20b7f9432658eb5416ea2d9462246e70959/rm2025_c_board/application/gimbal_task.c) | Yaw and pitch closed-loop control, per the README (source not shown) |
| [`rm2025_c_board/application/fire_control_task.c`](https://github.com/starliliko/RM2025-Hero-Robot/blob/b022c20b7f9432658eb5416ea2d9462246e70959/rm2025_c_board/application/fire_control_task.c) | Friction wheel and feeder wheel control, per the README (source not shown) |
| [`rm2025_hpm/app/core0/main.c`](https://github.com/starliliko/RM2025-Hero-Robot/blob/b022c20b7f9432658eb5416ea2d9462246e70959/rm2025_hpm/app/core0/main.c) | Chassis board start-up, task list and priorities |
| [`rm2025_hpm/task/core0/chassis_task.h`](https://github.com/starliliko/RM2025-Hero-Robot/blob/b022c20b7f9432658eb5416ea2d9462246e70959/rm2025_hpm/task/core0/chassis_task.h) | Chassis geometry, gear ratios, PID gains, steering zero angles, power constants, motor CAN IDs |
| [`rm2025_hpm/task/core0/chassis_task.c`](https://github.com/starliliko/RM2025-Hero-Robot/blob/b022c20b7f9432658eb5416ea2d9462246e70959/rm2025_hpm/task/core0/chassis_task.c) | Swerve control, power limiting, steering calibration, start-up waits, alive check |
| [`rm2025_hpm/task/core0/communication_task.c`](https://github.com/starliliko/RM2025-Hero-Robot/blob/b022c20b7f9432658eb5416ea2d9462246e70959/rm2025_hpm/task/core0/communication_task.c) | CAN link to the C board and to the supercapacitor; frame layout in the top comment |
| [`rm2025_hpm/task/core0/referee_task.c`](https://github.com/starliliko/RM2025-Hero-Robot/blob/b022c20b7f9432658eb5416ea2d9462246e70959/rm2025_hpm/task/core0/referee_task.c) | Referee system UART, the data copied for other tasks, and the operator UI list |
| [`rm2025_hpm/task/detect_task.c`](https://github.com/starliliko/RM2025-Hero-Robot/blob/b022c20b7f9432658eb5416ea2d9462246e70959/rm2025_hpm/task/detect_task.c) | Heartbeat timeouts per device; the C board has its own copy in `application/` |
| [`rm2025_hpm/module/client_ui/`](https://github.com/starliliko/RM2025-Hero-Robot/tree/b022c20b7f9432658eb5416ea2d9462246e70959/rm2025_hpm/module/client_ui) | Operator UI drawing functions; several are not used by `Referee_task` |
| robofusionlib/device/motor/ and robofusionlib/bsp/ | Common motor layer with default PID gains, and drivers for RoboMaster, Damiao and Unitree motors, MA600 and BMI088 |
| [`robofusionlib/algorithm/`](https://github.com/starliliko/RM2025-Hero-Robot/tree/b022c20b7f9432658eb5416ea2d9462246e70959/robofusionlib/algorithm) | Quaternion EKF, Kalman filter, PID, CRC and filters |
| rm_referee_system/ and rm_remote_control_system/ | Team modules for the referee protocol and UI, and for remote, video link and custom controller input |

## To run it on your robot

- C board CAN IDs, `rm2025_c_board/config/can_config.h`: friction wheels 0x201 and 0x202 on CAN1; feeder wheel M3508 0x203, yaw GM6020 0x205 and pitch GM6020 0x206 on CAN2, which also carries the link between boards.
- Chassis CAN IDs, `rm2025_hpm/task/core0/chassis_task.h`: CAN4 has drive 1, steer 1, drive 2, steer 2 at 0x201 to 0x204; CAN3 has drive 3, steer 3, drive 4, steer 4 at the same IDs.
- Geometry in the same header: `LENGTH` 0.244 m (center to wheel), `WHELL_WIDTH` 0.0575 m (used as wheel radius), `ANGLE` 45 deg, `CHASSIS_DRIVE_REDUCTION_RATIO` 19.2032, `CHASSIS_STEER_REDUCTION_RATIO` 8.0.
- Steering zeros: measure your own `STEER_CALIBRATE_MID_ANGLE_0` to `_3` (now 1.800, -0.420, -0.420, -1.722 rad). `RFL_DEV_ENCODER_MA600_USED_NUM` is 4 in `rm2025_hpm/config/rfl_config.h`.
- Steer ratio: `rm_motor_update_status()` in `robofusionlib/bsp/rm_motor/bsp_rm_motor.c` wraps absolute angles with the ratio cut to an integer and halved. Ratio 8 works; check this code for odd or fractional ratios.
- Power model in `chassis_task.h`: `effort_coeff_` 10.0, `velocity_coeff_` 0.009, `power_offset_` -4.5. Refit for your motors. Boost sets the limit to 200 W while supercapacitor energy is above `saved_power_to_chassis` (40).
- Supercapacitor protocol, `communication_task.c` and `.h`: sends 0x1FF with the power limit in bytes 4-5, receives 0x3FF with energy in bytes 0-1 and power x100 in bytes 2-3, high byte first. Match it to your board.
- Speed limits, `rm2025_c_board/application/chassis_task.h`: `CHASSIS_VX_MAX` and `CHASSIS_VY_MAX` 3.0 m/s, `CHASSIS_WZ_MAX` 10 rad/s. The ramp uses `CHASSIS_CONTROL_TIME` 0.002 s but the task delay is 5 ms, so correct one.

## Worth reusing

- Link between boards: the 0x311, 0x312 and 0x400 frames in C board `chassis_task.c` and HPM `communication_task.c`. Low byte first; speeds, yaw and muzzle speed are scaled by 1000. Needs only a CAN driver.
- Heartbeat monitor `detect_task.c/.h`: per-device timeout, priority, frequency and optional callbacks. Needs only FreeRTOS ticks.
- Drive power limiter: the quadratic current scaling in `chassis_power_control()`. Needs drive currents, wheel speeds and the referee power limit. Fix the no-root case listed under warnings first.
- Quaternion EKF `algo_ahrs_quaternionekf.c`: gyro and accelerometer to yaw, pitch, roll, with a chi-square test. Needs `algo_kalman_filter.c`, `algo_matrix` and `malloc`.
- RoboMaster motor driver `bsp_rm_motor.c`: multi-turn angle, output speed, torque and angle reset for M2006, M3508 and GM6020. Needs `drv_can` and `drv_delay`.
- Damiao and Unitree GO-M8010-6 drivers in `robofusionlib/bsp/`, off by default in `rfl_config.h`. The Unitree one is tied to USART1 and STM32 HAL; the Damiao one only has a position-speed command.

## Watch out

- License: the README grants no reuse permission beyond what individual files or upstream parts state. Ask the author before copying code.
- Steering gain bug: `chassis_motor_init()` sets `speed_pid_kd` twice and never `speed_pid_kp`. The intended steer Kp of 3000 is not applied there; the library default for M3508 is 1200.
- Timeout table bug: `rm2025_hpm/task/detect_task.c` has 17 rows for 18 devices because `My_super_capacitor` has no row. Later entries shift by one, and `My_steer_motor_4` gets a 0 ms timeout.
- Power limit gap: `chassis_power_control()` scales currents only when `zoom_coeff` is between 0 and 1. With no positive root, as at high wheel speed, it sends the currents unscaled. The visible part counts only the 4 drive motors.
- No bench motion without referee data: `Chassis_task` waits forever for nonzero robot HP, all 8 motors and both gimbal flags. For bench tests you must bypass the waits in `chassis_task.c`.
- Check the README safety claims. `behavior_task.c` has no remote-loss check (`DT7_DR16_DH`). The visible chassis code calls `chassis_dealwith_can_busoff()` once, before the loop, not during driving.
- Key handling: `reboot_key_timer` is never cleared, so B presses (UI reset) add up and reboot the robot after about 0.5 s total. C resets the chassis on any press, not a long one. `enable_auto_aim` is set only on the trigger edge, not while held.
- The README describes dual-core operation, but only core 0 runs. HPM Python and OpenOCD tools were removed, so install a matching HPMicro SDK. Some includes, such as `Detect_task.h`, have the wrong case for Linux.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
