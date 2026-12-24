# Code tour: Infantry_RMUC_2026: two-board mecanum infantry firmware, RMUC 2026, team not known

<!-- source: https://github.com/LamdaDay/Infantry_RMUC_2026 -->
<!-- section: embedded/robot-code -->
<!-- about: STM32F407 FreeRTOS firmware for an RMUC 2026 mecanum infantry, split across chassis and gimbal boards, with LQR gimbal control, power limiting, shooter and operator UI. -->

C firmware for a mecanum infantry on STM32F407 boards with FreeRTOS. One code base builds for a chassis board or a gimbal board. It covers chassis, yaw, two-motor pitch, shooter, operator UI and IMU attitude. It looks like a working robot under active tuning, with many debugger variables left in.

[Repository](https://github.com/LamdaDay/Infantry_RMUC_2026) · 2026 · license: not stated · commit `f67ef28` of 2026-06-28

## How it runs

1. Build choice: `application/robot_board.h` selects `CHASSIS_BOARD` (the default) or `GIMBAL_BOARD`, and the remote `RC_VTM` (video link, default) or `RC_DR16`. Both boards must be built and flashed separately.
2. Start-up: `Core/Src/main.c` sets up peripherals, then calls `RobotInit()` in `application/robot.c`. Interrupts off, it runs `BSPInit`, `RobotCMDInit`, `YawJbc_LoadFromFlash`, `GimbalInit`, `ShootInit`, then `ChassisInit` and `UI_Init` on the chassis board.
3. Tasks: the scheduler starts after `RobotInit()`. `application/robot_task.h` holds the task bodies. INS, command, chassis, gimbal, shooter, motor, daemon and calibration loops use `osDelay(1)`, about 1 kHz. The UI loop uses `osDelay(10)`.
4. Attitude: `INS_EKF()` in `modules/imu/ins_task.c` reads the BMI088, applies the mounting matrix and offsets, estimates z gyro bias when still, runs `IMU_QuaternionEKF_Update` and publishes angles in `INS->output`.
5. Commands: `RobotCMDTask()` in `application/cmd/` is the central command task. Modules exchange structs through `modules/message_center/`, for example topics `ui_cmd` and `ui_feed`. The body of `robot_cmd.c` was not shown.
6. Chassis: `ChassisTask()` runs on the chassis board only. `application/chassis/omni_velocity_ctrl.h` defines a velocity controller with wheel force allocation, slip weighting, a disturbance observer and power limits. The `.c` files were not shown.
7. Gimbal: `_GimbalTask` runs `GimbalTask_YAW()` on the chassis board and `GimbalTask_PITCH()` on the gimbal board. Controller modules are `modules/lqr_eso/` and `modules/double_pitch_lqr/`; the gimbal source that would call them was not shown.
8. Shooter: `application/shoot/shoot.c` runs the friction wheels, feeder wheel, jam reversal and local barrel heat. On the gimbal board, TIM6 calls `ShootBulletCountProcess()` to count shots.
9. Motor output: `MotorControlTask()` in `modules/motor/motor_task.c` calls `DJIMotorControl()` and `DMMotorControl()`. Registered CAN devices send and receive through `bsp/can/bsp_can.c`.
10. Operator UI: on the chassis board, `UIDynamicRefresh()` in `application/UI/omni_UI.c` reads `ui_cmd` and draws status lights, supercapacitor and heat arcs, yaw deviation and projected track lines through the referee system.

## Read in this order

| File | What is there |
|---|---|
| [`application/robot_board.h`](https://github.com/LamdaDay/Infantry_RMUC_2026/blob/f67ef28a8a6aedb047f1e65837330034313e0be8/application/robot_board.h) | Board and remote selection; vision over USB virtual COM port on the gimbal board |
| [`application/robot_params.h`](https://github.com/LamdaDay/Infantry_RMUC_2026/blob/f67ef28a8a6aedb047f1e65837330034313e0be8/application/robot_params.h) | Robot constants: angle limits, encoder zeros, wheel sizes, feeder values, BMI088 offsets and mounting matrices |
| [`application/robot.c`](https://github.com/LamdaDay/Infantry_RMUC_2026/blob/f67ef28a8a6aedb047f1e65837330034313e0be8/application/robot.c) | `RobotInit()`, the single init entry called from `main()` |
| [`application/robot_task.h`](https://github.com/LamdaDay/Infantry_RMUC_2026/blob/f67ef28a8a6aedb047f1e65837330034313e0be8/application/robot_task.h) | All FreeRTOS task loops and their loop-time checks |
| [`application/cmd/`](https://github.com/LamdaDay/Infantry_RMUC_2026/tree/f67ef28a8a6aedb047f1e65837330034313e0be8/application/cmd) | `RobotCMDInit()` and `RobotCMDTask()`: central command logic (header shown only) |
| [`application/chassis/`](https://github.com/LamdaDay/Infantry_RMUC_2026/tree/f67ef28a8a6aedb047f1e65837330034313e0be8/application/chassis) | Chassis app. `omni_velocity_ctrl.h` documents the velocity, force, slip and power control interface |
| [`application/gimbal/`](https://github.com/LamdaDay/Infantry_RMUC_2026/tree/f67ef28a8a6aedb047f1e65837330034313e0be8/application/gimbal) | Yaw task for the chassis board and pitch task for the gimbal board (header shown only) |
| [`application/shoot/shoot.c`](https://github.com/LamdaDay/Infantry_RMUC_2026/blob/f67ef28a8a6aedb047f1e65837330034313e0be8/application/shoot/shoot.c) | Friction wheels, feeder wheel, jam handling, muzzle speed adjustment, laser and shot counting |
| [`application/UI/`](https://github.com/LamdaDay/Infantry_RMUC_2026/tree/f67ef28a8a6aedb047f1e65837330034313e0be8/application/UI) | `omni_UI.c` is the match UI; `UI_interface.c` is a general object layer for referee graphics |
| [`modules/imu/ins_task.c`](https://github.com/LamdaDay/Infantry_RMUC_2026/blob/f67ef28a8a6aedb047f1e65837330034313e0be8/modules/imu/ins_task.c) | BMI088 processing, still detection, z bias estimate and offset calibration recorder |
| [`modules/algorithm/`](https://github.com/LamdaDay/Infantry_RMUC_2026/tree/f67ef28a8a6aedb047f1e65837330034313e0be8/modules/algorithm) | `QuaternionEKF.c`, `kalman_filter.c`, `portable_power_controller.c` and other shared math |
| modules/lqr_eso/, modules/double_pitch_lqr/ | Torque controllers: yaw LQR with extended state observer, and coupled two-motor pitch LQR |
| [`modules/motor/`](https://github.com/LamdaDay/Infantry_RMUC_2026/tree/f67ef28a8a6aedb047f1e65837330034313e0be8/modules/motor) | Drivers for DJI, DM, HT, LK and other motors, plus `motor_task.c` |
| [`modules/can_comm/`](https://github.com/LamdaDay/Infantry_RMUC_2026/tree/f67ef28a8a6aedb047f1e65837330034313e0be8/modules/can_comm) | Board-to-board style CAN link that splits structs up to 60 bytes into 8-byte frames |
| [`bsp/`](https://github.com/LamdaDay/Infantry_RMUC_2026/tree/f67ef28a8a6aedb047f1e65837330034313e0be8/bsp) | Hardware wrappers for CAN, USART, SPI, USB, flash, PWM, DWT timing and logging |
| docs/, tools/ | Design plans and specs, and helper tools (contents not shown) |

## To run it on your robot

- `application/robot_board.h`: build once with `CHASSIS_BOARD` and once with `GIMBAL_BOARD`; exactly one may be defined. Set `RC_DR16` or `RC_VTM` to match your remote.
- `application/robot_params.h`, chassis: `WHEEL_BASE` 414.5 and `TRACK_WIDTH` 361.0 (mm), `RADIUS_WHEEL` 77.0, `REDUCTION_RATIO_WHEEL` 19.0. Check each wheel sign in `wheel_dir` of the `OmniVelocityCtrlConfig_s` config.
- `application/robot_params.h`, gimbal: re-measure `YAW_CHASSIS_ALIGN_ECD` (7238), `YAW_DM_Forward_ANGLE_POS` (2.63872719 rad), every `PITCH_*` limit and all `HOLE_*` posture angles before enabling torque.
- `application/robot_params.h`, IMU: replace the `BMI088_CHASSIS_PRE_CALI_*` and `BMI088_GIMBAL_PRE_CALI_*` offsets for your own boards and set `BMI088_BOARD_INSTALL_SPIN_MATRIX` to your mounting direction.
- `application/shoot/shoot.c`: friction wheels are M3508 on `hcan1` with IDs 1 and 2. Set `shoot_speed_target` (37000 deg/s), `LOADER_MD_GEAR_RATIO` (36) and `LOADER_MD_RPM_PER_HZ` (270) for your shooter.
- `modules/double_pitch_lqr/double_pitch_lqr.c`: identify your own `DOUBLE_PITCH_MODEL_*` inertia and gravity values, then recompute `g_double_pitch_k_live`. Friction terms are flagged unused (`f_used` = 0). Torque is capped at 7 N*m per motor.
- `modules/algorithm/portable_power_controller.c`: refit `mech_k`, `k1`, `k2` and `k3` for your motors. `PPC_RLS_Update` can fit the loss terms if you have measured power.
- `Core/Src/can.c`: CAN1 uses PD0/PD1 and CAN2 uses PB5/PB6, both at 1 Mbit/s with the 168 MHz clock in `main.c`. Change pins and timing for another board.

## Worth reusing

- `portable_power_controller.c/.h`: power estimate, current limiting for up to 6 motors, and online fitting of losses. Needs only the C standard library.
- `QuaternionEKF.c` with `kalman_filter.c`: 6-state attitude filter with x/y gyro bias and chi-square rejection. Needs CMSIS-DSP and `malloc`; pass gyro in rad/s.
- `can_comm.c/.h`: sends packed structs over CAN with header, length, CRC8 and tail. Needs `bsp_can`, `bsp_log`, `daemon` and `crc8`; remove the `nuc_rx` copy and `robot_types.h` include.
- `UI_interface.c/.h`: referee UI objects with priorities that send only on change. Needs `referee_UI`, `referee_protocol` and `referee_data_for_ui`.
- `double_pitch_lqr.c/.h`: controller for two pitch motors in series with gravity compensation, torque limits and slew limits. Needs CMSIS-DSP and your own model values.
- `seasky_protocol.c/.h`: serial frame with 0xA5 header, 16-bit flags, float payload, CRC8 and CRC16. Needs only the CRC modules.

## Watch out

- No license is stated and the README text supplied is empty. File headers credit several sources: Alliance-EC, HNUYueLu EC, Wang Hongxi, and an NJUST author in `lqr_eso.h`. Ask before reusing code.
- `CANRegister()` loops forever with no message if a receive ID repeats on one bus or more than 16 devices register. Init runs with interrupts off and after `MX_IWDG_Init()`, so expect a silent hang or repeated resets.
- `RTOSTaskCheckLog()` does nothing because its logging is commented out, so late tasks are never reported. The UI debug circle (`g_ui_debug_circle.enable` = 1) is drawn on the operator screen by default.
- Feeder constants disagree: `REDUCTION_RATIO_LOADER` is 19, but `shoot.c` uses `LOADER_MD_GEAR_RATIO` 36. `LOADER_MD_RPM_PER_HZ` 270 implies 8 projectiles per turn, but `NUM_PER_CIRCLE` is 6. A comment says 20 Hz; the burst constant is 16.
- `ShootUpdateSpeedTargetByInitialSpeed()` moves the global `shoot_speed_target` by 10 deg/s for each new muzzle speed reading outside 22 to 24 m/s. The function sets no upper or lower bound on the target.
- `Laser_Init()` in `shoot.c` uses `GPIOC->ODR &= (0x1 << 8)`. That clears every other GPIOC output and does not set PC8 high, although the comment says it does.
- `MotorControlTask()` runs only DJI and DM motors. HT, LK, step and servo drivers are in the tree but are not called there, so adding such a motor needs a new call.
- Friction wheel disturbance compensation is observe-only (`comp_enable` = 0) and the feeder's is off. Tune `friction_l_speed_ki` and `friction_r_speed_ki` (both 0), not `speed_PID.Ki`, which a code comment says is overwritten every tick.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
