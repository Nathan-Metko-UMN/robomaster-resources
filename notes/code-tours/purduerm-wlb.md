# Code tour: Purdue wlb: wheel-legged balancing infantry firmware, BoilerBots, season 2025

<!-- source: https://github.com/PurdueRM/wlb -->
<!-- section: embedded/balance-control -->
<!-- about: C firmware for Purdue's wheel-legged balancing infantry: LQR balance, five-bar leg control, gimbal, shooter, referee system and a two-board CAN link. -->

C firmware (FreeRTOS, STM32F4 HAL) for a two-wheeled balancing infantry with five-bar parallel legs. One code base builds for two boards: a master that runs the robot and a second board that sends chassis IMU data over CAN. Chassis, gimbal and shooter are coded; the auto-aim send task and chassis power limiting are commented out.

[Repository](https://github.com/PurdueRM/wlb) · BoilerBots (Purdue University) · 2025 · license: Apache-2.0 · commit `2065f52` of 2025-12-10

## How it runs

1. Start-up: `Robot_Init()` in `src/app/src/robot.c` starts CAN and the board link. With `MASTER` defined it also sets up chassis, gimbal, shooter, remote (`huart3`), referee system (`huart1`) and Jetson (`huart6`). Both boards call `Robot_Tasks_Start()`.
2. Tasks: `src/app/inc/robot_tasks.h` creates the threads. Robot control runs every 2 ms, board link 1 ms, daemon 10 ms, debug 10 ms, UI 100 ms. The motor task loops with no delay.
3. Attitude: `src/devices/src/imu_task.c` reads the BMI088 by SPI DMA and runs both the Mahony filter (`g_imu.rad`) and Madgwick Fusion (`g_imu.rad_fusion`). `imu_ready_flag` is set after 3000 cycles, about 3 s.
4. Board link: in `src/app/src/board_comm_task.c` the second board sends pitch, pitch rate, forward acceleration and yaw as floats in two CAN frames, 0x050 and 0x051. The master stores them in `g_board_comm_package`.
5. Operator input: `Robot_Cmd_Loop()` in `src/app/src/robot.c` turns sticks, switches, mouse and keys into `g_robot_state` and `g_launch_target`. The robot stays off until the right switch is down, the IMU is ready and both link frames have arrived.
6. Leg state: `_wheel_leg_estimation()` in `src/app/src/chassis_task.c` turns hip encoder counts into angles, calls `Leg_ForwardKinematics()` in `src/algo/src/five_bar_leg.c`, and fuses wheel speed with acceleration in a 2-state Kalman filter.
7. Balance: after `_leg_length_controller()` handles leg height, `LQR_Output()` in `src/algo/src/wlb_lqr_controller.c` computes wheel torque `T_A` and leg torque `T_B` per leg from 6 states. Each of the 12 gains is a cubic polynomial of leg length.
8. Leg torque: `Leg_VMC()` in `src/algo/src/five_bar_leg.c` maps virtual leg force and torque to the two hip motors. `Chassis_Ctrl_Loop()` in `src/app/src/chassis_task.c` then queues hip and wheel torques, or disables the chassis.
9. Gimbal and shooter: `src/app/src/gimbal_task.c` sets yaw and pitch targets with IMU feedback. `src/app/src/launch_task.c` runs the friction wheels and steps the feeder wheel 1/6 turn per projectile, limited by a local barrel heat count.
10. Output: `Motor_Task_Loop()` in `src/app/src/motor_task.c` calls `DJI_Motor_Send()`, which also computes the DJI motor PIDs, then `MF_Motor_Send()` and `DM_Motor_Send()`. All use `CAN_Transmit()` in `src/bsp/src/bsp_can.c`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/PurdueRM/wlb/blob/2065f524f094bcc91c6ea1c93b323ee5cb3ef087/README.md) | Tool install for Linux, Windows and macOS, build and debug steps in VS Code. No control theory or wiring description. |
| [`src/app/inc/robot_param.h`](https://github.com/PurdueRM/wlb/blob/2065f524f094bcc91c6ea1c93b323ee5cb3ef087/src/app/inc/robot_param.h) | `MASTER` board switch, `DEBUG`, leg link lengths, wheel radius, half wheel distance. |
| [`src/app/src/robot.c`](https://github.com/PurdueRM/wlb/blob/2065f524f094bcc91c6ea1c93b323ee5cb3ef087/src/app/src/robot.c) | Start-up, 2 ms control loop, all remote and keyboard mapping, start interlock, leg height presets. |
| [`src/app/inc/robot_tasks.h`](https://github.com/PurdueRM/wlb/blob/2065f524f094bcc91c6ea1c93b323ee5cb3ef087/src/app/inc/robot_tasks.h) | FreeRTOS threads with priorities, stack sizes and periods. The function bodies are in this header. |
| [`src/app/src/chassis_task.c`](https://github.com/PurdueRM/wlb/blob/2065f524f094bcc91c6ea1c93b323ee5cb3ef087/src/app/src/chassis_task.c) | Main balancing file: motor setup, encoder calibration, state estimation, gimbal following, spinning, torque output. |
| [`src/algo/src/five_bar_leg.c`](https://github.com/PurdueRM/wlb/blob/2065f524f094bcc91c6ea1c93b323ee5cb3ef087/src/algo/src/five_bar_leg.c) | Five-bar leg forward and inverse kinematics, and `Leg_VMC()` from virtual force to hip torque. |
| [`src/algo/src/wlb_lqr_controller.c`](https://github.com/PurdueRM/wlb/blob/2065f524f094bcc91c6ea1c93b323ee5cb3ef087/src/algo/src/wlb_lqr_controller.c) | LQR gain table `lqr_poly_fit_param[12][4]` and control law, with older tables in comments. `LQR11` to `LQR26` are not used. `wheel_legged_locomotion.c` beside it is only a stub. |
| [`src/algo/src/kalman_filter.c`](https://github.com/PurdueRM/wlb/blob/2065f524f094bcc91c6ea1c93b323ee5cb3ef087/src/algo/src/kalman_filter.c) | General matrix Kalman filter by Wang Hongxi on CMSIS-DSP, with an example in the header comment. |
| [`src/app/src/board_comm_task.c`](https://github.com/PurdueRM/wlb/blob/2065f524f094bcc91c6ea1c93b323ee5cb3ef087/src/app/src/board_comm_task.c) | CAN link between the two boards: IDs, buses and which IMU axes are sent. |
| [`src/app/src/gimbal_task.c`](https://github.com/PurdueRM/wlb/blob/2065f524f094bcc91c6ea1c93b323ee5cb3ef087/src/app/src/gimbal_task.c) | Yaw and pitch GM6020 setup, with separate gains for auto-aim and manual mode. |
| [`src/app/src/launch_task.c`](https://github.com/PurdueRM/wlb/blob/2065f524f094bcc91c6ea1c93b323ee5cb3ef087/src/app/src/launch_task.c) | Friction wheel and feeder wheel control with barrel heat limit. |
| [`src/devices/src/`](https://github.com/PurdueRM/wlb/tree/2065f524f094bcc91c6ea1c93b323ee5cb3ef087/src/devices/src) | Drivers for DJI, MF/MG and DM motors, BMI088, referee system, remote, buzzer and Jetson. |
| [`src/devices/src/referee_system.c`](https://github.com/PurdueRM/wlb/blob/2065f524f094bcc91c6ea1c93b323ee5cb3ef087/src/devices/src/referee_system.c) | Parses referee frames by command ID with CRC16, and fills default limits when offline. |
| [`src/bsp/src/`](https://github.com/PurdueRM/wlb/tree/2065f524f094bcc91c6ea1c93b323ee5cb3ef087/src/bsp/src) | CAN registration and receive dispatch, UART, SPI, PWM, CRC, delay and the timeout daemon. |
| [`src/ui/src/`](https://github.com/PurdueRM/wlb/tree/2065f524f094bcc91c6ea1c93b323ee5cb3ef087/src/ui/src) | Operator screen graphics generated with RM UI Designer. `src/app/src/ui_task.c` updates them. |
| [`doc/motor.md`](https://github.com/PurdueRM/wlb/blob/2065f524f094bcc91c6ea1c93b323ee5cb3ef087/doc/motor.md) | Motor document. Its content was not visible for this tour. |

## To run it on your robot

- `src/app/inc/robot_param.h`: build and flash twice. Keep `#define MASTER` for the main board and remove it for the chassis IMU board.
- `src/app/inc/robot_param.h`: set `THIGH_LENGTH` 0.15 m, `CALF_LENGTH` 0.27 m, `HALF_THIGH_DISTANCE` 0.075 m, `FOOT_WHEEL_RADIUS` 0.06 m and `HALF_WHEEL_DISTANCE` 0.20705 m to your robot.
- `src/app/src/chassis_task.c`: measure your own hip encoder counts for `UP_1` to `UP_4` and `DOWN_1` to `DOWN_4`, and the matching angles (-48 and 87 degrees). Wrong values give wrong leg angles.
- `src/app/src/chassis_task.c`: on CAN1, hip motors are 0x141 left front, 0x142 left back, 0x143 right back, 0x144 right front; wheels are 0x147 left, 0x148 right. Torque constants (2.9 for MG8016, 0.32 for MF9025) are in `src/devices/inc/mf_motor.h`.
- `src/algo/src/wlb_lqr_controller.c`: recompute `lqr_poly_fit_param` for your masses, inertias and leg lengths. The active table is noted as Q=diag([0.1 0.1 100 1600 5000 1]), R=[100 0;0 5]. No script that generates it is in the file tree.
- `src/app/src/gimbal_task.c`: yaw is GM6020 ID 6, offset 870; pitch is ID 7, offset 6170; both on CAN1. Tune gains in `Gimbal_Ctrl_Loop()`, which overwrites most values from `Gimbal_Task_Init()`. Pitch is limited to +/-0.4 rad in `src/app/src/robot.c`.
- `src/app/src/launch_task.c`: friction wheels are M3508 IDs 7 and 8, feeder wheel is M2006 ID 6, all on CAN2. Set `FEED_HOLE_NUM` (6) and the friction wheel speed (`FLYWHEEL_VELOCITY_30`) in `src/app/inc/launch_task.h`.
- `src/app/src/board_comm_task.c`: the link uses CAN2 on the master and CAN1 on the second board. Pitch is taken from IMU roll, pitch rate from gyro axis 0 and acceleration from axis 1, so change these if the board is mounted differently.

## Worth reusing

- `src/algo/src/kalman_filter.c`: general Kalman filter that can resize H, R and K when a sensor has no new data. Needs CMSIS-DSP and heap memory.
- `src/devices/src/mf_motor.c`: MF/MG motor driver with torque, speed and position commands and a 4-motor torque broadcast. Needs `bsp_can` and `user_math`; remove its includes of `chassis_task.h` and `bsp_daemon.h`.
- `src/devices/src/dji_motor.c`: GM6020, M3508 and M2006 driver with automatic CAN frame grouping and optional external feedback such as an IMU. Needs `bsp_can`, `pid` and `user_math`.
- `src/bsp/src/bsp_can.c`: registers a device with a receive callback per CAN ID, up to 12 per bus. Needs STM32 HAL and handles `hcan1` and `hcan2`.
- `src/devices/src/referee_system.c`: referee frame parser with CRC16 check and offline defaults. Needs `bsp_uart`, `bsp_crc` and `bsp_daemon`.
- `src/algo/src/five_bar_leg.c`: five-bar leg kinematics. Needs CMSIS-DSP and the sizes in `robot_param.h`. Check the `Leg_VMC()` formula first (see the warnings).

## Watch out

- Wheel torque limit does not work: `_foot_motor_torq_ctrl()` in `chassis_task.c` converts to integers first, then clamps the unused floats. `FOOT_MOTOR_MAX_TORQ` (2.4) has no effect there; only the +/-2048 count clamp in `MF_Motor_TorqueCtrl()` follows.
- Check hip torque scaling: `_hip_motor_torq_ctrl()` uses 2048 counts = 16.5 A for the MG8016, but the comment in `mf_motor.h` says 2048 is 33 A for MG motors. If the comment is right, hip torque is twice the requested value.
- No timeout on the board link in `board_comm_task.c`: the two `established` flags are set once and never cleared there. If the IMU board stops, the master keeps balancing on the last pitch value.
- In `mf_motor.c` the line that clears `can1_broadcast_sending_flag` is commented out, so the last hip torque frame is resent on every motor task pass. `CAN_Transmit()` waits with no timeout for a free mailbox, so a dead bus can block that task.
- `Leg_VMC()` computes `j12` and `j22` as `.../leg->length*arm_sin_f32(phi3-phi2)`. In C this multiplies by the sine; the usual five-bar formula divides by it. Check this before reuse or retuning.
- Time steps disagree: the control loop is 2 ms, the velocity Kalman matrix in `chassis_task.c` uses 0.003 s and its comment says 0.001 s. DJI motor PIDs run in a task with no fixed period, so their rate depends on CPU and CAN load.
- Auto-aim is not ready: the Jetson send task is commented out because it caused hard faults, and aiming angles are used only under `#ifdef ORIN`, which is not defined in the source shown. Right switch up also raises the legs toward 0.35 m.
- Chassis power limiting in `robot.c` and the chassis power-loss detection in `chassis_task.c` are commented out. The feeder wheel gets no new targets unless the referee system is online, so bench firing needs a change in `launch_task.c`.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
