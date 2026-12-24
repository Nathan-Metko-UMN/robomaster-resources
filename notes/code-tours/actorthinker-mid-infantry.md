# Code tour: Mid_Infantry: infantry gimbal and shooter board firmware (STM32F407), RM2026

<!-- source: https://github.com/ActorThinker/Mid_Infantry -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: STM32F407 gimbal-board firmware for a two-board RM2026 infantry: IMU attitude, yaw/pitch control, shooter with jam reversal and heat limit, USB vision link and CAN link to the chassis. -->

Firmware for the gimbal-side board of a two-board infantry, on an STM32F407IGH6 with FreeRTOS and Keil. It runs attitude estimation, yaw/pitch control, the shooter, operator input and the mini PC link, and sends chassis speed commands over CAN. All main tasks are present, but the README lists open bugs and the chassis board code is not here.

[Repository](https://github.com/ActorThinker/Mid_Infantry) · 2026 · license: not stated · commit `41c950e` of 2026-04-06 · [README notes](../repos/actorthinker-mid-infantry.md)

## How it runs

1. `Src/main.c`: sets a 168 MHz clock, starts CAN, SPI, timers and UARTs, calls `DWT_Init(168)`, then loops until `BMI088Init` succeeds. `Src/freertos.c` then creates `INSTask` and `Init_Task`.
2. `Init_Ctrl/Init_Task.c`: starts CAN1, CAN2, the remote receiver, ten software watchdogs and TIM3, creates `MainCtrl_Task`, `Shoot_Task`, `usb_task`, `Gimbal_Task`, `VT03_Task`, `Chassis_Task` and `Music_Task`, then deletes itself.
3. `Init_Ctrl/ins_task.c`: about every 1 ms reads the BMI088, runs the quaternion EKF, fills the global `IMU` (angles in degrees, rates in rad/s) and feeds `IMU_Dog`. Every second pass it runs the heater PID to 50 C.
4. `Init_Ctrl/MainCtrl_Task.c`: every 15 ms suspends or resumes the chassis, gimbal and shooter tasks by remote state, polls the watchdogs, and sends `Gimbal_action` (0x120) and `Gimbal_data` (0x130) in turn on CAN2.
5. `Agency/USB/USB_Task.c`: every 1 ms sends `SendDataImu_s` (attitude, rates, muzzle speed, team color) to the mini PC over USB CDC and copies the reply into `ReceiveVisionData` (target angles, rates, `dis`, `FireFlag`).
6. `Agency/Gimbal/Gimbal.c`, start-up: `MedianInit` picks the nearer of the front or back yaw center, then ramps yaw and pitch to center on motor encoder feedback. When `Time.GimbalInit` reaches 1000 it sets `SYSTEM_RUNNING`.
7. `Agency/Gimbal/Gimbal.c`, running at 1 ms: picks `gNormal` or `gAim`, updates targets from stick, mouse or vision, runs angle and speed PIDs on IMU feedback, and sends both GM6020 commands on CAN2 ID 0x1FF.
8. `Agency/Shoot/Shoot.c`, 1 ms: picks stop, ready, normal, running or stucking, reverses the feeder wheel on a jam, limits fire rate from barrel heat, and drives one M2006 and two RM3508 on CAN1 ID 0x200.
9. `Agency/Chassis/Chassis_Task.c` calls `RM_Lib/Src/Chassis.c` every 1 ms: picks follow, normal, spinning or check mode, rotates the motion command by the yaw encoder angle, and sends vx, vy, rotate and `Close_flag` on CAN2 ID 0x110.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/ActorThinker/Mid_Infantry/blob/41c950e121bc57f919f9b5cb7b395d2a0585e086/README.md) | Chinese overview: tasks, data flow, reading order, and a self-review listing known bugs by priority |
| [`Src/main.c`](https://github.com/ActorThinker/Mid_Infantry/blob/41c950e121bc57f919f9b5cb7b395d2a0585e086/Src/main.c) | Clock and peripheral start-up, blocking IMU init, scheduler start |
| [`Src/freertos.c`](https://github.com/ActorThinker/Mid_Infantry/blob/41c950e121bc57f919f9b5cb7b395d2a0585e086/Src/freertos.c) | Creates `INSTask` and `Init_Task` |
| [`Init_Ctrl/Init_Task.c`](https://github.com/ActorThinker/Mid_Infantry/blob/41c950e121bc57f919f9b5cb7b395d2a0585e086/Init_Ctrl/Init_Task.c) | CAN, remote and watchdog setup; creates all application tasks with priorities and stack sizes |
| [`Init_Ctrl/MainCtrl_Task.c`](https://github.com/ActorThinker/Mid_Infantry/blob/41c950e121bc57f919f9b5cb7b395d2a0585e086/Init_Ctrl/MainCtrl_Task.c) | 15 ms supervisor: remote-loss handling, board-to-board status frames, watchdog polling |
| [`Init_Ctrl/ins_task.c`](https://github.com/ActorThinker/Mid_Infantry/blob/41c950e121bc57f919f9b5cb7b395d2a0585e086/Init_Ctrl/ins_task.c) | IMU read, EKF call, axis mapping into the global `IMU`, heater control |
| [`Components/Algorithm/QuaternionEKF.c`](https://github.com/ActorThinker/Mid_Infantry/blob/41c950e121bc57f919f9b5cb7b395d2a0585e086/Components/Algorithm/QuaternionEKF.c) | Six-state EKF (quaternion plus x and y gyro bias) with a chi-square test, by Wang Hongxi |
| [`Components/Variate.h`](https://github.com/ActorThinker/Mid_Infantry/blob/41c950e121bc57f919f9b5cb7b395d2a0585e086/Components/Variate.h) | Shared globals header included by most modules; the README places `GIMBAL_SUM` here. Contents not shown to this tour |
| [`Agency/Gimbal/Gimbal.c`](https://github.com/ActorThinker/Mid_Infantry/blob/41c950e121bc57f919f9b5cb7b395d2a0585e086/Agency/Gimbal/Gimbal.c) | Gimbal modes, all yaw and pitch gains, centering, motor output, CAN2 receive callback |
| [`Agency/Shoot/Shoot.c`](https://github.com/ActorThinker/Mid_Infantry/blob/41c950e121bc57f919f9b5cb7b395d2a0585e086/Agency/Shoot/Shoot.c) | Shooter states, friction and feeder wheel PIDs, jam reversal, heat limit, CAN1 receive callback |
| [`Agency/USB/USB_Task.h`](https://github.com/ActorThinker/Mid_Infantry/blob/41c950e121bc57f919f9b5cb7b395d2a0585e086/Agency/USB/USB_Task.h) | Byte layout of both mini PC frames; `USB_Task.c` fills and reads them |
| [`RM_Lib/Src/Chassis.c`](https://github.com/ActorThinker/Mid_Infantry/blob/41c950e121bc57f919f9b5cb7b395d2a0585e086/RM_Lib/Src/Chassis.c) | Chassis mode choice, follow and spinning speed, command sent to the chassis board |
| [`RM_Lib/Src/CANDrive.c`](https://github.com/ActorThinker/Mid_Infantry/blob/41c950e121bc57f919f9b5cb7b395d2a0585e086/RM_Lib/Src/CANDrive.c) | CAN filters, transmit and receive helpers |
| [`Agency/WatchDog/Callback_Function.c`](https://github.com/ActorThinker/Mid_Infantry/blob/41c950e121bc57f919f9b5cb7b395d2a0585e086/Agency/WatchDog/Callback_Function.c) | Watchdog callbacks, judging by the name and the README reading order. Contents not shown to this tour |
| [`Agency/VT03/`](https://github.com/ActorThinker/Mid_Infantry/tree/41c950e121bc57f919f9b5cb7b395d2a0585e086/Agency/VT03) | Code for `VT03_Task`, included by the gimbal, shooter and chassis files. Contents not shown to this tour |
| [`Application/`](https://github.com/ActorThinker/Mid_Infantry/tree/41c950e121bc57f919f9b5cb7b395d2a0585e086/Application) | Near-duplicate of `Init_Ctrl/`, apparently older: its EKF init call does not match the current header. Read `Init_Ctrl/` instead |

## To run it on your robot

- Motor IDs: CAN2 pitch 0x205 and yaw 0x206 in `Agency/Gimbal/Gimbal.c`; CAN1 feeder wheel 0x201, right friction wheel 0x202, left 0x203 in `Agency/Shoot/Shoot.c`. Any new CAN2 ID must also go into the filter list in `RM_Lib/Src/CANDrive.c`.
- Gimbal centers: set `Yaw_Mid_Front`, `Yaw_Mid_Back`, `Yaw_Mid_Left`, `Yaw_Mid_Right` and `Pitch_Mid` in encoder counts. Set `P_ADD_limit` and `P_LOSE_limit` in degrees of IMU pitch. Definitions are not shown; start with `Components/Variate.h`.
- Gimbal gains: retune the `INIT`, `GYRO` and `AIM` sets in `GimbalInit()`, `Agency/Gimbal/Gimbal.c`. Yaw speed gains are negative in `GYRO` (-1000) and `AIM` (-1250) but positive in `INIT` (10), so check the motor direction first.
- Shooter: in `Agency/Shoot/Shoot.c` set `reduction_ratio` (36), `caliper` (12 projectiles per feeder turn) and the PID gains. Also set `SHOOT_SPEED`, `PLUCK_SPEED` and `ONE_BULLET_ANGLE`, whose definitions are not shown.
- Spinning: `RM_Lib/Src/Chassis.c` varies speed using fixed yaw encoder values (edges 1730, 3780, 5830, 7880; midpoints 865, 2755, 4805, 6855, 8036). Recompute them for your yaw zero.
- IMU mounting: `IMU_Rx()` in `Init_Ctrl/ins_task.c` maps pitch rate to gyro axis 0, roll to axis 1 and yaw to axis 2. Change this if the board is mounted another way.
- Mini PC link: match the packed structs in `Agency/USB/USB_Task.h` (0x5A start, 0xA5 end). The board sends angles in rad but uses received `Ref_Yaw` and `Ref_Pitch` in degrees.
- Chassis board: you must supply firmware that reads 0x110, 0x120 and 0x130 and sends 0x101 (game state, color, heat) and 0x102 (chassis speed, muzzle speed as two floats) on CAN2.

## Worth reusing

- Attitude EKF: `Components/Algorithm/QuaternionEKF.c` with `Components/kalman_filter.c`. Needs CMSIS-DSP matrix functions and a time step. Remove its `USB_Task.h` include.
- `Components/Controller/controller.c`: PID, feedforward, disturbance observer and tracking differentiator. Needs `Bsp/bsp_dwt.c` and the `OLS_*` and `float_constrain` helpers, likely in `Components/user_lib.c`.
- `Agency/Referee.h`: packed structs and command IDs for referee system messages, with bit-level Chinese comments. Header only; check it against the current protocol.
- `Agency/Serialport/plotter.cpp`: C++17 class that streams 1 to 12 floats over a UART for live plots. Needs the STM32 HAL and, by default, UART transmit DMA. Its task is commented out here.
- `Bsp/bsp_dwt.c`: cycle-counter time steps, timeline and delay for Cortex-M4. Needs only the CMSIS device header and the CPU clock in MHz.

## Watch out

- The CAN2 filter in `RM_Lib/Src/CANDrive.c` lists only 0x101, 0x205, 0x206 and 0x000. As shown, 0x102 is blocked, so chassis speed and muzzle speed would not update and `Down_Dog` would not be fed.
- Switch `s1` can fire with no trigger press: 1 selects single-shot mode, 3 enters auto-aim and spins the friction wheels. Auto-fire checks `FireFlag` and `dis` but not `PC_State`, and the last vision frame is never cleared.
- Manual pitch has no working software limit in `Gimbal.c`: `limit()` acts on `Ref[Mech].Pitch`, but the PID uses `Ref[Gyro].Pitch`. Only the vision pitch target is limited. Fit hard stops and fix this first.
- On remote loss, `MainCtrl_Task` suspends the gimbal, shooter and chassis tasks without sending zero commands itself. The watchdog callbacks were not shown, so test what each motor and the chassis board do when frames stop.
- The final gimbal output clamp uses index `GIMBAL_SUM`, not `PITCH` or `YAW`, so it does not limit the real commands. Vision terms `Ref_aPitch` and `Ref_aYaw` are added after the PID.
- Barrel heat limiting runs only in continuous fire when `Referee_data_Rx.game_state == 1`. In other game states the feeder target is a fixed 4000 rpm. `shoot_time` only counts up and wraps; at 0 the mid-range formula divides by zero.
- USB: `MX_USB_DEVICE_Init()` is called from two tasks, and received frames get no start, end or length check. The README also says the receive path may read old data. Its 0x102 parsing bug is already fixed in `Gimbal.c`.
- No license is stated, and some files credit outside authors (Wang Hongxi, Polarbear). This tour saw 67 of 138 text files; `Variate.h`, `VT03.c`, `usbd_cdc_if.c` and `Callback_Function.c` were not among them.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
