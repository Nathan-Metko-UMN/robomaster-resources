# Code tour: nyush_rm_control: infantry, hero and sentry firmware, NYUSH Robotics Club, 2026

<!-- source: https://github.com/AlanZhu2006/nyush_rm_control -->
<!-- section: embedded/robot-code -->
<!-- about: STM32F407 FreeRTOS firmware for infantry, hero and sentry from NYU Shanghai, with a two-module swerve sentry chassis, USB velocity input and English setup guides. -->

FreeRTOS C firmware that runs chassis, gimbal and shooter from one STM32F407 Type C board. The robot (infantry, hero or sentry) is picked at compile time. It builds on Hunan University's basic_framework. Infantry and sentry have real calibration values; the hero file is unfinished. Power and barrel heat limits are missing.

[Repository](https://github.com/AlanZhu2006/nyush_rm_control) · NYUSH Robotics (New York University Shanghai) · 2026 · license: MIT · commit `98c43cd` of 2026-02-25

## How it runs

1. Build: a `ROBOT_TYPE_infantry`, `ROBOT_TYPE_hero` or `ROBOT_TYPE_sentry` macro makes `application/robot_config_select.h` include one file from `application/robot_configs/`. `application/robot_def.h` rejects conflicting board or chassis types.
2. Start-up: `Src/main.c` sets up the peripherals and calls `RobotInit()` in `application/robot.c`. With interrupts off, it starts the BSP, LED, cmd, gimbal, shoot and chassis apps, then creates the tasks.
3. Tasks: `application/robot_task.h` starts five threads: IMU and motor (1 ms delay each), daemon with buzzer and LED (10 ms), robot (5 ms, about 200 Hz) and referee UI.
4. Attitude: `INS_Task()` in `modules/imu/ins_task.c` reads the BMI088, runs the quaternion EKF and holds the IMU at 40 C. The IMU thread passes the angles to `VisionSetAltitude()`.
5. Commands: `RobotCMDTask()` in `application/cmd/robot_cmd.c` reads the remote. Left switch up means mouse and keyboard; middle adds vision yaw and pitch offsets. Right switch down spins the chassis; middle turns the gimbal at 60 deg/s.
6. Sentry navigation: `modules/radar_comm/radar_comm.c` parses 19-byte USB frames with vx, vy, wz and yaw. A frame under 1000 ms old replaces the stick chassis command in `robot_cmd.c`. The dial emergency stop is applied after that.
7. Messages: `robot_cmd.c` publishes `chassis_cmd`, `gimbal_cmd` and `shoot_cmd` through `modules/message_center/`, and reads `chassis_feed`, `gimbal_feed` and `shoot_feed`. It calls `VisionSend()` every 10th cycle, about 20 Hz.
8. Gimbal and shooter: `application/gimbal/gimbal.c` closes GM6020 angle and speed loops on IMU data. `application/shoot/shoot.c` sets two M3508 friction wheels and one feeder wheel motor.
9. Chassis: `application/chassis/chassis.c` solves four mecanum wheels. The sentry uses `application/chassis/sentry_controller.c` instead: align two GM6020 steering motors, then steer and drive two M3508 wheels.
10. Output: the apps only set references with `DJIMotorSetRef()`. The motor thread calls `MotorControlTask()` in `modules/motor/motor_task.c`, which runs `DJIMotorControl()` and `LKMotorControl()`. CAN frames go through `bsp/can/bsp_can.c`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/AlanZhu2006/nyush_rm_control/blob/98c43cd4631080d02558118cd972ee982cbe91b5/README.md) | English overview: three layers, data flow, and a detailed sentry section |
| docs/setup-guide.md, docs/flashing-guide.md, docs/can.md | English guides: tool setup, flashing (DFU, OpenOCD, ST-Link, J-Link), GM6020 and C620 CAN protocol |
| [`application/robot_def.h`](https://github.com/AlanZhu2006/nyush_rm_control/blob/98c43cd4631080d02558118cd972ee982cbe91b5/application/robot_def.h) | Shared modes and the command and feedback structs passed between apps |
| [`application/robot_configs/`](https://github.com/AlanZhu2006/nyush_rm_control/tree/98c43cd4631080d02558118cd972ee982cbe91b5/application/robot_configs) | One header per robot: board type, CAN IDs, directions, sizes, encoder zeros, PID gains |
| [`application/robot.c`](https://github.com/AlanZhu2006/nyush_rm_control/blob/98c43cd4631080d02558118cd972ee982cbe91b5/application/robot.c) | `RobotInit()` and `RobotTask()`: which apps run for each board and robot type |
| [`application/robot_task.h`](https://github.com/AlanZhu2006/nyush_rm_control/blob/98c43cd4631080d02558118cd972ee982cbe91b5/application/robot_task.h) | All FreeRTOS threads, their stack sizes and periods |
| [`application/cmd/robot_cmd.c`](https://github.com/AlanZhu2006/nyush_rm_control/blob/98c43cd4631080d02558118cd972ee982cbe91b5/application/cmd/robot_cmd.c) | Remote, keyboard, vision and navigation input turned into commands; emergency stop |
| [`application/gimbal/gimbal.c`](https://github.com/AlanZhu2006/nyush_rm_control/blob/98c43cd4631080d02558118cd972ee982cbe91b5/application/gimbal/gimbal.c) | Yaw and pitch GM6020 control on IMU feedback |
| [`application/shoot/shoot.c`](https://github.com/AlanZhu2006/nyush_rm_control/blob/98c43cd4631080d02558118cd972ee982cbe91b5/application/shoot/shoot.c) | Friction wheels and feeder wheel; stop, single, triple and burst modes |
| [`application/chassis/chassis.c`](https://github.com/AlanZhu2006/nyush_rm_control/blob/98c43cd4631080d02558118cd972ee982cbe91b5/application/chassis/chassis.c) | Mecanum chassis for infantry and hero; starts referee system UI and supercapacitor |
| [`application/chassis/sentry_controller.c`](https://github.com/AlanZhu2006/nyush_rm_control/blob/98c43cd4631080d02558118cd972ee982cbe91b5/application/chassis/sentry_controller.c) | Sentry chassis with two swerve modules: alignment, translation, spinning (partly cut in the source read) |
| [`application/chassis/steering.c`](https://github.com/AlanZhu2006/nyush_rm_control/blob/98c43cd4631080d02558118cd972ee982cbe91b5/application/chassis/steering.c) | `SteeringCalculate()`: steering angle and shortest path, per the README (source not read) |
| [`modules/motor/`](https://github.com/AlanZhu2006/nyush_rm_control/tree/98c43cd4631080d02558118cd972ee982cbe91b5/modules/motor) | Shared motor types in `motor_def.h`; DJI, DM, HT, LK, servo and stepper drivers (driver sources not read) |
| [`modules/radar_comm/`](https://github.com/AlanZhu2006/nyush_rm_control/tree/98c43cd4631080d02558118cd972ee982cbe91b5/modules/radar_comm) | USB velocity and yaw frames from the onboard computer to the sentry |
| [`modules/master_machine/`](https://github.com/AlanZhu2006/nyush_rm_control/tree/98c43cd4631080d02558118cd972ee982cbe91b5/modules/master_machine) | Vision link and `seasky_protocol.c` frame packing (`master_process.c` not read) |
| [`modules/referee/`](https://github.com/AlanZhu2006/nyush_rm_control/tree/98c43cd4631080d02558118cd972ee982cbe91b5/modules/referee) | Referee system parser, CRC tables and operator UI drawing |

## To run it on your robot

- CAN: set buses and motor IDs in `application/robot_configs/robot_<type>.h`. Infantry has wheels 1, 2, 4, 3 and yaw 6 on `hcan1`; pitch 7, feeder 5 and friction 6 and 8 on `hcan2`. A duplicate receive ID hangs start-up in `CANRegister()`.
- Encoder zeros: measure `YAW_CHASSIS_ALIGN_ECD` again. The two branches in `CalcOffsetAngle()` look swapped: flag `YAW_ECD_GREATER_THAN_4096` 0 wraps correctly only for zeros above 4096. This matters if you enable chassis follow mode.
- Sentry wheel zeros: set `STEER_MOTOR_A_INIT_ANGLE` (1084) and `STEER_MOTOR_B_INIT_ANGLE` (6530) with both wheels forward. The log prints both encoder values every 500 ms during alignment. Add 4096 if one wheel drives backward.
- Sentry drive IDs: `sentry_controller.c` uses `CHASSIS_MOTOR_LB_ID` (4) and `CHASSIS_MOTOR_RB_ID` (3), although its comments and the README describe left-front and right-rear. Check your wiring against the code.
- Directions and limits: set the `*_REVERSE` flags, `GYRO2GIMBAL_DIR_*` and `PITCH_MIN_ANGLE`/`PITCH_MAX_ANGLE` (IMU degrees) in the robot header. Infantry allows -20 to 10, sentry -36 to 15.
- Hero: `robot_hero.h` has pitch limits and all shooter gains at 0, so it cannot aim in pitch or shoot. Sentry: shooter current-loop gains are 0, but `shoot.c` enables that loop, so output may be zero. The feeder is fixed as `M2006`; the hero uses `M3508`.
- Chassis size: `chassis.c` uses `WHEEL_BASE`, `TRACK_WIDTH` (350 and 300 mm) and the gimbal offsets. Its wheel formula never uses `RADIUS_WHEEL` or `REDUCTION_RATIO_WHEEL`, so changing those does not rescale speed there.
- Serial ports: the remote is on `huart3` and vision is given `huart1` in `robot_cmd.c`; the referee system is on `huart6` in the chassis files. All three robot headers select `VISION_USE_VCP`, vision over USB.

## Worth reusing

- `modules/algorithm/QuaternionEKF.c` with `kalman_filter.c`: attitude filter with gyro bias estimate and chi-square test. Needs CMSIS-DSP `arm_math.h` and malloc.
- `modules/radar_comm/`: small velocity frame parser with sync bytes, CRC8 and 1 s timeout. Needs only `HAL_GetTick()` and a USB receive callback.
- `modules/can_comm/`: sends structs larger than 8 bytes over CAN with header, tail and CRC8, up to 60 bytes. Needs `bsp_can`, `daemon`, `crc8`, `bsp_dwt` and `bsp_log`.
- `bsp/can/bsp_can.c`: registers up to 16 devices with filters and a callback for each receive ID. Needs STM32 HAL, `bsp_dwt` and `bsp_log`.
- `modules/referee/referee_UI.c`: draws lines, shapes, numbers and text on the operator screen. Needs `rm_referee`, `referee_protocol.h` and `crc_ref.c`.
- `modules/master_machine/seasky_protocol.c`: packs and checks float frames for a vision link. Needs only the `crc8` and `crc16` files.

## Watch out

- No limits: `LimitChassisOutput()` and `SentryLimitChassisOutput()` apply no power limit, and `shoot.c` ignores barrel heat. `chassis_feed` is never filled, so enemy color and muzzle speed sent to vision stay 0.
- The shooter is off at boot. `robot_cmd.c` sets `SHOOT_ON` only when an emergency stop is released, so push the dial down, then up. In remote mode that same upward push starts the friction wheels, and below -500 it fires in bursts.
- The sentry ignores the emergency stop during steering alignment. `SentrySteerAlign()` runs before the stop check and turns both steering motors for up to 5 s after power-up.
- Infantry and hero may barely drive by remote. `robot_cmd.c` scales the sticks to -1..1, and `chassis.c` passes that to the motors with no gain. `CHASSIS_RC_MOVE_RATIO_X` and `_Y` are not used in either file.
- The operator UI shows false data. `UITask()` in `modules/referee/referee_task.c` still calls `RobotModeTest()`, which cycles made-up chassis, gimbal, shooter and power values.
- Single and triple shot repeat: the dead-time check in `shoot.c` is commented out, so the feeder wheel target moves on every cycle. Burst speed divides by a fixed 8, not `NUM_PER_CIRCLE` (10). Friction speed is 30000 at every setting.
- Keyboard mode never sets the chassis or gimbal mode. After an emergency stop is released with the left switch up, both stay without power until the left switch leaves the up position.
- `robot_cmd.c` has no lost-remote check; `remote_control.c` was not read, so test it. After USB loss the sentry keeps its navigation command for up to 1 s. With the left switch up, the last `wz` is never cleared, so it keeps turning.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
