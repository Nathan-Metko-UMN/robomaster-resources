# Code tour: RCS 2026 drone gimbal and shooter firmware, Xiamen University

<!-- source: https://github.com/HeSui1/RCS_2026_Drone_Control -->
<!-- section: embedded/dart-drone-control -->
<!-- about: STM32H723 (DM-MC02) FreeRTOS firmware for a drone's gimbal and shooter, with auto-aim input, VT03 remote control and referee UI, by RCS of Xiamen University, 2026. -->

C firmware for a drone's two-axis gimbal and shooter on one DM-MC02 board (STM32H723VGT6), using HAL and FreeRTOS. Gimbal, shooter, auto-aim input and referee UI are implemented, and the README says it ran at regionals. Chassis code is an empty template.

[Repository](https://github.com/HeSui1/RCS_2026_Drone_Control) · RCS (Xiamen University) · 2026 · license: MIT · commit `2e40a8b` of 2026-12-13 · [README notes](../repos/hesui1-rcs-2026-drone-control.md)

## How it runs

1. `Core/Src/main.c`: sets MPU, caches, a 320 MHz core clock and peripherals, then calls `RobotInit()` (`GimbalInit()`, `ShootInit()`), `MCU_Init()`, `MX_FREERTOS_Init()` and `osKernelStart()`. The README says tasks are created in `Core/Src/freertos.c`.
2. `USER/Application/Task/Src/INS_Task.c`: every 1 ms reads the BMI088 IMU, low-pass filters acceleration and runs `QuaternionEKF_Update()`. `INS_GetOutput()` returns a pointer to the attitude. A PID holds the IMU at 40 C.
3. `USER/Application/Task/Src/Control_Task.c`: every 5 ms reads `gimbal_feed` and `shoot_feed`. VT03 remote switch `mode_sw` 1 or 2 selects `RemoteControlSet()`; 0 selects `MouseKeySet()`.
4. `Control_Task.c`, remote mode: `fn_1` toggles gimbal and shooter, `pause` turns on auto-aim, `mode_sw` 2 spins the friction wheels, `fn_2` cycles single, triple and burst fire. Auto-aim targets come from `vision_rx_data` through `VisionAimTracker_Update()`.
5. `Control_Task.c`: `EmergencyHandler()` sets `ROBOT_STOP` after VT03 has been lost for 1000 ms, which cuts gimbal and shooter output. The task then publishes `shoot_cmd` and `gimbal_cmd` through `message_center`.
6. `USER/Application/Task/Src/Robot_Task.c`: loops with `osDelay(1)`, calling `GimbalTask()` and then `ShootTask()`.
7. `USER/Application/Task/gimbal/gimbal.c`: takes `gimbal_cmd`, converts rad to deg, sets yaw and pitch targets with feedforward, publishes `gimbal_feed`, and sends attitude to the onboard computer with `MiniPC_Transmit_Info()`.
8. `USER/Application/Task/shoot/shoot.c`: takes `shoot_cmd`, moves the feeder wheel by angle steps (a continuous angle ramp in burst and reverse), ramps both friction wheels to 37000 deg/s, and publishes motor currents on `shoot_feed`.
9. `USER/Application/Task/Src/CAN_Task.c`: about every 1 ms runs `DM_Motor_Control()` (`dm_motor.c`) and `DJIMotorControl()` (`dji_motor.c`). These compute the PID loops and send CAN frames through `CANTransmit()` in `bsp_can.c`.
10. `Referee_Task.c`: once the robot ID is known, draws the aiming marks and 7 status texts, then updates one text every 50 ms. The VT03 `G` key forces a redraw. `Detect_Task.c`: checks DR16, VT03, CH010 and UART links about every 1 ms.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/HeSui1/RCS_2026_Drone_Control/blob/2e40a8b968613b51ae2a63b23b203047ddbc360c/README.md) | Layers, task table, message flow and to-do list, in Chinese. The set-up guide is an external Feishu page. |
| [`Core/Src/main.c`](https://github.com/HeSui1/RCS_2026_Drone_Control/blob/2e40a8b968613b51ae2a63b23b203047ddbc360c/Core/Src/main.c) | Start-up order, clock tree and MPU region. |
| [`USER/Application/Task/Inc/robot_def.h`](https://github.com/HeSui1/RCS_2026_Drone_Control/blob/2e40a8b968613b51ae2a63b23b203047ddbc360c/USER/Application/Task/Inc/robot_def.h) | Board role macro (`ONE_BOARD` is active) and `Robot_Status_e`. |
| [`USER/Application/Task/Src/Control_Task.c`](https://github.com/HeSui1/RCS_2026_Drone_Control/blob/2e40a8b968613b51ae2a63b23b203047ddbc360c/USER/Application/Task/Src/Control_Task.c) | Operator input, auto-aim target filter, lost-link stop and command publishing. Its middle part, including `MouseKeySet()`, was cut from the source read for this tour. |
| [`USER/Application/Task/gimbal/`](https://github.com/HeSui1/RCS_2026_Drone_Control/tree/2e40a8b968613b51ae2a63b23b203047ddbc360c/USER/Application/Task/gimbal) | `gimbal.h`: messages and pitch limits. `gimbal.c`: motor set-up, two PID profiles, `GimbalTask()`. `gimbal.md`: notes. |
| [`USER/Application/Task/shoot/`](https://github.com/HeSui1/RCS_2026_Drone_Control/tree/2e40a8b968613b51ae2a63b23b203047ddbc360c/USER/Application/Task/shoot) | `shoot.h`: fire modes, feeder step and ratio. `shoot.c`: friction and feeder motor set-up, `ShootTask()`. `shoot.md`: notes. |
| [`USER/Application/Task/Src/INS_Task.c`](https://github.com/HeSui1/RCS_2026_Drone_Control/blob/2e40a8b968613b51ae2a63b23b203047ddbc360c/USER/Application/Task/Src/INS_Task.c) | Attitude estimation and IMU heater control. Axis mapping is in `Inc/INS_Task.h`. |
| [`USER/Application/Task/Src/CAN_Task.c`](https://github.com/HeSui1/RCS_2026_Drone_Control/blob/2e40a8b968613b51ae2a63b23b203047ddbc360c/USER/Application/Task/Src/CAN_Task.c) | Motor control loop; enables the pitch motor once at start-up. |
| [`USER/Components/Device/Src/dji_motor.c`](https://github.com/HeSui1/RCS_2026_Drone_Control/blob/2e40a8b968613b51ae2a63b23b203047ddbc360c/USER/Components/Device/Src/dji_motor.c) | GM6020, M3508 and M2006 driver: CAN grouping, feedback decoding, cascaded PID. |
| [`USER/Components/Device/Src/dm_motor.c`](https://github.com/HeSui1/RCS_2026_Drone_Control/blob/2e40a8b968613b51ae2a63b23b203047ddbc360c/USER/Components/Device/Src/dm_motor.c) | DAMIAO motor driver: MIT, position-velocity and velocity frames, plus the pitch control law in `DM_Motor_MIT_Calc()`. |
| [`USER/BSP/Src/bsp_can.c`](https://github.com/HeSui1/RCS_2026_Drone_Control/blob/2e40a8b968613b51ae2a63b23b203047ddbc360c/USER/BSP/Src/bsp_can.c) | FDCAN filters, instance registration, transmit and receive callbacks. |
| [`USER/Components/Message/message_center.c`](https://github.com/HeSui1/RCS_2026_Drone_Control/blob/2e40a8b968613b51ae2a63b23b203047ddbc360c/USER/Components/Message/message_center.c) | Named publish and subscribe topics; each subscriber keeps only the newest message. Notes in `message_center.md`. |
| [`USER/Application/Task/Src/Referee_Task.c`](https://github.com/HeSui1/RCS_2026_Drone_Control/blob/2e40a8b968613b51ae2a63b23b203047ddbc360c/USER/Application/Task/Src/Referee_Task.c) | Drone UI layout, status texts, client addressing and redraw logic. |
| [`USER/Components/Message/referee_UI.c`](https://github.com/HeSui1/RCS_2026_Drone_Control/blob/2e40a8b968613b51ae2a63b23b203047ddbc360c/USER/Components/Message/referee_UI.c) | Builds and sends UI lines, circles, text and delete frames. Frame types are in `referee_protocol.h`. |
| [`USER/Components/Device/Src/Referee_System.c`](https://github.com/HeSui1/RCS_2026_Drone_Control/blob/2e40a8b968613b51ae2a63b23b203047ddbc360c/USER/Components/Device/Src/Referee_System.c) | Referee system receive parser with CRC checks and error counters. |
| [`USER/Application/Task/chassis/`](https://github.com/HeSui1/RCS_2026_Drone_Control/tree/2e40a8b968613b51ae2a63b23b203047ddbc360c/USER/Application/Task/chassis) | Template only: `chassis.h` has types and sizes, `chassis.c` has no functions. |

## To run it on your robot

- Gimbal motors, `gimbal.c` `GimbalInit()`: yaw is a GM6020, ID 2 on `hfdcan3`; pitch is a DM3507 on `hfdcan1` with `tx_id` and `rx_id` both 0x02. Limits: `P_MAX` 12.566 rad, `V_MAX` 50 rad/s, `T_MAX` 3 Nm. Match these to the motor settings.
- Shooter motors, `shoot.c` `ShootInit()`: friction wheels are M3508 IDs 1 and 2, the feeder wheel is an M2006 ID 3, all on `hfdcan3`. The right friction wheel is reversed.
- Feeder and wheel speed: `ONE_BULLET_DELTA_ANGLE` 51.5 deg and `REDUCTION_RATIO_LOADER` 36 in `shoot.h`; `FRICTION_FIXED_TARGET_SPEED` 37000 deg/s and `FRICTION_RAMP_STEP` 4 in `shoot.c`. At 4 per 1 ms loop, spin-up takes about 9 s.
- Pitch travel: `GIMBAL_PITCH_MAX_RAD` (+22 deg) and `GIMBAL_PITCH_MIN_RAD` (-18 deg) in `gimbal.h`. `RemoteControlSet()` applies them; `GimbalTask()` does not. Check `MouseKeySet()`, which was not read for this tour.
- Gains: the PID profile tables in `gimbal.c`, chosen by `GIMBAL_PID_PROFILE_SELECT`. Pitch also has a fixed 2.0 Nm torque clamp, damping `native_kd` 0.3 and an output sign flip inside `DM_Motor_MIT_Calc()` in `dm_motor.c`.
- IMU mounting: set `IMU_ANGLE_INDEX_*` and `IMU_GYRO_INDEX_*` in `INS_Task.h`. `INS_Task.c` also swaps quaternion elements 1 and 2 before output, so check the frame your vision code expects.
- Vision link: `Update_Gimbal_To_Vision_Packet()` in `gimbal.c` always sends mode 1, muzzle speed 25.0, count 0, and angles in degrees. Received angles are in radians; yaw is held against multi-turn `YawTotalAngle`, so check for 360 deg jumps.
- Referee system: for a new season, update IDs and offsets in `Referee_System.h` and `Referee_System.c`, sizes in `referee_protocol.h`, and the client ID switch in `Referee_Task.c`. The README lists the 2027 update as not done.

## Worth reusing

- `referee_UI.c/.h` with `referee_protocol.h`: UI drawing without robot-specific layout. Needs `CRC.c`, `Referee_System.h` and a `RefereeSend()` function. Call it from one task only.
- `dji_motor.c/.h`: GM6020, M3508 and M2006 control on three FDCAN buses. Needs `bsp_can`, `controller`, `motor_def.h`, `math_utils` and `bsp_dwt`.
- `dm_motor.c/.h`: DAMIAO frame packing and decoding in three modes. Needs `bsp_can` and `controller`. Review the torque clamp and sign in `DM_Motor_MIT_Calc()` first.
- `Referee_System.c/.h`: parser with CRC8, CRC16 and length error counters. Needs `CRC.c` and a UART DMA feed. It drops frames split across two receive blocks.
- `VisionAimTracker_*` in `Control_Task.c`: holds the last target when vision drops out and needs 3 consistent frames to resume. Needs `vision_rx_data` and IMU feedback.
- `Kalman_Filter.c/.h`: general matrix Kalman filter with user hooks between steps. Needs CMSIS-DSP (`arm_math.h`) and `malloc`.

## Watch out

- `ShootTask()` has no barrel heat limit and no jam detection. It ignores `bullet_speed` and `rest_heat`, and sets `dead_time` without using it. Friction wheel speed is one fixed constant.
- The friction ramp keeps running while `SHOOT_OFF` stops the motors. If `mode_sw` is already 2 when `fn_1` enables the shooter, the wheels can get the full 37000 deg/s target at once instead of a ramp.
- In `RemoteControlSet()`, enabling with `fn_1` does not reset yaw and pitch targets to the current attitude. If the gimbal moved while limp, it can swing back to the old target.
- No motor offline check: the daemon calls in `dji_motor.c` are commented out, and `dm_motor.c` keeps the last feedback. The visible auto-aim code checks `vision_rx_data.mode` but not the age of the data.
- `VisionAimTracker_Update()` treats a target as lost if yaw and pitch are both within 1 deg of zero and either is over 6 deg from the held target. A real target near zero heading can be rejected.
- `#include` names do not match file case: `bmi088.h`, `lpf.h`, `pid.h`, `ramp.h`, `MiniPC.h` versus `Bmi088.h`, `LPF.h`, `PID.h`, `Ramp.h`, `Minipc.h`. Expect build errors on Linux. Some comments in `dm_motor.h` are garbled.
- `GIMBAL_BOARD` mode includes `can_comm.h`, which is not in the file list. `ChassisInit()` and `ChassisTask()` are declared but not written. `Motor.c` and `Motor.h` are fully commented out.
- The index lists MIT, but several files keep Hunan University YueLu "all rights reserved" headers, and the base is the COD H7 template. Read `NOTICE.md` and `LICENSE` before reuse.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
