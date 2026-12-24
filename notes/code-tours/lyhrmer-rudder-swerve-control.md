# Code tour: Rudder-Swerve-Control: STM32F407 swerve chassis control layer, Qiqi (SDUT), season 2026

<!-- source: https://github.com/LYHrmer/Rudder-Swerve-Control -->
<!-- section: embedded/chassis-control -->
<!-- about: Swerve chassis control layer in C for STM32F407 with steering, drive, power and CAN code; needs a host project, compile fixes, and CAN output for two of the four modules. -->

C control layer for a RoboMaster swerve chassis with M3508 drive and GM6020 steering motors, written for STM32F407 with FreeRTOS and HAL. It is extracted from a full robot project and does not build as published. The CAN send code drives only the front-right and back-left modules.

[Repository](https://github.com/LYHrmer/Rudder-Swerve-Control) · qiqi (Shandong University of Technology) · 2026 · license: MIT · commit `5b7095e` of 2026-08-24 · [README notes](../repos/lyhrmer-rudder-swerve-control.md)

## How it runs

1. Start-up: `chassis_task` in `chassis_task.c` calls `chassis_init` (motor pointers, PIDs, steering zeros, slopes), then `RefereeInit` on `huart6`. It then loops with `vTaskDelay(CHASSIS_CONTROL_TIME_MS)`, 2 ms.
2. Input: `HAL_CAN_RxFifo0MsgPendingCallback` in `CAN_receive.c` reads hcan1 (yaw motor 0x206, gimbal board frame 0x115 into `rece_`) and hcan2 (drive 0x201 to 0x204, steering 0x205 to 0x208, supercapacitor 0x111).
3. Mode: `chassis_behaviour_mode_set` in `chassis_behaviour.c` maps the received mode byte (`FOLLOW_GIMBAL_YAW` 0x0B, `RUDDER_FOLLOW_GIMBAL_YAW` 0x09, `SPIN` 0x05, `NO_MOVE` 0x0A) to a `chassis_mode_e` value.
4. Mode change: `chassis_mode_change_control_transit` in `chassis_task.c` resets the angle target. On entry to chassis-follows-gimbal mode it also reloads the steering zeros and sets the wheel direction signs to 1.
5. Feedback: `chassis_feedback_update` in `chassis_task.c` converts drive rpm to speed and steering rpm to rad/s, wraps the yaw encoder into a gimbal angle in radians, then calls `chassis_Self_Resolution` (forward kinematics).
6. Targets: `chassis_set_contorl` in `chassis_task.c` sets the motion targets. `chassis_behaviour_control_set` in `chassis_behaviour.c` supplies vx and vy, or zeros in the zero-force mode. The body of `chassis_set_contorl` was not in the text read.
7. Steering: `rudder_control_loop` runs in `chassis_task.c`. Per the README, `Rudder_motor_relative_angle_control` takes the shortest path, flips the wheel if the error is over 90 degrees (2048 counts), and scales wheel speed by cos^3 of the error.
8. Limits and drive: `RUDDER_POWER_CONTROL` runs next, then `CHASSIC_MOTOR_PID_CONTROL` computes drive currents, both in `chassis_task.c`. The power model `power_forecast` is in `power_control.c`.
9. Output: `CAN_cmd_rudder` (0x1FE), `CAN_cmd_chassis` (0x200) and `CAN_CMD_cap` (0x112) in `CAN_receive.c` send on hcan2. In `GIMBAL_DISCONNECT` or `NO_MOVE`, motor commands are 0 and the supercapacitor is switched off.
10. Return data: `CAN_board_send` in `CAN_receive.c` sends 0x114 on hcan1 each loop with barrel heat, heat limit, cooling, yaw rate, robot ID and online flags. If `rece_.reset_flag` is set, `chassis_task` resets the MCU.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/LYHrmer/Rudder-Swerve-Control/blob/5b7095ef93a4259990bdfbef06aa55005a19933e/README.md) | Scope, control chain, steering optimization, porting steps, and video links (Chinese). |
| [`firmware/User/Application/inc/chassis_task.h`](https://github.com/LYHrmer/Rudder-Swerve-Control/blob/5b7095ef93a4259990bdfbef06aa55005a19933e/firmware/User/Application/inc/chassis_task.h) | Start here: steering zeros, PID gains, power constants, scale factors, mode enum, and the main `chassis_move_t` struct. |
| [`firmware/User/Application/src/chassis_task.c`](https://github.com/LYHrmer/Rudder-Swerve-Control/blob/5b7095ef93a4259990bdfbef06aa55005a19933e/firmware/User/Application/src/chassis_task.c) | Main 2 ms loop, wheel geometry, init, feedback, kinematics, steering and drive control, power control, plus an operator UI drawing loop at the end. |
| [`firmware/User/Application/inc/chassis_behaviour.h`](https://github.com/LYHrmer/Rudder-Swerve-Control/blob/5b7095ef93a4259990bdfbef06aa55005a19933e/firmware/User/Application/inc/chassis_behaviour.h) | Mode byte values sent by the gimbal board, and the behavior enum. |
| [`firmware/User/Application/src/chassis_behaviour.c`](https://github.com/LYHrmer/Rudder-Swerve-Control/blob/5b7095ef93a4259990bdfbef06aa55005a19933e/firmware/User/Application/src/chassis_behaviour.c) | Behavior state machine: picks the chassis mode and the source of vx and vy. |
| [`firmware/User/Application/inc/CAN_receive.h`](https://github.com/LYHrmer/Rudder-Swerve-Control/blob/5b7095ef93a4259990bdfbef06aa55005a19933e/firmware/User/Application/inc/CAN_receive.h) | CAN bus assignment, all message IDs, and the packed 8-byte board frames `send_pack` and `rece_pack`. |
| [`firmware/User/Application/src/CAN_receive.c`](https://github.com/LYHrmer/Rudder-Swerve-Control/blob/5b7095ef93a4259990bdfbef06aa55005a19933e/firmware/User/Application/src/CAN_receive.c) | CAN receive interrupt, motor decoding, and all CAN send functions. |
| [`firmware/User/modules/src/power_control.c`](https://github.com/LYHrmer/Rudder-Swerve-Control/blob/5b7095ef93a4259990bdfbef06aa55005a19933e/firmware/User/modules/src/power_control.c) | Motor power model and two functions that solve current from a power budget. |
| [`firmware/User/modules/inc/power_control.h`](https://github.com/LYHrmer/Rudder-Swerve-Control/blob/5b7095ef93a4259990bdfbef06aa55005a19933e/firmware/User/modules/inc/power_control.h) | Prototypes for the power functions. |
| [`firmware/User/modules/inc/Dji_motor.h`](https://github.com/LYHrmer/Rudder-Swerve-Control/blob/5b7095ef93a4259990bdfbef06aa55005a19933e/firmware/User/modules/inc/Dji_motor.h) | M3508, GM6020 and M2006 structs, torque and power constants, unit macros. No matching .c file is in the repository. |
| [`firmware/User/algorithm/src/pid.c`](https://github.com/LYHrmer/Rudder-Swerve-Control/blob/5b7095ef93a4259990bdfbef06aa55005a19933e/firmware/User/algorithm/src/pid.c) | Position and incremental PID with feedforward and filtered derivative, plus a sliding mode controller. |
| [`firmware/User/algorithm/src/slope.c`](https://github.com/LYHrmer/Rudder-Swerve-Control/blob/5b7095ef93a4259990bdfbef06aa55005a19933e/firmware/User/algorithm/src/slope.c) | Ramp with separate acceleration and deceleration steps. |
| [`firmware/User/algorithm/src/user_lib.c`](https://github.com/LYHrmer/Rudder-Swerve-Control/blob/5b7095ef93a4259990bdfbef06aa55005a19933e/firmware/User/algorithm/src/user_lib.c) | Ramps, first-order low-pass filter, limits, deadbands, angle wrapping. |
| [`docs/porting.md`](https://github.com/LYHrmer/Rudder-Swerve-Control/blob/5b7095ef93a4259990bdfbef06aa55005a19933e/docs/porting.md) | Porting notes. The text of the docs folder was not read for this tour. |
| [`docs/`](https://github.com/LYHrmer/Rudder-Swerve-Control/tree/5b7095ef93a4259990bdfbef06aa55005a19933e/docs) | Also holds `architecture.md`, `control-algorithm.md`, `parameters.md` and `testing.md` (not read for this tour). |

## To run it on your robot

- Steering zeros in `chassis_task.h`: `Forward_L_ecd` 0, `Forward_R_ecd` 7491, `Back_L_ecd` 2700, `Back_R_ecd` 0 (8192 counts per turn). The two 0 values look unset. Measure all four on your robot. Also set `GIMBAL_ENCODE_ZERO` (4614).
- Four-module output in `CAN_receive.c`: `CAN_cmd_rudder` and `CAN_cmd_chassis` write 0 into the bytes for motors 1 and 4. Fill them with `forward_L`, `back_R`, `motor1` and `motor4` for a full swerve chassis.
- Geometry at the top of `chassis_task.c`: `Wheel_Radius` 0.0625 m, `Wheel_To_Core_Distance` 0.239 m for each wheel, `Wheel_Azimuth` 7, 5, 3 and 1 times PI/4. Check order and sign against your motor numbering with the robot lifted off the ground.
- Drive scale in `chassis_task.h`: `M3508_MOTOR_RPM_TO_VECTOR` 0.00415. Its comment gives a 268/17 reduction ratio. Recompute it for your gearbox and wheel, then retune the speed loop.
- CAN wiring and IDs in `CAN_receive.h`: motors and supercapacitor on hcan2, gimbal board and yaw motor on hcan1. The yaw motor and front-right steering motor both use 0x206, so they must stay on separate buses.
- Gains in `chassis_task.h`: drive `CHASSIS_KP` 2000, `CHASSIS_KD` 20; steering `RUDDER_P_P` 10, `RUDDER_S_P` 1.5; chassis follow Kp 10, Kd 200. Treat them as starting values and retune on your robot.
- Power constants in `chassis_task.h`: `toque_coefficient`, `k1`, `k2`, `constant_3508` (its comment says it needs changing) and `GM6020_K0` to `GM6020_K3`. Fit them to your own motors.
- Supply the missing parts: HAL, FreeRTOS, CMSIS-DSP, `main.h`, `stm32.h`, `INS_task.h`, `detect_task.h`, `referee.h`, `UI_task.h`, `remote_control.h`, `CRC8_CRC16.h`, and a gimbal board that sends frame 0x115.

## Worth reusing

- Shortest-path steering with 90 degree flip and cos^3 speed scaling: `Rudder_motor_relative_angle_control` in `chassis_task.c`. Depends on `Rudder_Motor_t` and an 8192-count encoder.
- `slope.c` and `slope.h`: ramp with separate speed-up and slow-down steps. Needs a `main.h` and `fabs`; replace its other two includes with `math.h`.
- `user_lib.c` and `user_lib.h`: low-pass filter, limits, deadbands, `loop_fp32_constrain` angle wrap. Needs only standard math and a `main.h`.
- `power_forecast` in `power_control.c`: one-line motor power model from current and speed. Needs fitted constants.
- `send_pack` and `rece_pack` in `CAN_receive.h`: packed 8-byte frames for a gimbal board to chassis board link. Both boards must use the same layout.
- `pid.c`: PID library. Remove the `chassis_task.h` include and `chassis_move` extern to use it alone. Prefer `PID_POSITION`: the `PID_DELTA` branch subtracts the D term, which looks like a sign error.

## Watch out

- It will not compile as is: `chassis_task.h` has a stray `0f` after `float speed_set;` in `Chassis_Motor_t`, and the type `Rudder_control` is not defined in any published header.
- The README describes four swerve modules, but `CAN_receive.c` sends current only to front-right and back-left, which comments in `chassis_task.h` mark as the half-swerve setup. Of the modules, only those two feed the offline detector.
- No timeout for the gimbal board link is visible: the 0x115 handler in `CAN_receive.c` never calls `Detect_Feed`, so the last mode and speeds may stay active if the link drops. Add a timeout before driving.
- The check that stops output when the referee system cuts chassis power is commented out in `chassis_task`. Only `GIMBAL_DISCONNECT` and `NO_MOVE` send zero current.
- `Power_reso_M3508` has no effect: it changes a by-value argument and returns void. `Power_reso_GM6020` reads `Current` before setting it and takes the square root before checking for a negative value.
- `M3508_MOTOR_RPM_TO_VECTOR` is 10 times what its comment formula gives with a 0.0625 m wheel (about 0.000415), so drive speeds are not true m/s. `MAX_WHEEL_SPEED` 50 and the gains may rely on that.
- M3508 power constants differ between files: `toque_coefficient` 1.997e-6 and `k1` 1.453e-07 in `chassis_task.h`, but `M3508_K0` 2.497e-6 and `M3508_K1` 1.253e-07 in `Dji_motor.h`.
- The middle of `chassis_task.c` (kinematics, steering and power limiter code) was not in the text read. The library index says the limiters count only 2 of 4 modules. MIT covers the author's own code; some files carry DJI headers.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
