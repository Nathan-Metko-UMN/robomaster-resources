# Code tour: 2026-RMUC-Dart: dart launcher firmware with robot-arm reload, Ambition, season 2026

<!-- source: https://github.com/Ambition-control-code/2026-RMUC-Dart -->
<!-- section: embedded/dart-drone-control -->
<!-- about: STM32F407 and FreeRTOS firmware for Ambition's 2026 dart launcher: firing state machine, servo-arm reload, vision-guided yaw and referee system link. -->

C firmware for a four-dart RMUC dart launcher on an STM32F407IGHx, built with STM32 HAL, FreeRTOS and Keil MDK. It pulls, aims by vision, fires and reloads with a servo arm. The shown code covers the full firing cycle and has per-dart tuning values, but leftover code from other robots remains.

[Repository](https://github.com/Ambition-control-code/2026-RMUC-Dart) · Ambition (Shenyang Ligong University) · 2026 · license: not stated · commit `c1dc84e` of 2026-08-29

## How it runs

1. `Core/Src/main.c` starts CAN1/CAN2, USART1/3/6, SPI1 and timers, waits for `BMI088_init()` to succeed, then starts USB, the PWM trigger servo, referee DMA (`BSP_USART_Init`) and the arm servos (`Arm_Power_On_Init`).
2. `Core/Src/freertos.c` creates six tasks. Five do work: `Yaw_Reload_Control`, `Shoot_Control`, `Vision_Control`, `RobotArm_Control`, `LimitSw_Control`, all at `osPriorityIdle` with a 1 ms delay per loop. The IMU task is empty.
3. Inputs: `Hardware/motor.c` decodes motor feedback in the CAN interrupt, `Hardware/referee_system.c` fills `dart_referee`, and `Task/LimitSw_Task.c` fills `limsw` from the limit switches.
4. `Task/Vision_Task.c` sends a 9-byte packet over USB CDC each loop with hatch state and target. `recieve_vision_cdc` checks the 17-byte reply (header 0xA5, CRC16) and stores the yaw error in `need`.
5. `Task/Yaw_Reload_task.c`: holding KEY (PA0) for about 20 ms sets `system_auto_enable` and the feed, yaw, change and shoot auto flags. Before that, the axes follow the remote control `rc`.
6. `Task/Yaw_Reload_task.c` then homes the tension (Feed) and yaw axes on switches and moves them to stored offsets, tension only after the pull ends. Kalman-filtered vision error sets `yaw_state_Flag` after 5 loops in the dead zone.
7. `Task/Shoot_task.c` runs IDLE, PULL, HOLD, BACK, READY, FIRING, FIRE_HOLD, COOLDOWN. `rc.sl == 2` starts a pull; in auto mode, so does 0x020A reporting the hatch open during a match. The pull ends on `limsw.stopFlag1`.
8. `Task/Shoot_task.c` leaves READY for firing when `yaw_state_Flag`, `arm_ready_to_fire` and `feed_finish` are all 1, or after 6000 ms. The servo release time is 250 ms. Cooldown is 20 s per group of 2 darts.
9. From dart 2, `Arm_change_start` makes `Task/RobotArm_Task.c` set `Pull_Start_flag`, grab a dart, lay it as the Reload motor passes 130 and 150 degrees, release it, set `change_flag` to advance the dart-change axis, and return to ready.
10. Outputs: cascaded PID in `Hardware/motor.c` computes currents, and `Core/Src/can.c` sends them on CAN IDs 0x200 and 0x1FF. The Reload axis uses LADRC. The trigger servo is driven by `Servo_SetPulse`.

## Read in this order

| File | What is there |
|---|---|
| [`Dart_2026/README.md`](https://github.com/Ambition-control-code/2026-RMUC-Dart/blob/c1dc84e7dff7b68d33cf400d2c9038903e32d897/Dart_2026/README.md) | Project README in the firmware folder. Its text was not shown for this tour. The README text that was shown is an unfilled Gitee template. |
| [`Dart_2026/Core/Src/freertos.c`](https://github.com/Ambition-control-code/2026-RMUC-Dart/blob/c1dc84e7dff7b68d33cf400d2c9038903e32d897/Dart_2026/Core/Src/freertos.c) | Task list, priorities and stack sizes. The task bodies here are weak stubs, replaced by the files in Task/. |
| [`Dart_2026/Task/Shoot_task.h`](https://github.com/Ambition-control-code/2026-RMUC-Dart/blob/c1dc84e7dff7b68d33cf400d2c9038903e32d897/Dart_2026/Task/Shoot_task.h) | Trigger servo pulses, pull offset, hold times, READY timeout, cooldown and group size. |
| [`Dart_2026/Task/Shoot_task.c`](https://github.com/Ambition-control-code/2026-RMUC-Dart/blob/c1dc84e7dff7b68d33cf400d2c9038903e32d897/Dart_2026/Task/Shoot_task.c) | Main firing state machine, start and stop conditions, ramps for the two pull motors, per-shot reset. |
| [`Dart_2026/Task/RobotArm_Task.c`](https://github.com/Ambition-control-code/2026-RMUC-Dart/blob/c1dc84e7dff7b68d33cf400d2c9038903e32d897/Dart_2026/Task/RobotArm_Task.c) | Reload arm state machine, gripper position checks and the handshake flags used by the shooter. |
| [`Dart_2026/Task/Yaw_Reload_task.h`](https://github.com/Ambition-control-code/2026-RMUC-Dart/blob/c1dc84e7dff7b68d33cf400d2c9038903e32d897/Dart_2026/Task/Yaw_Reload_task.h) | Homing state enums, `vision_compensate`, `dart_referee_data` with field meanings, auto-mode flags. |
| [`Dart_2026/Task/Yaw_Reload_task.c`](https://github.com/Ambition-control-code/2026-RMUC-Dart/blob/c1dc84e7dff7b68d33cf400d2c9038903e32d897/Dart_2026/Task/Yaw_Reload_task.c) | Tension, yaw, arm rotation and dart-change axes. Tuning structs `feed_params`, `yaw_params` and `change_params` are at the top. |
| [`Dart_2026/Task/Vision_Task.h`](https://github.com/Ambition-control-code/2026-RMUC-Dart/blob/c1dc84e7dff7b68d33cf400d2c9038903e32d897/Dart_2026/Task/Vision_Task.h) | Packed USB packet layouts: 9 bytes to vision, 17 bytes from vision. |
| [`Dart_2026/Task/Vision_Task.c`](https://github.com/Ambition-control-code/2026-RMUC-Dart/blob/c1dc84e7dff7b68d33cf400d2c9038903e32d897/Dart_2026/Task/Vision_Task.c) | Packet building, CRC check, and the 100 ms call to the referee link watchdog. |
| [`Dart_2026/Task/LimitSw_Task.c`](https://github.com/Ambition-control-code/2026-RMUC-Dart/blob/c1dc84e7dff7b68d33cf400d2c9038903e32d897/Dart_2026/Task/LimitSw_Task.c) | Reads six switch inputs, debounces the pull switch for 50 ms and sets travel permissions. |
| [`Dart_2026/Hardware/motor.c`](https://github.com/Ambition-control-code/2026-RMUC-Dart/blob/c1dc84e7dff7b68d33cf400d2c9038903e32d897/Dart_2026/Hardware/motor.c) | Motor feedback decoding, `PID_Cal`, all PID gains and the per-mechanism drive functions. |
| [`Dart_2026/Core/Src/can.c`](https://github.com/Ambition-control-code/2026-RMUC-Dart/blob/c1dc84e7dff7b68d33cf400d2c9038903e32d897/Dart_2026/Core/Src/can.c) | CAN setup, motor current frames, `CAN_Health_Check` recovery and the 0x301 analog module request. |
| [`Dart_2026/Hardware/referee_system.c`](https://github.com/Ambition-control-code/2026-RMUC-Dart/blob/c1dc84e7dff7b68d33cf400d2c9038903e32d897/Dart_2026/Hardware/referee_system.c) | Referee frame search, CRC checks, parsing of 0x0001, 0x0105, 0x020A and 0x0201, debug counters, watchdog. |
| [`Dart_2026/Hardware/uart_Bus_servo.c`](https://github.com/Ambition-control-code/2026-RMUC-Dart/blob/c1dc84e7dff7b68d33cf400d2c9038903e32d897/Dart_2026/Hardware/uart_Bus_servo.c) | Bus servo driver, not shown here. Look here for the arm poses and moves such as `Grab_Object` and `Lay_1` that the arm task calls. |
| [`Dart_2026/Hardware/ladrc.c`](https://github.com/Ambition-control-code/2026-RMUC-Dart/blob/c1dc84e7dff7b68d33cf400d2c9038903e32d897/Dart_2026/Hardware/ladrc.c) | LADRC controller for the arm rotation motor. Not shown here. |
| [`Dart_2026/BMI088_222.ioc`](https://github.com/Ambition-control-code/2026-RMUC-Dart/blob/c1dc84e7dff7b68d33cf400d2c9038903e32d897/Dart_2026/BMI088_222.ioc) | CubeMX pin and peripheral configuration. The Keil project files are in Dart_2026/MDK-ARM. |

## To run it on your robot

- Motor IDs in `Hardware/motor.c`: CAN1 0x201 Right, 0x202 Left, 0x205 Feed, 0x206 Yaw; CAN2 0x202 Change, 0x206 Reload. Match the command frames in `Set_Motor_Current` in `Core/Src/can.c`.
- Switch pins: PE11 pull, PE13 and PE14 yaw limits, PC6 dart-change limit, PI6 tension zero, PI7 spare. `Task/LimitSw_Task.c` hard-codes these pins, so changing `main.h` alone is not enough.
- Travel offsets in `Task/Yaw_Reload_task.c`, in encoder degrees: `pos1_offset` 369500, `pos2_offset` 369200, yaw `pos2_offset` 142244, `dart_pos_offset` per dart, and 105000 per dart-change step.
- Vision tuning in `yaw_params`, `Task/Yaw_Reload_task.c`: center offset -4.50, dead zone +/-0.07, position gain 15, Kalman Q 1 and R 500. The unit of the vision yaw error is not stated.
- Trigger servo on PE9 (TIM1 channel 1, 50 Hz): `SERVO_PULSE_RELEASE` 1250 and `SERVO_PULSE_LOCK` 1650 in `Task/Shoot_task.h`.
- Arm angles in `Task/RobotArm_Task.c`: ready window 100 to 118 degrees, lay steps at 130 and 150 degrees, gripper readings 450 to 635 count as clamped. Re-measure all of them.
- PID gains are in `Fire_PID_Init`, `FEED_PID_Init`, `Yaw__PID_Init` and related functions in `Hardware/motor.c`. Pull and return ramp speeds are at the top of `Task/Shoot_task.c`.
- Serial links in `Core/Src/usart.c`: USART3 remote control at 100000 baud (PC11), USART6 referee system at 115200 baud (PG9/PG14), USART1 at 115200 baud (PA9/PB7). Vision uses USB CDC.

## Worth reusing

- `Hardware/referee_system.c` and `.h`: frame parser that resyncs after bad bytes, with debug counters and a DMA watchdog. Needs `crc.c`, USART6 circular DMA and the interrupt handler in `stm32f4xx_it.c`.
- `Task/Shoot_task.c` state machine: a clear pattern for pull, hold, return, fire and cooldown. Tied to globals from the arm, feed and yaw tasks.
- `CAN_Health_Check` in `Core/Src/can.c`: restarts a CAN bus after bus-off, error-passive or a stuck state. Needs only the HAL handles `hcan1` and `hcan2`.
- `PID_Cal` and `PID_T` in `Hardware/motor.c` and `motor.h`: PID with dead zone, integral separation and separate limits on each term. No hardware dependency.
- `Hardware/kalman.c` and `.h`: small one-dimensional Kalman filter with no dependencies.
- `Task/Vision_Task.h` packet structs: simple USB link to an onboard computer. Needs `crc.c` and the CDC code in `usbd_cdc_if.c`.

## Watch out

- The remote emergency stop (`rc.sl == 3`) works only in manual mode and only zeroes the two pull motors. `cond_estop` is forced to 0 when `shoot_auto_enable` is 1. The KEY switch to auto is one-way, so leaving it needs a reset.
- READY fires after 6000 ms (`READY_TIMEOUT_MS`) even if yaw is not locked, the tension axis is not in place or the arm is not clear. Change this before testing near people.
- The pull ends on one switch, PE11, active low with a pull-up. A broken wire reads as not pressed, and the pull target is 50000 degrees away. No pull timeout is visible in the shown code; part of `Pull_run` is cut.
- `main.c` loops forever if the BMI088 IMU does not answer, although the IMU task body in `Task/MyINS_Task.c` is commented out.
- Some comments are out of date. `PULL_HOLD_2S_MS` is 2500 ms, and `FIRE_HOLD_MS` is 3000 ms, not 1.5 s. `pos1_offset` and `pos2_offset` are chosen by hatch state or remote switch, not by target ID.
- `Vision_Task.c` always sends dart number 3 and target 1, whatever the real dart or referee target. The incoming CRC8 is not checked, only CRC16, and no vision timeout is visible in the shown code.
- `Hardware/solve_shoot.c` is armor plate aiming code credited to the South China Normal University Vanguard team, and `MY_Gimbal_Task.h` is for a 2021 infantry. No calls to either appear in the shown code.
- License is not stated. `main.h` includes names whose letter case differs from the files, such as `LADRC.h`, so a case-sensitive system will fail. Long parts of `Shoot_task.c` and `Yaw_Reload_task.c` were cut from this review.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
