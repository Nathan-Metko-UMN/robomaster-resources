# Code tour: RM2026: STM32 firmware for infantry, hero, drone and dart, 2026 season, team not known

<!-- source: https://github.com/kunkunwei/RM2026 -->
<!-- section: embedded/robot-code -->
<!-- about: STM32 FreeRTOS projects for a wheel-legged infantry, two heroes, a drone gimbal and a dart, with MATLAB wheel-leg simulations and motor PC tools. -->

A set of separate STM32F4 FreeRTOS projects, one per robot, plus MATLAB wheel-leg simulations and motor PC tools. The README says the wheel-legged infantry balances, jumps and compensates slip, the `new_hero` project is not fully tested, and the dart is probably full of bugs. This tour saw 45 of 251 text files.

[Repository](https://github.com/kunkunwei/RM2026) · 2026 · license: not stated · commit `8f51a94` of 2026-04-08 · [README notes](../repos/kunkunwei-rm2026.md)

## How it runs

1. Start-up: each project has its own `main.c`, e.g. `wheel_leg_infantry/Core/Src/main.c`. It sets the clock, starts CAN1, CAN2, SPI1, timers and UARTs, calls `MCU_Init()`, then `MX_FREERTOS_Init()` and `osKernelStart()`.
2. The second hero differs: `RM_PRIME_f407_Template_HAL-hero/Src/main.c` starts more peripherals and calls `app_init_function()` from `main_cpp.h`, which leads into the C++ code in `CppResource/`.
3. Attitude: `My_NewChassis/Application/Tasks/Src/INS_Task.c` runs every 1 ms. It reads the BMI088, low-pass filters acceleration, runs `QuaternionEKF_Update()`, fills `INS_Info`, and heats the IMU to 40 deg C.
4. Mecanum chassis: `My_NewChassis/Application/Tasks/Src/Chassis_Task.c` runs every 2 ms. Sticks set vx, vy, wz (WASD keys override vx, vy). It splits them into four wheel speeds, then one speed PID per wheel fills `target_current`.
5. Gimbal: `My_NewChassis/Application/Tasks/Src/Gimbal_task.c` runs every 2 ms: set mode, handle mode change, read feedback, set targets, run PIDs. `Usart_Mode` picks the mode; auto-aim data comes from `getUsbMiniPcPtr()`.
6. Dart aiming: `Feibiao_V1/Application/Tasks/Src/Gimbal_task.c` runs the same 2 ms loop. Right switch down is no force, middle is 2000 ms calibration then normal, up is `GIMBAL_MOD_AutoAim`. Vision input is commented out where visible.
7. Dart output: `Feibiao_V1/Application/Tasks/Src/Can_Task.c` waits 3000 ms, enables the yaw and pitch steppers, then every 2 ms sends the friction wheel and feeder currents and both stepper angles. It polls stepper status every 10 cycles.
8. Hero referee data: `RM_PRIME_f407_Template_HAL-hero/CppResource/Tasks/RefereeProcessTask.cpp` calls `Referee::ProcessData()` every 2 ms.
9. Hero operator screen: `ClientUI_Task.cpp`, same folder, sets the sender ID from `robot_id` and draws an aim line, circles, box and labels when the referee system connects. SHOOT turns green with the friction wheels on. Key G redraws, V clears.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/kunkunwei/RM2026/blob/8f51a945f2a626cfcf084a81452359e6ffd14cec/README.md) | One-line status of each project, in Chinese |
| [`wheel_leg_infantry/`](https://github.com/kunkunwei/RM2026/tree/8f51a945f2a626cfcf084a81452359e6ffd14cec/wheel_leg_infantry) | Wheel-legged infantry. README: balance, jump and slip compensation are done, moving while spinning is not. Its task sources were not shown for this tour |
| [`wheel_leg_infantry/Application/Tasks/Src/`](https://github.com/kunkunwei/RM2026/tree/8f51a945f2a626cfcf084a81452359e6ffd14cec/wheel_leg_infantry/Application/Tasks/Src) | Nine task source files (not shown). Start here for balance, jump and slip logic |
| [`wheel_leg_infantry/Matlab_lib/`](https://github.com/kunkunwei/RM2026/tree/8f51a945f2a626cfcf084a81452359e6ffd14cec/wheel_leg_infantry/Matlab_lib) | C code for the leg model and gains; `main.h` includes `leg_pos.h`, `leg_spd.h`, `leg_conv.h` and `lqr_k.h` |
| [`wheel_leg_infantry/Application/referee_task/`](https://github.com/kunkunwei/RM2026/tree/8f51a945f2a626cfcf084a81452359e6ffd14cec/wheel_leg_infantry/Application/referee_task) | Referee system code; the operator screen code is next to it in `Client_ui/` (neither shown) |
| [`Wheel-legged-robot-MATLAB-simulation-collection-main/`](https://github.com/kunkunwei/RM2026/tree/8f51a945f2a626cfcf084a81452359e6ffd14cec/Wheel-legged-robot-MATLAB-simulation-collection-main) | MATLAB simulations and notes for wheel-legged robots (not shown) |
| [`gimbal_ground/`](https://github.com/kunkunwei/RM2026/tree/8f51a945f2a626cfcf084a81452359e6ffd14cec/gimbal_ground) | Gimbal firmware for the wheel-legged infantry; `config.h` holds the DBUS or SBUS remote choice |
| [`gimbal_fly/`](https://github.com/kunkunwei/RM2026/tree/8f51a945f2a626cfcf084a81452359e6ffd14cec/gimbal_fly) | Drone gimbal firmware, nearly the same folder layout as `gimbal_ground/` |
| [`My_NewChassis/Application/Tasks/Src/`](https://github.com/kunkunwei/RM2026/tree/8f51a945f2a626cfcf084a81452359e6ffd14cec/My_NewChassis/Application/Tasks/Src) | Well-commented `INS_Task.c`, `Chassis_Task.c`, `Gimbal_task.c` and `Can_Task.c`. Good for learning the shared layout, but the README calls the project of little use |
| [`new_hero/`](https://github.com/kunkunwei/RM2026/tree/8f51a945f2a626cfcf084a81452359e6ffd14cec/new_hero) | Mecanum wheel hero, written from scratch; README says not fully tested, barely usable |
| [`RM_PRIME_f407_Template_HAL-hero/CppResource/`](https://github.com/kunkunwei/RM2026/tree/8f51a945f2a626cfcf084a81452359e6ffd14cec/RM_PRIME_f407_Template_HAL-hero/CppResource) | Second hero, in C++: `Tasks/`, `Device/`, `BSP/`, `Component/`, with `MotionControlTask/MotionFSM/` and `ShootTask/`. README calls it messy, heavily modified code |
| [`Feibiao_V1/Application/Tasks/`](https://github.com/kunkunwei/RM2026/tree/8f51a945f2a626cfcf084a81452359e6ffd14cec/Feibiao_V1/Application/Tasks) | Dart project: `Gimbal_task.h` has all gains and limits, `Gimbal_task.c` the control, `Can_Task.c` the motor output |
| [`fw/`](https://github.com/kunkunwei/RM2026/tree/8f51a945f2a626cfcf084a81452359e6ffd14cec/fw) | Zhangdatou stepper motor files (4 files, not shown) |
| PC tools folder (Chinese name, at the root) | PC programs for Damiao and LK motors: `dm-tools-master` and `LK_Motor Test CAN V2.35` |

## To run it on your robot

- Board: `Core/Inc/main.h` (`Inc/main.h` in the C++ hero) fixes the pins for BMI088, LEDs and buzzer, plus IST8310 or heater where used. `main.c` uses an external crystal, `PLLM = 6`, `PLLN = 168`; `Feibiao_V1` uses the internal oscillator, `PLLM = 8`.
- Mecanum size in `My_NewChassis/Application/Tasks/Inc/Chassis_Task.h`: `WHEELR` 0.075 m, `MOTOR_DISTANCE_TO_CENTER` 0.2 m, `MAX_WHEEL_SPEED` 3.0 m/s, x and y speed limits 2.0 m/s.
- Wheel gains, same file: `M3505_MOTOR_SPEED_PID_KP` 15000, KI 10, output limit 16000 (raw CAN current). Wheel signs are fixed in `chassis_vector_to_mecanum_wheel_speed()` and `chassis_feedback_update()` in `Chassis_Task.c`.
- Gimbal in `My_NewChassis/Application/Tasks/Inc/Gimbal_task.h`: pitch limits +/-0.25 rad, `REDDUCE_K` 3.0 (reduction ratio), `SHOOT_SPD` 750, and all pitch, yaw, friction wheel and feeder gains.
- Dart in `Feibiao_V1/Application/Tasks/Inc/Gimbal_task.h`: pitch limits 0.27 and -0.52 rad, `SHOOT_SPD` 750, and all gains. Yaw limits are commented out.
- Remote: in `gimbal_ground/Application/Tasks/Inc/config.h`, define `USE_SBUS_PROTOCOL` for a FlySky receiver and set USART3 to 100K 8E2. The default is DJI DBUS at 100K 8N1.
- IMU mounting: the `IMU_ANGLE_INDEX_*`, `IMU_GYRO_INDEX_*` and `IMU_ACCEL_INDEX_*` constants in each `config.h` pick which axis is pitch, yaw and roll.
- CAN IDs and frames (`ALLShootTxFrame`, `YAW_MOTOR_FRAME`, `CAN1_YAW_MOTOR_ID` and others) are defined in files not shown. Search `Bsp/` and `Components/Device/` in each project.

## Worth reusing

- `My_NewChassis/Application/Tasks/Src/INS_Task.c`: 1 ms attitude task with IMU heating. Needs `bmi088`, `api_quaternion`, `lpf`, `pid`, `bsp_tim` and `config.h`.
- `chassis_vector_to_mecanum_wheel_speed()` in `My_NewChassis/Application/Tasks/Src/Chassis_Task.c`: mecanum split for four wheels. Needs only two constants.
- `Damiao_Motor_CAN_Send()` and `float_to_uint()` in `My_NewChassis/Application/Tasks/Src/Can_Task.c`: Damiao motor frame packing. Limits are fixed: +/-12.5 position, +/-30 speed, +/-10 torque.
- `ClientUI_Task.cpp` in the C++ hero: short example of drawing lines, circles, boxes and text on the operator screen. Needs `ui.h`, `ui_interface.h` and the `Referee`, `VT03` and `ShootFSM` classes.
- FreeRTOS run-time statistics using `DWT->CYCCNT`, at the end of `wheel_leg_infantry/Core/Inc/FreeRTOSConfig.h`. Needs the DWT counter started in `MCU_Init()`.
- Feeder jam logic in `My_NewChassis/Application/Tasks/Src/Gimbal_task.c`: `isShootBlock()` finds a jam and the feeder wheel reverses. Tied to the `gimbal_shoot_t` struct. The dart project has a copy.

## Watch out

- `My_NewChassis/Application/Tasks/Src/Can_Task.c` sends nothing: every motor send in its loop is commented out. The chassis and gimbal tasks compute currents that this task never puts on the CAN bus.
- Dart no-force mode may still move the steppers: `Can_Task.c` sends the zeroed `target_current` as a position angle. Its start-up zeroing branch (tick 1000 or less) never runs, because the task first waits 3000 ms.
- Dart `gimbal_control_loop()`: the call to `cal_gimbal_shoot_control()` is commented out, and yaw runs position through the speed PID and speed through the angle PID. Part of the file was not shown, so check for another shooter call.
- `new_hero/Application/Tasks/Inc/config.h` keeps `Bullet_Coefficient` at 0.038, the 17 mm value. Its own comment gives 0.019 for 42 mm projectiles.
- Pitch gravity compensation in `My_NewChassis` `Gimbal_task.c` casts the angle to `int16_t` before multiplying by 15000, so it is zero for any angle between -1 and 1. The pitch limit is 0.25 rad.
- Angle units are unclear in `INS_Task.c`: comments say radians, but yaw turns are counted with 180 and 360. Check the real unit before using `yaw_tolangle`.
- Chassis safety gaps in `Chassis_Task.c`: `chassis_power_control()` is commented out, the follow-gimbal mode is empty, and no check for a lost remote is visible in this file.
- The README lists `Sentinel_Gimbal/` for the sentry, but it is not in the file tree. No license is stated. Some headers name the author Yan Yuanbin with a 2023 date, so part of the code is older than this season.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
