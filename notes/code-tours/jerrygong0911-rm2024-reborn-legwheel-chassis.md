# Code tour: Reborn (USTB) RM2024 wheel-legged infantry: balancing chassis firmware and LQR model

<!-- source: https://github.com/JerryGong0911/RM2024_Reborn_LegWheel_Chassis -->
<!-- section: embedded/balance-control -->
<!-- about: STM32F446 firmware and MATLAB LQR model for Reborn's RM2024 wheel-legged infantry chassis, with balancing, yaw follow, speed fusion and jumping. -->

C++ FreeRTOS firmware that balances, drives and jumps a wheel-legged chassis on an STM32F446 (Damiao MC01), plus the MATLAB script for its LQR gains. It is a full chassis program, but needs a second board for commands and a live referee system.

[Repository](https://github.com/JerryGong0911/RM2024_Reborn_LegWheel_Chassis) · Reborn (University of Science and Technology Beijing) · 2024 · license: not stated · commit `77e8b66` of 2025-09-09 · [README notes](../repos/jerrygong0911-rm2024-reborn-legwheel-chassis.md)

## How it runs

1. `Core/Src/main.c` sets the clock to 180 MHz, starts the peripherals, calls `DWT_Init(180)`, retries `BMI088_init` until it succeeds, calls `ChassisMotorInit()`, then starts FreeRTOS.
2. `ChassisMotorInit()` in `user/application/src/infantry_chassis.cpp` sets up the remote, referee system, motors, board link, supercapacitor, PIDs and speed filter. `Core/Src/freertos.c` creates the tasks.
3. `insTask` calls `INS_Task()` in `user/application/src/ins.cpp` with a 1 ms delay: it reads the BMI088, remaps axes, runs the quaternion EKF and fills `INS` with angles, rates and motion acceleration.
4. `chassisTask` calls `Chassis::Controller()` in `user/application/src/chassis.cpp` with a 1 ms delay. `SetState()` first reads `board_comm` commands and sets leg length, yaw target and speed target.
5. `LegCalc()` in `chassis.cpp` feeds hip motor angles, speeds and torques to two `Vmc` objects. `SpeedCalc()` fuses wheel and leg speed with IMU acceleration in a two-state Kalman filter.
6. `LQRCalc()` in `chassis.cpp` runs one `Lqr` per leg. `user/algorithm/src/lqr.cpp` builds gains from leg length and outputs wheel and leg torque. Below 20 N ground force it keeps only the leg angle terms.
7. `SynthesizeMotion()` in `chassis.cpp` adds yaw torque to the wheels and a PID that keeps the legs together. `LegLenCalc()` or `Jump()` sets leg force, and `TorCalc()` turns it into hip torques.
8. `ChassisCalcTask()` in `infantry_chassis.cpp` applies torques only if the ready flag is 1, the referee system reports chassis power on, and about 3500 cycles have passed since power-on. Otherwise it calls `StopMotor()`.
9. `legMotorTask` and `wheelMotorTask` send commands through `infantry_chassis.cpp` with 1 ms delays. `UnitreeMotorTask()` sends both front hips, waits 0.3 ms, then sends both rear hips.
10. In `infantry_chassis.cpp`, `CtrlCommTask()` sends to the other board (5 ms delay), `CapTask()` passes the power limit to the supercapacitor (10 ms delay), and `UITask()` draws the operator display.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/JerryGong0911/RM2024_Reborn_LegWheel_Chassis/blob/77e8b66d3628571b45879f5c3c9e49f3f593096e/README.md) | Chinese overview: hardware list, toolchain, folder layout and papers used |
| [`Core/Src/freertos.c`](https://github.com/JerryGong0911/RM2024_Reborn_LegWheel_Chassis/blob/77e8b66d3628571b45879f5c3c9e49f3f593096e/Core/Src/freertos.c) | All eight tasks with priorities, stack sizes and delays |
| [`user/application/src/infantry_chassis.cpp`](https://github.com/JerryGong0911/RM2024_Reborn_LegWheel_Chassis/blob/77e8b66d3628571b45879f5c3c9e49f3f593096e/user/application/src/infantry_chassis.cpp) | Task bodies, device start-up, motor enable logic and operator display layout |
| [`user/application/inc/chassis.h`](https://github.com/JerryGong0911/RM2024_Reborn_LegWheel_Chassis/blob/77e8b66d3628571b45879f5c3c9e49f3f593096e/user/application/inc/chassis.h) | `Chassis` class, its motors and controllers, and speed filter noise values |
| [`user/application/src/chassis.cpp`](https://github.com/JerryGong0911/RM2024_Reborn_LegWheel_Chassis/blob/77e8b66d3628571b45879f5c3c9e49f3f593096e/user/application/src/chassis.cpp) | Main control code: constants, motor IDs, PID gains, leg length, yaw follow, jump and speed fusion |
| [`user/algorithm/src/lqr.cpp`](https://github.com/JerryGong0911/RM2024_Reborn_LegWheel_Chassis/blob/77e8b66d3628571b45879f5c3c9e49f3f593096e/user/algorithm/src/lqr.cpp) | Gain table `k[12][3]` and the LQR torque calculation |
| [`k_calc/chassis_calc_heu.m`](https://github.com/JerryGong0911/RM2024_Reborn_LegWheel_Chassis/blob/77e8b66d3628571b45879f5c3c9e49f3f593096e/k_calc/chassis_calc_heu.m) | MATLAB model: robot masses and sizes, LQR weights, and the fit that prints the 12 by 3 gain table |
| [`user/algorithm/src/vmc.cpp`](https://github.com/JerryGong0911/RM2024_Reborn_LegWheel_Chassis/blob/77e8b66d3628571b45879f5c3c9e49f3f593096e/user/algorithm/src/vmc.cpp) | `Vmc` class for leg geometry, Jacobian, leg force and hip torque (source not shown to this tour) |
| [`user/application/src/ins.cpp`](https://github.com/JerryGong0911/RM2024_Reborn_LegWheel_Chassis/blob/77e8b66d3628571b45879f5c3c9e49f3f593096e/user/application/src/ins.cpp) | IMU axis remap, attitude update, gravity removal and IMU heater control at 40 degrees C |
| [`user/algorithm/src/quaternion_ekf.cpp`](https://github.com/JerryGong0911/RM2024_Reborn_LegWheel_Chassis/blob/77e8b66d3628571b45879f5c3c9e49f3f593096e/user/algorithm/src/quaternion_ekf.cpp) | Quaternion EKF with gyro bias estimate and chi-square check, built on `kalman_filter.cpp` |
| [`user/algorithm/src/kalman_filter.cpp`](https://github.com/JerryGong0911/RM2024_Reborn_LegWheel_Chassis/blob/77e8b66d3628571b45879f5c3c9e49f3f593096e/user/algorithm/src/kalman_filter.cpp) | General Kalman filter on CMSIS-DSP matrices, with a usage example in its header comment |
| [`user/algorithm/src/pid.cpp`](https://github.com/JerryGong0911/RM2024_Reborn_LegWheel_Chassis/blob/77e8b66d3628571b45879f5c3c9e49f3f593096e/user/algorithm/src/pid.cpp) | `Pid` class with optional integral, derivative and output filtering features |
| [`user/modules/src/`](https://github.com/JerryGong0911/RM2024_Reborn_LegWheel_Chassis/tree/77e8b66d3628571b45879f5c3c9e49f3f593096e/user/modules/src) | Drivers: `unitree.cpp`, `mf9025.cpp`, `dji_motor.cpp`, `bmi088_driver.cpp`, `board_comm.cpp`, `cap.cpp`, `referee.cpp`, `client_ui.cpp`, `remote.cpp` |
| [`user/bsp/src/`](https://github.com/JerryGong0911/RM2024_Reborn_LegWheel_Chassis/tree/77e8b66d3628571b45879f5c3c9e49f3f593096e/user/bsp/src) | Wrappers for CAN, UART with DMA, and the DWT cycle counter used for timing |
| [`EC_DM_Board.ioc`](https://github.com/JerryGong0911/RM2024_Reborn_LegWheel_Chassis/blob/77e8b66d3628571b45879f5c3c9e49f3f593096e/EC_DM_Board.ioc) | CubeMX project for pins, clocks and peripherals |

## To run it on your robot

- Motor IDs and buses, `Chassis::MotorInit()` in `chassis.cpp`: left hips on `huart2`, right hips on `huart1` (front ID 1, rear ID 0), wheels `0x141` and `0x142` on CAN2, gimbal yaw motor `0x206` on CAN1.
- Joint zeros in `chassis.cpp`: `k_lf_joint_bias`, `k_lb_joint_bias`, `k_rf_joint_bias`, `k_rb_joint_bias`, `k_phi1_bias` and `k_phi4_bias`. Right-side signs are flipped in `LegCalc()` and `SetMotorTor()`.
- Size and weight in `chassis.cpp`: `k_wheel_radius` 0.076 m and `k_gravity_comp` 7.4 * 9.8 N per leg. Leg length targets in `SetLegLen()` are 0.08, 0.18 and 0.3 m.
- LQR gains: enter your masses, inertias, wheel radius and leg mass-centre fits in `k_calc/chassis_calc_heu.m`, run it, and copy the printed table into `k` in `lqr.cpp` by hand.
- Yaw follow in `chassis.cpp`: encoder zero 6812 in `MotorInit()`, and the four facing targets 6812, 2716, 668 and 4764 in `SetFollow()`. All depend on how the yaw motor is mounted.
- IMU: change the axis remap in both `InitQuaternion()` and `INS_Task()` in `ins.cpp` for your board mounting. Set gyro offsets and `gNORM` per robot in `bmi088_driver.h`, chosen by `INFANTRY_ID`.
- Other links in `ChassisMotorInit()`, `infantry_chassis.cpp`: remote on `huart3`, referee system on `huart5`, board link on CAN1 `0x101`, supercapacitor on CAN2 `0x600`. Your gimbal board must match `board_comm.cpp`.
- Retune in `chassis.cpp`: gains in `PidInit()`, `k_roll_extra_comp_p` 1000, speeds of 1.5 and 2.5 m/s in `SetSpd()`, and jump values of 220 N for 0.2 s, then -120 N for 0.1 s.

## Worth reusing

- `k_calc/chassis_calc_heu.m`: wheel-legged model and leg-length gain fit. Uses MATLAB symbolic math, `lqrd` and `fit`.
- `lqr.h` and `lqr.cpp`: small gain-scheduled LQR with off-ground handling. Needs only a new `k` table.
- `kalman_filter.cpp` and `quaternion_ekf.cpp`: attitude filter for a six-axis IMU. Depends on CMSIS-DSP `arm_math.h`.
- `pid.h` and `pid.cpp`: PID with switchable features. Depends on `bsp_dwt.c` for the time step.
- `client_ui.cpp` with `referee.h` and `crc_def.cpp`: draws operator display shapes and text. Sends on `huart5`, which is hard-coded.
- `bsp_dwt.c`: cycle-counter timing and blocking delay for Cortex-M4. Pass the CPU clock in MHz to `DWT_Init()`.

## Watch out

- No referee system means no torque: `ChassisCalcTask()` needs `power_management_chassis_output` to be 1. For bench tests you must change this check, which is also a main motor cut-off.
- No tilt cut-off is visible in `chassis.cpp`. At 8 degrees of pitch or more, `SetLegLen()` only shortens the legs; the motors stay on. `SetMotorTor()` has no torque limit, and the motor drivers were not shown.
- `CanSend()` in `bsp_can.c` enters an endless `while (1)` if a message cannot be queued after two tries. This also starves lower-priority tasks: if `wheelMotorTask` hangs, `chassisTask` stops while `legMotorTask` keeps sending, likely the last hip torque.
- `SpeedEstInit()` puts `ACC_MEASURE_NOISE` (0.01) in the process noise matrix. `ACC_PROCESS_NOISE` (2000) is defined but not used there, which looks like a mistake.
- `SpeedCalc()` uses `INS.MotionAccel_n[Y]`, an earth-frame value that includes yaw. It matches forward acceleration only near the start heading, so check this before trusting the speed estimate.
- The MATLAB fit covers leg lengths from 0.106 to 0.396 m, but the short setting is 0.08 m, so those gains are extrapolated. `SetNowDist()` also has no effect, because `Lqr::Calc()` never reads `target_dist_`.
- `referee.cpp` copies 16 bytes into the 12-byte `game_robot_pos_`, overwriting part of `buff_musk_`. Muzzle speed also loses its decimals before being sent to the other board.
- No license is stated and file headers say "All Rights Reserved", so ask the author before reuse. The README claims 1 kHz for the board link, but `ctrlcommTask` waits 5 ms per loop.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
