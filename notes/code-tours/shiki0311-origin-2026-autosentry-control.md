# Code tour: Origin 2026 sentry firmware: swerve chassis board and gimbal board (ECUST)

<!-- source: https://github.com/shiki0311/origin_2026_autosentry_control -->
<!-- section: embedded/robot-code -->
<!-- about: Two-board STM32F407 firmware in C for Origin's season 2026 sentry: swerve chassis with power limiting and speed estimation, plus a two-stage yaw gimbal. -->

C firmware for the Origin team's season 2026 sentry. It runs FreeRTOS on two STM32F407 C boards: one drives a four-module swerve chassis, the other runs the gimbal, shooter, referee system link and USB link to the onboard computer. Measured offsets, tuned gains and a match mode suggest it ran on a real robot.

[Repository](https://github.com/shiki0311/origin_2026_autosentry_control) · Origin (East China University of Science and Technology) · 2026 · license: not stated · commit `b4d2f34` of 2026-09-18

## How it runs

1. Chassis start: `chassis_board/Src/main.c` plays a blocking tune of about 3.7 s, creates the CAN queues and 1 ms send timers, then sets the CAN filters. `chassis_board/Src/freertos.c` creates `INS_Task`, `Chassis_Task`, `detect_task` and `LED_Task`.
2. Gimbal start: `gimbal_board/Src/main.c` sets up USB, CAN, remote control (USART3), referee system (USART6) and TIM1 for IMU data to the onboard computer. `freertos.c` there adds `Gimbal_Task`, `Shoot_Task`, `referee_usart_task` and `Send_Chassis_Task`.
3. Attitude: `INS_Task_Mahony.c` reads the BMI088 by SPI DMA, updates the quaternion with a 1 ms step and fills `INS`. After its first pass it gives `ins_init_done_semaphore`, which releases `Gimbal_Task`.
4. Gimbal: `Gimbal_Task.c` loops with a 2 ms delay. `Gimbal_Mode_Update` picks one of seven modes from the remote control and `NUC_Data_Receive`; the handler in `gimbal_commands` computes currents for big yaw (DM6006), small yaw and pitch (both GM6020).
5. Board link: the chassis board receives CAN2 frames `0x10` (remote control) and `0x11` (navigation speed, mode, power limit, buffer energy, game state). `bsp_can_chassis.c` unpacks them into `chassis_rc_ctrl` and `nav_ctrl`.
6. Chassis state: about every 2 ms `Chassis_Task.c` updates motor data, runs `Chassis_Odom_Update`, selects `FOLLOW_GIMBAL`, `ROTATE` or `CHASSIS_SAFE`, and sets the power limit from the referee system, buffer energy and supercapacitor.
7. Chassis control: `Chassis_Vector_To_Steer_Angle` and `Chassis_Vector_To_Wheel_Speed` in `Chassis_Task.c` turn vx, vy, wz into module targets. PID plus feedforward gives currents for four GM6020 steer and four M3508 wheel motors.
8. Power limit: `Chassis_Power_Control` in `Chassis_Power_Limiter.c` predicts total power. If it is over the limit, it scales all eight currents with a Lagrange multiplier found by bisection (up to 30 steps, 0.8 W tolerance).
9. Output: `Allocate_Can_Msg` in `bsp_can_chassis.c` queues frames and `Can_Timer_Task.c` sends one queued frame per bus every 1 ms. Four of five loops send motor currents; the fifth sends the supercapacitor command.

## Read in this order

| File | What is there |
|---|---|
| [`chassis_board/Chassis_Board/Tasks/Chassis_Task.c`](https://github.com/shiki0311/origin_2026_autosentry_control/blob/b4d2f34e95a194c47c664cf7a8bb68a95cd32749/chassis_board/Chassis_Board/Tasks/Chassis_Task.c) | Main chassis loop: modes, power limit choice, swerve kinematics, stuck-steer handling on bumpy road, current output |
| [`chassis_board/Chassis_Board/Tasks/Chassis_Task.h`](https://github.com/shiki0311/origin_2026_autosentry_control/blob/b4d2f34e95a194c47c664cf7a8bb68a95cd32749/chassis_board/Chassis_Board/Tasks/Chassis_Task.h) | Chassis sizes, steer encoder offsets, spinning speeds, all chassis gains, and the `nav_ctrl_t` struct |
| [`chassis_board/Chassis_Board/BSP/bsp_can_chassis.c`](https://github.com/shiki0311/origin_2026_autosentry_control/blob/b4d2f34e95a194c47c664cf7a8bb68a95cd32749/chassis_board/Chassis_Board/BSP/bsp_can_chassis.c) | CAN filters, receive callback, frame unpacking and send queues; IDs are in `bsp_can_chassis.h` |
| [`chassis_board/Chassis_Board/App/Chassis_Power_Limiter.c`](https://github.com/shiki0311/origin_2026_autosentry_control/blob/b4d2f34e95a194c47c664cf7a8bb68a95cd32749/chassis_board/Chassis_Board/App/Chassis_Power_Limiter.c) | Power prediction and current scaling; motor power coefficients are in the matching `.h` |
| [`chassis_board/Chassis_Board/App/Chassis_Odom.c`](https://github.com/shiki0311/origin_2026_autosentry_control/blob/b4d2f34e95a194c47c664cf7a8bb68a95cd32749/chassis_board/Chassis_Board/App/Chassis_Odom.c) | Chassis speed observer from wheel speed, steer angle and gyro, with an uncertainty value from 0 to 1 |
| [`chassis_board/docs/Chassis_Odom_Design.md`](https://github.com/shiki0311/origin_2026_autosentry_control/blob/b4d2f34e95a194c47c664cf7a8bb68a95cd32749/chassis_board/docs/Chassis_Odom_Design.md) | Design document that the speed observer code cites for its derivation and tuning (content not shown) |
| [`chassis_board/Chassis_Board/Tasks/detect_task.c`](https://github.com/shiki0311/origin_2026_autosentry_control/blob/b4d2f34e95a194c47c664cf7a8bb68a95cd32749/chassis_board/Chassis_Board/Tasks/detect_task.c) | Offline detection used through `detect_hook` and `toe_is_error` (content not shown) |
| [`gimbal_board/Gimbal_Board/Tasks/Gimbal_Task.c`](https://github.com/shiki0311/origin_2026_autosentry_control/blob/b4d2f34e95a194c47c664cf7a8bb68a95cd32749/gimbal_board/Gimbal_Board/Tasks/Gimbal_Task.c) | Gimbal modes, two-stage yaw and pitch control, enemy search sweep, pitch gravity compensation |
| [`gimbal_board/Gimbal_Board/Tasks/Gimbal_Task.h`](https://github.com/shiki0311/origin_2026_autosentry_control/blob/b4d2f34e95a194c47c664cf7a8bb68a95cd32749/gimbal_board/Gimbal_Board/Tasks/Gimbal_Task.h) | Gimbal gains, feedforward, encoder zeros, angle limits and search ranges |
| [`gimbal_board/Gimbal_Board/Tasks/INS_Task_Mahony.c`](https://github.com/shiki0311/origin_2026_autosentry_control/blob/b4d2f34e95a194c47c664cf7a8bb68a95cd32749/gimbal_board/Gimbal_Board/Tasks/INS_Task_Mahony.c) | Active attitude task; `INS_Task_ekf.c` is the alternative, chosen by `USE_EKF` in `gimbal_board/Inc/main.h` |
| [`gimbal_board/Gimbal_Board/Tasks/Shoot_Task.c`](https://github.com/shiki0311/origin_2026_autosentry_control/blob/b4d2f34e95a194c47c664cf7a8bb68a95cd32749/gimbal_board/Gimbal_Board/Tasks/Shoot_Task.c) | Shooter task (content not shown) |
| [`gimbal_board/Gimbal_Board/Tasks/Send_Chassis_Task.c`](https://github.com/shiki0311/origin_2026_autosentry_control/blob/b4d2f34e95a194c47c664cf7a8bb68a95cd32749/gimbal_board/Gimbal_Board/Tasks/Send_Chassis_Task.c) | Task named for sending data to the chassis board (content not shown) |
| [`gimbal_board/Gimbal_Board/App/Cboard_To_Nuc_usbd_communication.c`](https://github.com/shiki0311/origin_2026_autosentry_control/blob/b4d2f34e95a194c47c664cf7a8bb68a95cd32749/gimbal_board/Gimbal_Board/App/Cboard_To_Nuc_usbd_communication.c) | USB link between the gimbal board and the onboard computer (content not shown) |
| [`gimbal_board/Gimbal_Board/App/Referee.c`](https://github.com/shiki0311/origin_2026_autosentry_control/blob/b4d2f34e95a194c47c664cf7a8bb68a95cd32749/gimbal_board/Gimbal_Board/App/Referee.c) | Referee system data; works with `Tasks/referee_usart_task.c` (content not shown) |
| [`gimbal_board/Gimbal_Board/BSP/bsp_DMIMU.c`](https://github.com/shiki0311/origin_2026_autosentry_control/blob/b4d2f34e95a194c47c664cf7a8bb68a95cd32749/gimbal_board/Gimbal_Board/BSP/bsp_DMIMU.c) | Driver for the external DM IMU on CAN2, whose gyro gives the big yaw speed (content not shown) |
| [`CLAUDE.md`](https://github.com/shiki0311/origin_2026_autosentry_control/blob/b4d2f34e95a194c47c664cf7a8bb68a95cd32749/CLAUDE.md) | Project notes for an AI coding tool; the repository has no README (content not shown) |

## To run it on your robot

- CAN IDs, `bsp_can_chassis.h`: CAN1 has wheel M3508 at `0x201` to `0x204`, steer GM6020 at `0x205` to `0x208`, supercapacitor `0x130`/`0x140`. CAN2 has big yaw at `0x300` and board link at `0x10`/`0x11`. The CAN2 filter lists only those three IDs.
- Chassis size, `Chassis_Task.h`: 0.06 m wheel radius, 13.72 reduction ratio, 0.41 m by 0.41 m wheel spacing, 0.2899 m to center. `M_PER_SEC_TO_RPM` (2183.6) is a typed-in number, so recalculate it by hand when radius or ratio changes.
- Steer zeros, `Chassis_Task.h`: replace `STEER_MOROR1_ENC_OFFSET` to `STEER_MOROR4_ENC_OFFSET` (3387, 7673, 764, 3463; misspelled in the code) and the four `CHASSIS_FOLLOW_GIMBAL_*ZERO` angles (272.7, 92.7, 182.7, 2.7 degrees).
- Gimbal zeros, `Gimbal_Task.h`: set `SMALL_YAW_MIDDLE_ENC_ZERO` (2497), pitch limits (encoder 3825 to 4830), search ranges, `PITCH_MOTOR_GRAVITY_STATIC_COMPENSATE` (5300) and `PITCH_CENTROID_OFFSET_ANGLE` (-55.28 degrees).
- IMU mounting: `BMI088_BOARD_INSTALL_SPIN_MATRIX` is identity in the chassis `INS_Task.c` but rotated in `INS_Task_Mahony.c`. Gyro offsets are typed into both files for these exact boards; measure your own with `mpu_offset_clc`.
- Power model, `Chassis_Power_Limiter.h`: `M3508_*` and `GM6020_*` are partly calculated, partly fitted from tests; refit them for other motors or gearboxes. With no referee system, set `HAVE_REFEREE_SYSTEM` to 0 in `Chassis_Task.c`.
- Pitch encoder wrap, `Gimbal_Data_Update` in `Gimbal_Task.c`: it compares raw encoder counts with limits converted to degrees. This does nothing at the current limits, but fix it if your pitch range crosses the encoder zero.
- Navigation speed: the frame `0x11` range is +/-10 m/s (12 bits), set in `bsp_can_chassis.c`. `Chassis_Task.h` defines the same name `NAV_MAX_SPEED` as 4 m/s in rpm. Keep the sender on the gimbal board in step with the first one.

## Worth reusing

- `Chassis_Power_Limiter.c/.h`: power limiter for a four-module swerve chassis. Needs the motor structs in `motor.h`, `toe_is_error`, `limit` and `my_fabsf`.
- `Chassis_Odom.c/.h`: swerve speed observer with wheel weighting, outlier removal and hold on bad data. Needs `motor.h`, BMI088 gyro, `detect_task.h`, `user_common_lib.h`, CMSIS-DSP and `Chassis_Task.h` sizes.
- `Can_Timer_Task.c` with the queues in `bsp_can_chassis.c`: paced CAN sending from FreeRTOS software timers. Needs the STM32 HAL and `CanTxMsgTypeDef`.
- Mode table pattern in `Chassis_Task.c` and `Gimbal_Task.c`: an enum indexes an array of handler functions, so a new mode needs one enum value, one handler and one selection rule.
- `Vofa_send.c/.h`: sends 2, 4 or 8 floats by UART DMA for live plots. Needs only the HAL UART handles; check which port each function uses.

## Watch out

- `COMPETE_MODE` is 1 in `Chassis_Task.c`. If the remote control is lost after `game_start` was set, the chassis keeps running, and it goes to `ROTATE` if navigation data is lost too. Set it to 0 for bench tests.
- An offline wheel motor forces `CHASSIS_SAFE`, but an offline steer motor does not: for lost devices, the safe condition in `Chassis_Mode_Update` tests only the four wheel motors and the remote control.
- `DEGREE_TO_RAD` is 0.0172532 in both `Chassis_Task.h` and `Gimbal_Task.h`; the right value is 0.0174533, so results are about 1.1% low. `Chassis_Odom.h` notes the error and uses its own constant for steer angles.
- A comment in `Gimbal_Task.c` says it waits for the attitude filter to converge, but `INS_Task_Mahony.c` releases the semaphore after one loop pass. The gimbal may start before the angles settle.
- `Chassis_Odom` results do not leave the board by CAN: `bsp_can_chassis.c` has no frame for them. The part of `Chassis_Task.c` shown only plots them through `Vofa_Send_Data4` on USART1, and that debug output runs in every loop.
- In `Allocate_Motor_Weight` the steer weight uses signed current and speed. A steer motor turning in the negative direction drops to the minimum weight, so it can lose more current under the power limit than one turning the other way.
- The listed files have `AHRS.h` but no source for `AHRS_update`, and no license file. Several includes differ from file names in letter case (`ahrs.h`, `referee.h`), which fails on a case-sensitive system.
- This tour is based on part of the source. The middle of `Chassis_Task.c` and `Gimbal_Task.c`, the shooter, USB, referee system and offline detection files were not shown, so read those before relying on them.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
