# Code tour: Horizon Control Framework: multi-robot STM32 firmware, Horizon (NCST), season not stated

<!-- source: https://github.com/NCST-Horizon-RM/Horizon_Control_Framework -->
<!-- section: embedded/frameworks -->
<!-- about: STM32 F407 and H723 firmware with shared drivers and separate apps for a catapult hero, mecanum, omni and wheel-legged infantry, and a dart launcher. -->

C firmware on STM32 HAL and FreeRTOS for F407 and H723 boards. One repository holds apps for a hero, mecanum, omni and wheel-legged infantry, and a dart launcher. The omni infantry gimbal app looks most complete; the hero command code is partial and the MPC file is commented out. 58 of 247 text files were read.

[Repository](https://github.com/NCST-Horizon-RM/Horizon_Control_Framework) · Horizon (North China University of Science and Technology) · license: not stated · commit `9e5affd` of 2026-12-24 · [README notes](../repos/ncst-horizon-rm-horizon-control-framework.md)

## How it runs

1. Build: the preset picks the board (`ACTIVE_BOARD`, through `toolchainFile`) and robot (`ACTIVE_APP`, a folder under `Boards/<board>/App/`). README example: `cmake --preset H723-1_Catapult_Hero-Debug`. Files: `CMakeLists.txt`, `CMakePresets.json`.
2. Start-up: `main()` in `Boards/<board>/Core/Src/main.c` sets clocks and peripherals, calls the app's `System_Init()`, then `MX_FREERTOS_Init()` and `osKernelStart()`. `Error_Handler()` resets the chip.
3. Tasks: in the six apps shown (not hero or dart), `All_Task/All_Task.c` holds `Command_Task` (5 ms), `IMU_Task` (woken by interrupt), `Motor_Task` (1 ms), `StartTask01` and `StartTask02`. A 1 kHz timer runs `Offline_Monitor()` and `System_State_Update()`.
4. IMU: `IMU_Update_Task()` in `IMU_Task/IMU_Task.c` reads the BMI088, controls its heater (40 C target), averages 1000 gyro samples for zero offset, remaps axes, then runs VQF fusion into `IMU_Data`.
5. Commands: `Robot_Cmd_Update()` in `Command/Robot_Cmd.c` fills `chassis_cmd`, `gimbal_cmd` and `shoot_cmd` (mode plus targets). Gimbal apps read the DBUS remote, keyboard and vision. The mecanum and omni chassis apps take speeds from the board link.
6. Board link: the gimbal app sends `G2C_t` on CAN ID `0x231`: speeds (mecanum, omni) or raw sticks (wheel-legged). The chassis sends `C2G_t` on `0x232`: barrel heat, cooling, level, HP, color. Both 8 bytes, every 5 ms, from `Cmd_DualBoard_Sync()`.
7. Auto-aim: `Vision_Decode()` fills `vision_Recv` from UART. With a target, link online and switch S1 not at 1 (or right mouse held, omni only), its yaw and pitch replace stick targets. S1 at 2 lets vision fire. A 20-byte attitude frame returns on `huart1`.
8. Gimbal and shooter output: `Motor_Task` in the F407 gimbal apps calls `Gimbal_Control_Task()` and `Shoot_Control_Task()` at 1 kHz; the shooter call is commented out in the wheel-legged app. Code in `Gimbal_Task/` and `Shoot_Task/` was not shown.
9. Chassis output: `StartTask01` in the infantry chassis apps' `All_Task.c` calls `Chassis_Control_Task()` every 2 ms (500 Hz). A comment in the omni app says power allocation is too heavy for a faster rate. `Chassis_Task/` was not shown.
10. Dart launcher: `8_dart_rack/Command/Robot_Cmd.c` uses the remote outside a match. At `game_progress == 4` it goes automatic and counts door openings from `dart_launch_opening_status`. It sends the selected target over USB in a 4-byte frame.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/NCST-Horizon-RM/Horizon_Control_Framework/blob/9e5affd5b8198341fc94a36492b82931be35f46e/README.md) | Layering, build commands, preset naming. In Chinese. |
| [`Boards/README.md`](https://github.com/NCST-Horizon-RM/Horizon_Control_Framework/blob/9e5affd5b8198341fc94a36492b82931be35f46e/Boards/README.md) | Guide for adding a board (linked from the README, not shown here). |
| [`CMakePresets.json`](https://github.com/NCST-Horizon-RM/Horizon_Control_Framework/blob/9e5affd5b8198341fc94a36492b82931be35f46e/CMakePresets.json) | Board and app combinations. Regenerate with `scripts/generate_cmake_presets.py` after adding an app. |
| [`Boards/F407/App/4_Omin_Infanty_Gimbal/`](https://github.com/NCST-Horizon-RM/Horizon_Control_Framework/tree/9e5affd5b8198341fc94a36492b82931be35f46e/Boards/F407/App/4_Omin_Infanty_Gimbal) | Best app to read first: remote, keyboard and auto-aim gimbal control are all filled in. Folder names are misspelled; use them as written. |
| [`Boards/F407/App/4_Omin_Infanty_Gimbal/Command/Robot_Cmd.c`](https://github.com/NCST-Horizon-RM/Horizon_Control_Framework/blob/9e5affd5b8198341fc94a36492b82931be35f46e/Boards/F407/App/4_Omin_Infanty_Gimbal/Command/Robot_Cmd.c) | Input mapping, pitch limits, fire modes, board link and vision frame. |
| [`Boards/F407/App/4_Omin_Infanty_Gimbal/All_Task/All_Task.c`](https://github.com/NCST-Horizon-RM/Horizon_Control_Framework/blob/9e5affd5b8198341fc94a36492b82931be35f46e/Boards/F407/App/4_Omin_Infanty_Gimbal/All_Task/All_Task.c) | All task loops, their periods and the timer callback. |
| [`Boards/F407/App/4_Omin_Infanty_Gimbal/System_Init/Robot_Config.h`](https://github.com/NCST-Horizon-RM/Horizon_Control_Framework/blob/9e5affd5b8198341fc94a36492b82931be35f46e/Boards/F407/App/4_Omin_Infanty_Gimbal/System_Init/Robot_Config.h) | Motor groups and device objects. Code comments place the topic table in `Robot_Config.c` (not shown). |
| [`Boards/F407/App/4_Omin_Infanty_Chassis/`](https://github.com/NCST-Horizon-RM/Horizon_Control_Framework/tree/9e5affd5b8198341fc94a36492b82931be35f46e/Boards/F407/App/4_Omin_Infanty_Chassis) | The matching chassis board app: four 3508 motors, referee system and supercapacitor data. |
| [`Boards/F407/App/3_Mecanum_Infanty_Chassis/`](https://github.com/NCST-Horizon-RM/Horizon_Control_Framework/tree/9e5affd5b8198341fc94a36492b82931be35f46e/Boards/F407/App/3_Mecanum_Infanty_Chassis) | Mecanum wheel version. Its partner is `3_Mecanum_Infanty_Gimbal/`. |
| [`Boards/H723/App/5_Balance_leg_wheel_chassis/`](https://github.com/NCST-Horizon-RM/Horizon_Control_Framework/tree/9e5affd5b8198341fc94a36492b82931be35f46e/Boards/H723/App/5_Balance_leg_wheel_chassis) | Wheel-legged balancing infantry chassis, with `Chassis_Task/`, `MPC_Task/` and operator UI code. Its gimbal app is under `Boards/F407/App/`. |
| [`Boards/H723/App/1_Catapult_Hero/`](https://github.com/NCST-Horizon-RM/Horizon_Control_Framework/tree/9e5affd5b8198341fc94a36492b82931be35f46e/Boards/H723/App/1_Catapult_Hero) | Catapult hero: 3508 drive and 6020 steering motors, plus pull, travel and feed motors. Has `Catapult_Task/` but no gimbal task folder. |
| [`Boards/F407/App/8_dart_rack/`](https://github.com/NCST-Horizon-RM/Horizon_Control_Framework/tree/9e5affd5b8198341fc94a36492b82931be35f46e/Boards/F407/App/8_dart_rack) | Dart launcher: 3508 spring, 2006 yaw and 6020 turn motors, driven by referee system state. |
| [`Common/Algorithm/`](https://github.com/NCST-Horizon-RM/Horizon_Control_Framework/tree/9e5affd5b8198341fc94a36492b82931be35f46e/Common/Algorithm) | Shared control, filter, kinematics and energy code (not shown). |
| [`Common/Device/`](https://github.com/NCST-Horizon-RM/Horizon_Control_Framework/tree/9e5affd5b8198341fc94a36492b82931be35f46e/Common/Device) | Shared drivers: motors, IMU, referee system, remotes, power, bus servo, Modbus, host link (not shown). |
| [`Common/System/`](https://github.com/NCST-Horizon-RM/Horizon_Control_Framework/tree/9e5affd5b8198341fc94a36492b82931be35f46e/Common/System) | Message passing and system state (not shown). |
| `Boards/<board>/BSP/` | Per-board CAN, SPI, UART, TIM, ADC, DWT and indicator code; H723 also has RS485 (not shown). |

## To run it on your robot

- Motors: edit the group structs in the app's `System_Init/Robot_Config.h`. Motor CAN IDs were not visible; the README says wiring is declared through linker sections, so look in `Robot_Config.c`.
- Yaw zero: set `YAW_ZERO` (raw encoder value) in the chassis app's `Command/Robot_Cmd.c`. Current values: 1100 mecanum, 340 omni, 4797 wheel-legged.
- Pitch limits, degrees, in the gimbal app's `Robot_Cmd.c`: omni uses `PITCH_MIN` -34 and `PITCH_MAX` 2. Mecanum and wheel-legged use the literals -31 and 13 and ignore their own `PITCH_*` defines.
- IMU mounting: set `AXIS_MAP` (rotation) and `LEVER_ARM_OFFSET` (meters from the rotation center) in each app's `IMU_Task/IMU_Task.c`. Offsets now: 0.177, -0.002 omni chassis; 0.19 wheel-legged chassis; 0 in the other four shown.
- IMU heater: `imu_heater_pwm` is TIM10 channel 1 on F407 and TIM8 channel 3 (complementary) on H723. Retune `base_pid` in `IMU_Task.c` for a different board: 400/0.45/0 on F407, 130/0.20/0 on H723.
- Stick and mouse gains: the `RC_*`, `KB_*` and `MOUSE_*` defines at the top of each `Command/Robot_Cmd.c`. The wheel-legged chassis app also limits leg length to 0.14 to 0.34 m there.
- Robot ID: `Cmd_DualBoard_Sync()` sets `self_color` to 1 only if the referee system reports ID 103; change the test for other robot numbers. `UI_Init(103, referee_send)` in `Horizon-UI-Code/UI_Task.c` also needs your real robot ID.
- Buses: the board link sends on `hcan1` (F407) and `hfdcan1` (H723), IDs `0x231` and `0x232`. F407 gimbal apps send vision data on `huart1`; the H723 chassis uses `huart1` for the operator UI. Receive wiring is not in the files shown.

## Worth reusing

- `IMU_Task.c`: heater control, gyro calibration, fault detection and a VQF/Mahony/EKF switch. Needs the BMI088 driver, `Classic_Control.h`, `BSP_TIM.h`, `System_State.h` and the filter files.
- `IMU_Accel_LeverArm_Compensate()` in the omni chassis `IMU_Task.c`: removes acceleration caused by an off-center IMU, with an 8-sample gyro average. Needs only gyro, accel and dt.
- Interrupt-woken IMU task in `All_Task.c`: `IMU_Interrupt_Handler()` plus `ulTaskNotifyTake()`. Needs FreeRTOS and `BSP_SPI_RegisterIRQCallback()`.
- The command structs and mode enums in `Robot_Cmd.h`: a clean split between operator input and control. Depends only on standard C headers.
- `MPC_Task.c`: a small ADMM solver with 10 states and 4 inputs, as a reference. Needs CMSIS-DSP and coefficient tables generated offline; the code is commented out.

## Watch out

- Safe mode is overwritten: all three chassis apps, the hero and the dart launcher call `Cmd_Handle_Safe_Mode()`, then run input code that can set an active mode (wheel-legged: only with switch S2 at 2). Check that control tasks also test `sys_state`.
- Hero is unfinished: `Cmd_Update_Remote_Ctrl()` sets `SHOOT_CMD_FIRE`, then always overwrites it with `SHOOT_CMD_READY`. It never sets `gimbal_cmd.mode` or `target_pitch`, and board sync is empty.
- Keyboard gaps: `Cmd_Update_Mouse_Key()` is empty in the mecanum gimbal and wheel-legged chassis apps, so the last commands stay active. In the omni and wheel-legged gimbal apps it never updates `shoot_cmd`, so the last fire mode stays.
- Wheel-legged gaps: `Shoot_Control_Task()` is commented out in the gimbal app, stick pitch rate is fixed at 0, all of `MPC_Task.c` is commented out, and the UI capacitor bar shows a test sine wave.
- Dart vision is off: `vision_isline()` always ends with `VISION_CMD_SAFE`, and `Vision_CAN_Rx_Callback()` is empty. The door counter `open_cnt` is not reset in the file shown.
- IMU faults can be silent: the error report is commented out in the mecanum and omni chassis apps and the omni gimbal app. The wheel-legged chassis has its IMU temperature check and heater PWM start commented out.
- Vision units differ: the mecanum and wheel-legged gimbals multiply sent gyro rates by `RAD2DEG`, the omni gimbal does not. All send `bullet_speed` as 0. Match your onboard computer code to the app.
- No license is stated, so ask the team before reusing code. The README says device data is private behind publish/subscribe, but `Robot_Config.h` exports motors, remotes and referee data as globals.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
