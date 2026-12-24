# Code tour: Zhongzhou Zhulong 2026 engineer robot firmware for three STM32H723 boards

<!-- source: https://github.com/no-saying/2026_zzu_engineer -->
<!-- section: embedded/robot-code -->
<!-- about: FreeRTOS firmware in C for a 2026 engineer robot: three STM32H723 projects for the chassis, remote receiver and gimbal boards, based on Hunan University's basic_framework. -->

C firmware for the RM2026 engineer of Zhongzhou Zhulong (Zhengzhou University): three separate FreeRTOS projects for STM32H723VGTx boards. Based on Hunan University's basic_framework and its STM32H723 port by Nanchang Hangkong University. The template's shooter, keyboard control and emergency stop are commented out.

[Repository](https://github.com/no-saying/2026_zzu_engineer) · WGSPARK (Zhengzhou University) · 2026 · license: not stated · commit `631c33a` of 2026-05-24 · [README notes](../repos/no-saying-2026-zzu-engineer.md)

## How it runs

1. Boot, `Core/Src/main.c` (same in all three projects, except `send_3` skips `MX_TIM1_Init()`): sets up clocks, 3 FDCAN buses, UARTs, SPI and timers, calls `RobotInit()`, then starts the FreeRTOS scheduler.
2. Init, `application/robot.c`: `RobotInit()` turns interrupts off, then calls `BSPInit()`, `RobotCMDInit()`, `GimbalInit()`, `ChassisInit()` (not on the `GIMBAL_BOARD` build) and `OSTaskInit()`. `ShootInit()` is commented out.
3. Tasks, `application/robot_task.h`: creates `instask` (1 ms delay), `motortask` (1 ms), `robottask` (5 ms, about 200 Hz), `daemontask` (10 ms) and, except on `GIMBAL_BOARD`, `uitask`. It also calls `DMMotorControlInit()`.
4. Attitude, `modules/imu/ins_task.c`: `INS_Task()` reads the BMI088, runs a quaternion EKF, fills yaw, pitch, roll and `YawTotalAngle`, and passes the angles to `VisionSetAltitude()`. It also holds the IMU at 40 C with a heater PID.
5. Commands, `application/cmd/robot_cmd.c`: `RobotCMDTask()` reads topics `chassis_feed` (CAN on `GIMBAL_BOARD`), `gimbal_feed` and `shoot_feed`, then `RemoteControlSet()` turns sticks and switches into `chassis_cmd_send` and `gimbal_cmd_send`.
6. Mapping in the chassis project's `robot_cmd.c`: left switch 3 gives `CHASSIS_FORCE`, else `CHASSIS_ZERO_FORCE`. `dial` sets `motor_claw_state`, `sa` `motor_custom_state`, `sc`/`sd` `motor_remote_ctl_1/2`. Raw sticks +671 also go to `gimbal_cmd`.
7. Publishing, `robot_cmd.c`: sends topics `chassis_cmd`, `gimbal_cmd` and `shoot_cmd`, then calls `VisionSend()`. On `GIMBAL_BOARD` the chassis command goes over CAN instead, through `CANCommSend()` (tx 0x312, rx 0x311 on `hcan1`).
8. Apps, `application/gimbal/` and `application/chassis/`: `GimbalTask()` then `ChassisTask()` (not on `GIMBAL_BOARD`) run after the commands in the same 5 ms loop. Their .c files were not shown, so wheel math, claw logic and power limit are not covered.
9. Motor output, `modules/motor/motor_task.c`: `MotorControlTask()` runs `DJIMotorControl()` and `LKMotorControl()` every 1 ms. DM motors are started separately from `robot_task.h`.
10. Operator screen, `modules/referee/referee_task.c`: `MyUIInit()` waits for a robot ID from the referee system, draws the static labels, then `UITask()` redraws only the fields that changed.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/no-saying/2026_zzu_engineer/blob/631c33a4bc16333b7f62afcaa1acae6b1dba2a12/README.md) | Chinese overview: the three projects, layers, build and flashing notes, changes from the base framework |
| [`gongcheng_new_chassis/application/robot_def.h`](https://github.com/no-saying/2026_zzu_engineer/blob/631c33a4bc16333b7f62afcaa1acae6b1dba2a12/gongcheng_new_chassis/application/robot_def.h) | Board type, robot sizes, mode enums and message structs. Each project has its own copy, and they differ |
| [`gongcheng_new_chassis/application/robot.c`](https://github.com/no-saying/2026_zzu_engineer/blob/631c33a4bc16333b7f62afcaa1acae6b1dba2a12/gongcheng_new_chassis/application/robot.c) | `RobotInit()` and `RobotTask()`: which applications are active |
| [`gongcheng_new_chassis/application/robot_task.h`](https://github.com/no-saying/2026_zzu_engineer/blob/631c33a4bc16333b7f62afcaa1acae6b1dba2a12/gongcheng_new_chassis/application/robot_task.h) | All FreeRTOS tasks, stack sizes, priorities and periods |
| [`gongcheng_new_chassis/application/cmd/robot_cmd.c`](https://github.com/no-saying/2026_zzu_engineer/blob/631c33a4bc16333b7f62afcaa1acae6b1dba2a12/gongcheng_new_chassis/application/cmd/robot_cmd.c) | Remote input to chassis, claw and custom mechanism commands |
| [`gongcheng_new_chassis/application/chassis/`](https://github.com/no-saying/2026_zzu_engineer/tree/631c33a4bc16333b7f62afcaa1acae6b1dba2a12/gongcheng_new_chassis/application/chassis) | Chassis control; the README names mecanum wheel math and power limit (.c file not shown) |
| [`gongcheng_new_chassis/application/gimbal/`](https://github.com/no-saying/2026_zzu_engineer/tree/631c33a4bc16333b7f62afcaa1acae6b1dba2a12/gongcheng_new_chassis/application/gimbal) | Consumer of `gimbal_cmd`, which carries the claw and custom mechanism fields (.c file not shown) |
| [`gongcheng_new_chassis/modules/motor/`](https://github.com/no-saying/2026_zzu_engineer/tree/631c33a4bc16333b7f62afcaa1acae6b1dba2a12/gongcheng_new_chassis/modules/motor) | Drivers for DJI, DM, GO, HT, LK, servo and step motors, plus `motor_task.c` |
| [`gongcheng_new_chassis/modules/imu/ins_task.c`](https://github.com/no-saying/2026_zzu_engineer/blob/631c33a4bc16333b7f62afcaa1acae6b1dba2a12/gongcheng_new_chassis/modules/imu/ins_task.c) | BMI088 attitude estimate, heater control and frame conversion functions |
| [`gongcheng_new_chassis/modules/message_center/`](https://github.com/no-saying/2026_zzu_engineer/tree/631c33a4bc16333b7f62afcaa1acae6b1dba2a12/gongcheng_new_chassis/modules/message_center) | Publish and subscribe system that links the applications |
| [`gongcheng_new_chassis/modules/buffer/`](https://github.com/no-saying/2026_zzu_engineer/tree/631c33a4bc16333b7f62afcaa1acae6b1dba2a12/gongcheng_new_chassis/modules/buffer) | Delay buffer: README says it returns values from 0 to 20 cycles ago |
| [`gongcheng_new_chassis/modules/referee/`](https://github.com/no-saying/2026_zzu_engineer/tree/631c33a4bc16333b7f62afcaa1acae6b1dba2a12/gongcheng_new_chassis/modules/referee) | Referee system parser and operator screen drawing |
| [`gongcheng_new_chassis/bsp/`](https://github.com/no-saying/2026_zzu_engineer/tree/631c33a4bc16333b7f62afcaa1acae6b1dba2a12/gongcheng_new_chassis/bsp) | Wrappers for CAN, UART, SPI, PWM, ADC, flash, USB, timing and logging |
| [`gongcheng_new_chassis/Core/Src/fdcan.c`](https://github.com/no-saying/2026_zzu_engineer/blob/631c33a4bc16333b7f62afcaa1acae6b1dba2a12/gongcheng_new_chassis/Core/Src/fdcan.c) | CAN pins and bit timing generated by STM32CubeMX |
| [`gongcheng_new_receive_remote/`](https://github.com/no-saying/2026_zzu_engineer/tree/631c33a4bc16333b7f62afcaa1acae6b1dba2a12/gongcheng_new_receive_remote) | Second full project (`ONE_BOARD`): remote receiver board, passes `dial` to the chassis app as `SA` |
| [`gongcheng_new_send_3/`](https://github.com/no-saying/2026_zzu_engineer/tree/631c33a4bc16333b7f62afcaa1acae6b1dba2a12/gongcheng_new_send_3) | Third full project (`GIMBAL_BOARD`): sends chassis commands over CAN; the only one with `modules/key/` |

## To run it on your robot

- Board type: set exactly one of `ONE_BOARD`, `CHASSIS_BOARD` or `GIMBAL_BOARD` in each project's `application/robot_def.h`. Two at once stops the build with an error.
- Chassis size in `robot_def.h`: `WHEEL_BASE` 350 mm, `TRACK_WIDTH` 300 mm, `RADIUS_WHEEL` 60 mm, `REDUCTION_RATIO_WHEEL` 19.0. The values are the same in all three projects; replace them with your own.
- Gimbal values in `robot_def.h`: `YAW_CHASSIS_ALIGN_ECD` 6841, `PITCH_HORIZON_ECD` 3412, pitch limits -30 to 30 degrees, `GYRO2GIMBAL_DIR_*` signs. No active code in the files shown uses them, so check the gimbal and chassis apps.
- Serial ports in `robot_cmd.c`: remote receiver on `huart5`, vision on `huart9`. A code comment says a DBUS receiver on a self-made board needs a UART with a signal inverter. The referee port is set in a file not shown.
- CAN pins in `Core/Src/fdcan.c`: FDCAN1 PD0/PD1, FDCAN2 PB5/PB6, FDCAN3 PD12/PD13. Classic CAN frames, automatic retransmission off, timing works out to 1 Mbit/s with the 480 MHz core clock.
- Stick scale in `RemoteControlSet()` of `robot_cmd.c`: `vx` and `vy` are 10 times the stick value. Rotation `rv` is 1 times in the chassis project and 5 times in the other two.
- IMU wiring in `modules/imu/ins_task.c`: BMI088 on `hspi2`, heater PWM on TIM3 channel 4. Change both for another main controller. Angle signs are also set here.
- Motor families: `GOMotorControlInit()` and `HTMotorControlInit()` are commented out in `robot_task.h`, and `StepMotorControl()` in `motor_task.c`. Enable the ones your robot uses. Motor IDs for the wheels and claw are in files not shown.

## Worth reusing

- `modules/imu/ins_task.c`: BMI088 attitude with EKF, gravity removal and heater PID. Needs `QuaternionEKF`, `BMI088driver`, `controller.h`, the DWT timer and CMSIS-DSP; remove `VisionSetAltitude()`.
- `bsp/bsp_tools.c`: `CreateCallbackTask()` moves slow interrupt callbacks into their own tasks, up to 32. Each callback also runs once at startup. Needs CMSIS-RTOS v1 and `bsp_log`.
- `modules/referee/referee_task.c`: operator screen that sends only changed fields. Needs `rm_referee`, `referee_UI` and the mode enums in `robot_def.h`.
- `modules/buffer/`: delay buffer for matching IMU angles to late vision data, used through `BUFRegister()` and `BUFUpdata()`. Its source was not shown, so check its dependencies.
- `application/robot_task.h`: task setup that logs an error when a loop runs over its time limit. Needs `bsp_dwt` and `bsp_log`; replace the calls to this project's IMU, motor, daemon and screen modules.

## Watch out

- `EmergencyHandler()` has an empty body in all three `robot_cmd.c` files. Only the chassis project can still command `CHASSIS_ZERO_FORCE`, with the left switch. Check what `modules/daemon/` and the motor drivers do on signal loss before powering motors.
- In the receiver and `send_3` projects, left switch up calls `MouseKeySet()`, whose body is commented out. Commands are not updated or cleared, so the last stick values keep being sent.
- Message formats differ: `Chassis_Ctrl_Cmd_s` has different fields in each project, and only the chassis project has `CHASSIS_FORCE`, which shifts later mode numbers. Do not send these structs between boards unchanged.
- The README describes a gimbal board plus chassis board pair, but no project here is set to `CHASSIS_BOARD`. The board link used on the real robot is not visible in the source shown.
- Chassis-follow angle is not computed: with `YAW_ECD_GREATER_THAN_4096` at 1, the active branch of `CalcOffsetAngle()` is all comments. At 0, the receiver and `send_3` projects fail to compile (no `offset_angle`).
- Vision is received but not used in `robot_cmd.c`: aiming code is commented out and the delayed angles go nowhere. The delays are 10 and 20 cycles, about 50 and 100 ms at the 5 ms loop.
- `INS_Init()` retries forever if the BMI088 does not answer. `instask` calls it at above-normal priority, so a missing or bad IMU can keep the normal-priority tasks, including motor and robot control, from running.
- The README says all three builds produce `Basic_Framework_MC02` files, so it is easy to flash the wrong board. It points to `gongcheng_new_chassis/LICENSE` for terms; that file was not shown, so read it before reuse.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
