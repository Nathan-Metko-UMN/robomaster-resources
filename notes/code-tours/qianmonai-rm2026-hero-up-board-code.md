# Code tour: RM2026 hero gimbal board firmware for DM-MC02, Fuzhou Wetland (Fuzhou University)

<!-- source: https://github.com/QianmoNai/RM2026_hero_up_board_code -->
<!-- section: embedded/robot-code -->
<!-- about: STM32H723 FreeRTOS firmware for a 2026 hero gimbal board: dual-yaw Damiao gimbal, M3508 friction wheels, video link remote, USB vision and a CAN link to the chassis board. -->

FreeRTOS firmware in C for the upper (gimbal) board of a hero, on an STM32H723 DM-MC02 board. It reads the remotes and vision, drives the dual-yaw gimbal and shooter, and sends chassis commands over CAN. The gimbal path is complete, with debug overrides left in; working chassis board code is not included.

[Repository](https://github.com/QianmoNai/RM2026_hero_up_board_code) · FZSD (Fuzhou University) · 2026 · license: MIT · commit `9677360` of 2026-12-05 · [README notes](../repos/qianmonai-rm2026-hero-up-board-code.md)

## How it runs

1. `Core/Src/main.c` sets up peripherals, drives `POWER_5V` (PC15) high, registers Damiao feedback IDs 0x15, 0x16, 0x17 (FDCAN1) and 0x18 (FDCAN2) and the XRobot IMU receiver (FDCAN3), then calls `RobotInit()`.
2. `application/robot.c`: `RobotInit()` disables interrupts, then runs `BSPInit`, `RobotCMDInit`, `GimbalInit`, `ShootInit` and `OSTaskInit`. `GIMBAL_BOARD` in `robot_def.h` selects this path.
3. `application/robot_task.h` creates the tasks: INS and motor (1 ms delay), daemon (10 ms), robot (4 ms) and a UI task that does nothing. It also calls `DMMotorControlInit()` for the Damiao motors.
4. `application/cmd/robot_cmd.c`: `RobotCMDTask()` reads the video link remote (USART1), the DR16 type remote (UART5), vision (USB virtual COM) and lower board data (FDCAN2, receive ID 0x05).
5. `robot_cmd.c`: `RemoteControlSet()` or `MouseKeySet()` builds chassis, gimbal and shoot commands. With auto-aim on (left switch middle, `image_flag` or right mouse button), `tracking == 1` and errors within 45 degrees, vision angles set the gimbal target.
6. `robot_cmd.c` publishes `gimbal_cmd` and `shoot_cmd` through the message center, sends `Chassis_Ctrl_Cmd_s` to the lower board with `CANCommSend` (FDCAN2, ID 0x06), and calls `VisionSend()`.
7. `application/gimbal/gimbal.c`: `GimbalTask()` adds the stored IMU zero to the command and sets `dmmotor_yaw1` and `dmmotor_pitch` references in degrees. It sets none for yaw2. It publishes yaw2 minus yaw1 position (rad) on `gimbal_feed`.
8. `application/shoot/shoot.c`: `ShootTask()` sets both friction wheels to 26700 deg/s. While `LOAD_1_BULLET` is held, the feeder wheel steps 2.0944 rad (120 degrees) about once a second if both wheels exceed 10000 deg/s and `HeatLimit()` returns 1.
9. `modules/motor/motor_task.c` calls `DJIMotorControl()` in `dji_motor.c`, which runs the speed and current PIDs and sends grouped CAN frames. Damiao output is in `modules/motor/DMmotor/dmmotor.c`, which was not shown for this tour.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/QianmoNai/RM2026_hero_up_board_code/blob/9677360d3cbe7029d273838305767df26d4fcbe0/README.md) | English board notes: tasks, links, motor and CAN ID table, switch logic, build command |
| [`application/robot_def.h`](https://github.com/QianmoNai/RM2026_hero_up_board_code/blob/9677360d3cbe7029d273838305767df26d4fcbe0/application/robot_def.h) | Board and robot selection macros, mechanical constants, mode enums, and all command and feedback structs |
| [`application/robot.c`](https://github.com/QianmoNai/RM2026_hero_up_board_code/blob/9677360d3cbe7029d273838305767df26d4fcbe0/application/robot.c) | `RobotInit()` and `RobotTask()`: which apps run for which board macro |
| [`application/robot_task.h`](https://github.com/QianmoNai/RM2026_hero_up_board_code/blob/9677360d3cbe7029d273838305767df26d4fcbe0/application/robot_task.h) | FreeRTOS task creation, stack sizes, priorities and periods |
| [`Core/Src/main.c`](https://github.com/QianmoNai/RM2026_hero_up_board_code/blob/9677360d3cbe7029d273838305767df26d4fcbe0/Core/Src/main.c) | Peripheral start-up, plus hand-written Damiao feedback decoding in `dm_motor_fbdata()` |
| [`application/cmd/robot_cmd.c`](https://github.com/QianmoNai/RM2026_hero_up_board_code/blob/9677360d3cbe7029d273838305767df26d4fcbe0/application/cmd/robot_cmd.c) | Command center: remotes, keyboard, vision takeover, lower board link, stop logic, `HeatLimit()` |
| [`application/gimbal/gimbal.c`](https://github.com/QianmoNai/RM2026_hero_up_board_code/blob/9677360d3cbe7029d273838305767df26d4fcbe0/application/gimbal/gimbal.c) | Pitch, yaw1 and yaw2 motor configuration, PID gains, gimbal modes, IMU zero handling |
| [`application/shoot/shoot.c`](https://github.com/QianmoNai/RM2026_hero_up_board_code/blob/9677360d3cbe7029d273838305767df26d4fcbe0/application/shoot/shoot.c) | Friction wheel and feeder wheel configuration, single-shot timing, jam step-back |
| [`modules/motor/DMmotor/`](https://github.com/QianmoNai/RM2026_hero_up_board_code/tree/9677360d3cbe7029d273838305767df26d4fcbe0/modules/motor/DMmotor) | Damiao motor driver; holds the real gimbal control loops (not shown for this tour) |
| [`modules/motor/DJImotor/dji_motor.c`](https://github.com/QianmoNai/RM2026_hero_up_board_code/blob/9677360d3cbe7029d273838305767df26d4fcbe0/modules/motor/DJImotor/dji_motor.c) | DJI ESC driver: CAN grouping, feedback decoding, cascaded PID |
| [`modules/imu/`](https://github.com/QianmoNai/RM2026_hero_up_board_code/tree/9677360d3cbe7029d273838305767df26d4fcbe0/modules/imu) | `xrobot_imu_driver.c` (external IMU used for aiming) and `ins_task.c` (onboard BMI088 with EKF) |
| [`modules/remote/transfer_image.c`](https://github.com/QianmoNai/RM2026_hero_up_board_code/blob/9677360d3cbe7029d273838305767df26d4fcbe0/modules/remote/transfer_image.c) | 2026 video link remote receiver; per the README, 21-byte frames starting 0xA9 0x53 |
| [`modules/master_machine/`](https://github.com/QianmoNai/RM2026_hero_up_board_code/tree/9677360d3cbe7029d273838305767df26d4fcbe0/modules/master_machine) | Vision link: `master_process.c` and the Hunan University `seasky_protocol.c` framing |
| [`modules/can_comm/can_comm.c`](https://github.com/QianmoNai/RM2026_hero_up_board_code/blob/9677360d3cbe7029d273838305767df26d4fcbe0/modules/can_comm/can_comm.c) | Board-to-board link that splits a struct over several CAN frames with CRC8 |
| [`bsp/can/bsp_can.c`](https://github.com/QianmoNai/RM2026_hero_up_board_code/blob/9677360d3cbe7029d273838305767df26d4fcbe0/bsp/can/bsp_can.c) | FDCAN registration, filters, transmit and receive callbacks for the three buses |
| [`application/chassis/chassis.c`](https://github.com/QianmoNai/RM2026_hero_up_board_code/blob/9677360d3cbe7029d273838305767df26d4fcbe0/application/chassis/chassis.c) | Older four-wheel mecanum chassis app; not run by this build |

## To run it on your robot

- Board and robot type: set `GIMBAL_BOARD` and `ROBOT_HERO` in `application/robot_def.h`. Only one board macro may be defined, or the build stops with an error.
- Damiao motors: bus and IDs are in `gimbal.c` (pitch 6, yaw1 7, yaw2 8) and `shoot.c` (feeder wheel 5). The feedback IDs that `main.c` listens on (0x15 to 0x18) must match the IDs set in the motors.
- Damiao feedback scaling: `dm_motor_fbdata()` in `main.c` uses 12.5 rad, 30 rad/s and 10 for torque for every motor, including the DM8006. Match these to the limits set in each motor.
- Gains: gimbal PIDs are in `GimbalInit()`, friction wheel and feeder wheel PIDs in `ShootInit()`. Retune them for your inertia and motors.
- Pitch travel: manual limits are motor positions -0.55 to 0 rad, typed directly into `RemoteControlSet()` and `MouseKeySet()` in `robot_cmd.c`. The shown code does not use `PITCH_MAX_ANGLE` or `PITCH_MIN_ANGLE`.
- IMU frame: gimbal pitch is read from `imu_data.eulr.roll`, and vision pitch carries a 180 degree offset. Change this in `robot_cmd.c` and `gimbal.c` if your IMU is mounted another way.
- Chassis follow: `CalcOffsetAngle()` uses yaw2 minus yaw1 position with no alignment constant, so the motor zero positions must match chassis forward. `YAW_CHASSIS_ALIGN_ECD` is not used in this setting.
- Shooter: set the 26700 deg/s wheel speed, the 2.0944 rad step and the 250-cycle interval in `ShootTask()`. The feeder wheel constants in `robot_def.h` are not used by `shoot.c`.

## Worth reusing

- `bsp/can/bsp_can.c`: FDCAN (H7) register, send and callback layer. Needs the STM32 HAL, `bsp_dwt`, `bsp_log`; drop its `dm_imu.h` include. The bxCAN option needs a fix: `CANSetDLC()` uses an FDCAN-only field.
- `modules/can_comm/`: sends a packed struct of up to 60 bytes between boards with header, length, CRC8 and tail. Needs `bsp_can`, `daemon` and `crc8`.
- `modules/algorithm/QuaternionEKF.c` with `kalman_filter.c`: attitude filter with gyro bias estimate and chi-square test. Needs CMSIS-DSP.
- `modules/motor/DJImotor/dji_motor.c`: M3508, M2006 and GM6020 driver for three FDCAN buses. Needs `bsp_can`, `controller`, `daemon` and `bsp_dwt`.
- `modules/referee/referee_UI.c`: functions that draw lines, circles, text and numbers on the operator screen. Needs `crc_ref`, `referee_protocol.h` and `RefereeSend`.

## Watch out

- Vision can command pitch past the manual limits: the takeover code in `robot_cmd.c` checks only the 45 degree error, and `gimbal.c` does not clamp the target. Check `dmmotor.c` for a limit before testing.
- Muzzle speed selection has no effect: `ShootTask()` overwrites every case with 26700 deg/s. The source comment calls it a debug-stage override.
- `HeatLimit()` has a fixed limit of 200 and 100 per shot, and only acts when `game_progress == 4`. The field named `rest_heat` is treated as current heat, not remaining heat.
- Damiao receive IDs look inconsistent: `gimbal.c` and `shoot.c` use decimal 15 to 18 (0x0F to 0x12), while `main.c` registers hex 0x15 to 0x18 and fills the measurements from those. How `DMMotorInit()` uses the decimal IDs was not shown.
- `outer_loop_type` no longer means the outer loop for Damiao motors. A comment in `motor_def.h` says it now flags yaw1 and feedforward. `motor_type` holds `set_zero` or `no_set_zero` for them.
- Do not expect `chassis.c` to work as the lower board: referee setup is commented out but `referee_data` is still read, and its link uses FDCAN1 IDs 0x311/0x312, not this board's FDCAN2 0x06/0x05.
- Start-up can hang: `INS_Init()` loops silently until the BMI088 answers, and `CANRegister()` loops forever, logging an error, on a duplicate ID or more than 16 devices. `RobotInit()` runs with interrupts disabled.
- Part of `robot_cmd.c` was cut from the text used here, including `EmergencyHandler()` and the start of `RobotCMDTask()`. Read the stop logic there yourself before powering the shooter.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
