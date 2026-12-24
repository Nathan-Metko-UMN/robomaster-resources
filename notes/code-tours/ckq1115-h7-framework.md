# Code tour: H7-Framework: STM32H723 robot control framework with a catapult hero app (2026)

<!-- source: https://github.com/ckq1115/H7-Framework -->
<!-- section: embedded/frameworks -->
<!-- about: STM32H723 FreeRTOS framework in C with CAN device tables, pub/sub topics, IMU filters, swerve math and power limiting; the catapult hero and sentry apps are unfinished. -->

C firmware for an STM32H723 main controller (FreeRTOS, CMake) that reads motors, IMU, remotes and referee system and passes data by pub/sub topics. The default app is a catapult hero. Drivers and algorithms are well filled in, but the app layer is unfinished: the hero `Motor_Task` calls no control loop.

[Repository](https://github.com/ckq1115/H7-Framework) · 2026 · license: not stated · commit `3725229` of 2026-08-17 · [README notes](../repos/ckq1115-h7-framework.md)

## How it runs

1. Start-up, `Core/Src/main.c`: `main()` sets up clocks, three FDCAN buses, UARTs, timers, SPI2 and USB, calls `System_Init()`, then `MX_FREERTOS_Init()` and starts the scheduler. `System_Init.c` and `freertos.c` were not visible for this tour.
2. Device table, `User/App/1_Catapult_Hero/System_Init/Robot_Config.c`: `UART_RX_NODE`, `CAN_RX_NODE` and `OFFLINE_NODE` macros place each device in a linker section, with its bus, ID, data struct, parser and timeout.
3. CAN receive, `User/BSP/FDCAN/BSP_FDCAN.c`: `BSP_CAN_Auto_Init()` loads the table into a hash table. The FIFO callbacks call `CAN_App_Frame_Dispatch()`, which runs the parser for that ID, such as `DJI_Motor_Resolve`.
4. IMU, `IMU_Task/IMU_Task.c`: an interrupt wakes `IMU_Task`. `IMU_Update_Task()` reads the BMI088, heats it to 40 °C, averages 1000 gyro samples, then runs VQF, Mahony or EKF (VQF is set) and publishes `imu_data`.
5. Topics, `All_Task/All_Task.c`: `Command_Task` runs every 5 ms (200 Hz). It registers `dbus_data`, `vt13_data`, `referee_data`, `imu_data`, `cap_data` and the three motor groups, then calls `Robot_Cmd_Update()`.
6. Commands, `Command/Robot_Cmd.c`: reads `system_state`, `dbus_data` and `vt13_data`, picks keyboard and mouse (`Ctrl_Mode == 1`) or sticks, and publishes `chassis_cmd`, `gimbal_cmd` and `shoot_cmd`.
7. Control, `All_Task/All_Task.c`: `Motor_Task` runs every 1 ms (1000 Hz) and copies the IMU and motor topics. It calls `Chassis_Control_Init()` once, but the loop never calls `Chassis_Control_Task`, and `Shoot_Control_Task` is commented out.
8. Chassis math, `User/Algorithm/Kinematics/Chassis_Calc.c` and `User/Algorithm/Energy/Power_Ctrl.c`: turn body speed into wheel and steering targets and scale motor currents to a power limit. `Chassis_Ctrl.h` holds swerve structs and PIDs.
9. Motor output, `User/Device/Motor/DJI_Motor.c` and `DM_Motor.c`: `DJI_Motor_Send()`, `DM_Motor_Send()` and `MIT_Ctrl()` pack 8-byte frames for `FDCAN_Send_Msg()`.
10. Health tick, `All_Task/All_Task.c`: the TIM4 interrupt (1000 Hz) runs `Offline_Monitor()`, `System_State_Update()`, the WS2812 LED and the indicator. `Offline_Monitor()` marks devices offline after their timeout.

## Read in this order

| File | What is there |
|---|---|
| [`CMakeLists.txt`](https://github.com/ckq1115/H7-Framework/blob/37252293a4fb499e9c7ad6d1f512fef21d8d35a2/CMakeLists.txt) | Root build file. `ACTIVE_APP` selects the robot app, by default `1_Catapult_Hero`. |
| [`User/App/1_Catapult_Hero/System_Init/Robot_Config.c`](https://github.com/ckq1115/H7-Framework/blob/37252293a4fb499e9c7ad6d1f512fef21d8d35a2/User/App/1_Catapult_Hero/System_Init/Robot_Config.c) | Wiring table: every UART and CAN device with bus, ID, parser and offline timeout. Read this first. |
| [`User/App/1_Catapult_Hero/System_Init/Robot_Config.h`](https://github.com/ckq1115/H7-Framework/blob/37252293a4fb499e9c7ad6d1f512fef21d8d35a2/User/App/1_Catapult_Hero/System_Init/Robot_Config.h) | Motor group structs for chassis, gimbal and shooter. |
| [`User/App/1_Catapult_Hero/All_Task/All_Task.c`](https://github.com/ckq1115/H7-Framework/blob/37252293a4fb499e9c7ad6d1f512fef21d8d35a2/User/App/1_Catapult_Hero/All_Task/All_Task.c) | All FreeRTOS task bodies, their rates, topic registration and the timer callback. |
| [`User/App/1_Catapult_Hero/Command/Robot_Cmd.c`](https://github.com/ckq1115/H7-Framework/blob/37252293a4fb499e9c7ad6d1f512fef21d8d35a2/User/App/1_Catapult_Hero/Command/Robot_Cmd.c) | Turns remote, keyboard and mouse input into chassis, gimbal and shooter commands. Modes and structs are in `Robot_Cmd.h`. |
| [`User/App/1_Catapult_Hero/IMU_Task/IMU_Task.c`](https://github.com/ckq1115/H7-Framework/blob/37252293a4fb499e9c7ad6d1f512fef21d8d35a2/User/App/1_Catapult_Hero/IMU_Task/IMU_Task.c) | IMU state machine: heater, gyro calibration, axis mapping, attitude filter choice, fault checks. |
| [`User/App/1_Catapult_Hero/Chassis_Task/`](https://github.com/ckq1115/H7-Framework/tree/37252293a4fb499e9c7ad6d1f512fef21d8d35a2/User/App/1_Catapult_Hero/Chassis_Task) | Hero chassis control. The header shows swerve structs plus steering, drive and body-speed PIDs. |
| [`User/App/1_Catapult_Hero/Catapult_Task/`](https://github.com/ckq1115/H7-Framework/tree/37252293a4fb499e9c7ad6d1f512fef21d8d35a2/User/App/1_Catapult_Hero/Catapult_Task) | Catapult shooter and gimbal control, according to the README. Source not visible for this tour. |
| [`User/System/`](https://github.com/ckq1115/H7-Framework/tree/37252293a4fb499e9c7ad6d1f512fef21d8d35a2/User/System) | Pub/sub message center, event bus, dual-board link, system state and status indicator. |
| [`User/BSP/FDCAN/BSP_FDCAN.c`](https://github.com/ckq1115/H7-Framework/blob/37252293a4fb499e9c7ad6d1f512fef21d8d35a2/User/BSP/FDCAN/BSP_FDCAN.c) | CAN setup, send, receive dispatch by hash table, receive counters and bus-off recovery code. |
| [`User/Device/Motor/`](https://github.com/ckq1115/H7-Framework/tree/37252293a4fb499e9c7ad6d1f512fef21d8d35a2/User/Device/Motor) | Drivers for DJI, DM (Damiao), LK and BM motors. |
| [`User/Device/Referee/Referee.c`](https://github.com/ckq1115/H7-Framework/blob/37252293a4fb499e9c7ad6d1f512fef21d8d35a2/User/Device/Referee/Referee.c) | Referee system frame parser that joins split packets, plus a frame packer. CRC code is in `CRC_DJI.c`. |
| [`User/Algorithm/Kinematics/Chassis_Calc.c`](https://github.com/ckq1115/H7-Framework/blob/37252293a4fb499e9c7ad6d1f512fef21d8d35a2/User/Algorithm/Kinematics/Chassis_Calc.c) | Mecanum, omni and two versions of swerve kinematics, with default robot dimensions. |
| [`User/Algorithm/Energy/Power_Ctrl.c`](https://github.com/ckq1115/H7-Framework/blob/37252293a4fb499e9c7ad6d1f512fef21d8d35a2/User/Algorithm/Energy/Power_Ctrl.c) | Chassis power limit by motor model and priority group. |
| [`User/Algorithm/Filter/`](https://github.com/ckq1115/H7-Framework/tree/37252293a4fb499e9c7ad6d1f512fef21d8d35a2/User/Algorithm/Filter) | VQF, Mahony and quaternion EKF attitude filters, plus a general Kalman filter. |
| [`User/App/7_Sentry_Master/`](https://github.com/ckq1115/H7-Framework/tree/37252293a4fb499e9c7ad6d1f512fef21d8d35a2/User/App/7_Sentry_Master) | Sentry app for the first of two boards. `7_Sentry_Slave` is the second board. Both are incomplete. |

## To run it on your robot

- Motor IDs, `Robot_Config.c`: 3508 drive 0x201 to 0x204 on FDCAN1, 6020 steering 0x205 to 0x208 on FDCAN2. On FDCAN3: DM4310 feed 0x301, 3508 pull 0x202, 3508 yaw 0x203, supercapacitor 0x288.
- Motors without a CAN node, `Robot_Config.c`: `DM4310_Pitch`, `DM4310_Yaw`, `DJI_3508_Shoot_L`, `_R`, `_M`, `DJI_3508_Travel` and `DJI_2006_bo` exist in the structs only. Add a `CAN_RX_NODE` and an `OFFLINE_NODE` for each one you use.
- Serial ports, `Robot_Config.c`: DBUS on UART5 at 100000 baud, VT13 on UART7 at 921600, referee system on USART1 at 115200. No node for the `Aim_Vision.c` auto-aim protocol is registered there.
- Swerve size, `Swerve_Init` in `Chassis_Calc.c`: mass 10.5 kg, inertia 1.0 kg*m^2, radius 0.24 m, wheel radius 0.06 m, drive ratio 15.76, steering offsets -120 and 60 degrees. It is `__weak`, so an app can override it.
- Mecanum and omni sizes, `Chassis_Calc.c`: wheel radius 0.075 m, mecanum half wheelbase and half track 0.20 m, omni chassis radius 0.25 m, ratio 3591/187 (integer division makes it 19 for omni). Both init functions are `__weak`.
- IMU mounting, `IMU_Task.c`: edit `AXIS_MAP` for your board direction and set `accel_bias` and `accel_scale`. Define `DEBUG_MODE` (waits for 40 °C) or `RELEASE_MODE` (skips the wait). With neither, the state stays at `TEMP_INIT`.
- Operator feel, `Robot_Cmd.c`: `RC_ROCKER_XY_COEF` 0.004, `RC_ROCKER_VW_COEF` 0.02, `RC_YAW_COEF` 0.006, `KB_WASD_COEF` 1.0, spinning speed 5.0 rad/s. The defined pitch limits (25 and -20) are not used in this file.
- Power model, `Power_Ctrl.c`: `k1` to `k4` and `current_convert` for `MODEL_M3508` and `MODEL_M6020` are fixed numbers. Measure them again for other motors, ratios or ESCs.

## Worth reusing

- `Power_Ctrl.c/.h`: scales motor currents to a watt limit. The highest group index gets power first, so put steering last in the array. Needs only `math.h`, motor speeds and a motor model.
- `BSP_FDCAN.c/.h`: one-line CAN device registration and ID dispatch, 16 IDs per bus on 3 buses. Needs STM32 HAL FDCAN and GCC-style linker section symbols.
- `Offline_Detector.c/.h`: timeout check per device and per group (`CHASSIS`, `GIMBAL`, `SHOOT`). Needs `HAL_GetTick()` and an `Offline_Check_t` in each device struct.
- `IMU_Task.c`: BMI088 heating, gyro calibration with a stillness check, frozen-data detection and three filters. Needs the BMI088, PID, filter, system state and message center files.
- `Referee.c` with `CRC_DJI.c`: parses 20 referee message types and joins split frames. The UART send call is commented out. Needs a UART receive callback and structs that match your season's protocol.
- `DM_Motor.c/.h`: DM motor MIT, position-speed, speed and one-to-four current modes. Needs `FDCAN_Send_Msg()` and `Horizon_MATH`. Check the ranges: 12.5 rad, 30 rad/s, 10 N*m.

## Watch out

- Unsafe: in hero `Robot_Cmd_Update()`, `Cmd_Handle_Safe_Mode()` has no return after it. The stick or keyboard function then runs and overwrites the safe chassis mode and speeds. Fix this before you power any motor.
- The default hero app is not ready to drive. `Motor_Task` in `All_Task.c` never calls the chassis or shooter control task, and `Cmd_DualBoard_Sync()` is empty.
- Hero shooting is unfinished in `Robot_Cmd.c`: `SHOOT_CMD_FIRE` is overwritten by `SHOOT_CMD_READY` in the same call, `friction_rpm` is only ever set to 0, and `gimbal_cmd.mode` never leaves `GIMBAL_CMD_SAFE`.
- Every `Robot_Config.c` registers the referee UART with a `NULL` device pointer, but `Referee_System_Frame_Update()` writes through that pointer. Pass `&Referee`, or check how `BSP_UART.c` (not visible here) handles it.
- `FDCAN_Config()` sets the bus-off and protocol error interrupts, then replaces them with `=` instead of `|=`. The recovery code in `HAL_FDCAN_ErrorCallback()` may therefore never run.
- Other apps are incomplete. Sentry code includes `Gimbal_Ctrl.h` and `Shoot_Ctrl.h`, which are not in the file list. The sentry master never calls its remote function. `2_Engineer` has only start-up files with the hero's motor table.
- Code errors: `Omni_Calc` uses `phi[0]` for all wheels, `Swerve_Init2` never sets the divisor `gear_d`, `BM_Drive` writes the wrong bytes for any ID except 1, and `IMU_Task.c` registers `imu_data` with `sizeof(IMU)`, a pointer's size.
- No license is stated, so ask the author before you copy code. The author's comments also advise against the EKF filter: strong yaw drift and wrong pitch and roll. Only 58 of 137 text files were read for this tour.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
