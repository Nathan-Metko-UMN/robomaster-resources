# Code tour: 24_Wolf_4Wheel_Infantry: swerve infantry chassis and gimbal firmware, 2024

<!-- source: https://github.com/REALGSY/24_Wolf_4Wheel_Infantry -->
<!-- section: embedded/robot-code -->
<!-- about: STM32 and FreeRTOS firmware for a 2024 swerve infantry, with one Keil project for the chassis and one for the gimbal, shooter, IMU and vision link. -->

Two Keil C projects with FreeRTOS on STM32F4 for a four-wheel swerve infantry. `Chassis/GOODFOLLOW` drives the wheels and reads the referee system. `Head/DJI_CIMU` runs the gimbal, shooter, IMU and vision link on a DJI C board. Looks like working robot code with old test code left in. Part of the source was not visible for this tour.

[Repository](https://github.com/REALGSY/24_Wolf_4Wheel_Infantry) · 2024 · license: not stated · commit `20ceb07` of 2026-06-01 · [README notes](../repos/realgsy-24-wolf-4wheel-infantry.md)

## How it runs

1. Gimbal start: `Head/DJI_CIMU/Src/main.c` sets up CAN1, CAN2, SPI1, I2C3, UARTs and timers, then calls `MX_FREERTOS_Init()`. The gimbal file that creates the tasks was not visible, so task priorities there are unknown.
2. Attitude: `INS_task()` in `Head/DJI_CIMU/Application/INS_task.c` reads the BMI088 by SPI DMA, filters acceleration, calls `AHRS_update()` with a 0.001 s step and writes yaw, pitch, roll to `INS_angle[3]` in rad. The magnetometer read is commented out.
3. Gimbal feedback: `Head/DJI_CIMU/Task/Task_CanMsg.c` takes frames from two queues. CAN1: M6020 motors 0x205 to 0x20A, chassis message 0x088, power meter 0x301. CAN2: 0x201 to 0x203, decoded by `M2006_getInfo()`.
4. Gimbal control: `Robot_control()` in `Head/DJI_CIMU/Apps/Robot_control.c` calls `Cloud_control()` for yaw and pitch, then `Shot_control()`, which calls `roll_shot_go()`. Its chassis call ends in an empty function.
5. Vision: `Host_Run()` in `Head/DJI_CIMU/Task/Task_Host.c` sends `Send_Msg` to the onboard computer every 2 ms with `Vision_classdef_SendToPC()`. The packet layout is in `Control_Vision`, which was not visible.
6. Gimbal to chassis: `Head/DJI_CIMU/Apps/Monitor_RM_CAN.c` has senders for CAN1 IDs 0x175 and 0x185, each with four int16 values (`Vx`, `Vy`, `Vw`, `mode`), high byte first. The callers were not visible.
7. Chassis start: `Chassis/GOODFOLLOW/Core/Src/freertos.c` makes two 64-entry CAN queues and the CAN, IMU, host, check and UI tasks. `All_Init_Run()` starts timers, CAN filters, UART7 vision and USART3 referee input, then the `RobotControl` task.
8. Chassis input: `Chassis/GOODFOLLOW/Task/Task_CanMsg.c` reads CAN1 IDs 0x175 and 0x185 (operator commands), 0x301 (power meter), 0x600 (supercapacitor), and CAN2 IDs 0x201 to 0x204 (M3508 drive) and 0x205 to 0x208 (M6020 steering).
9. Swerve math: in `Chassis/GOODFOLLOW/Apps/Chassis_control.c`, `Wheel_calc()` gives four drive speeds and `Ship_calc()` four steering angles in degrees. After 500 calls at rest the wheels go to a 45 degree brake pose. The PID calls were not visible.
10. Chassis to gimbal: `Robot_control()` in `Chassis/GOODFOLLOW/Apps/Robot_control.c` sends CAN1 ID 0x088 with robot ID, remaining 17 mm barrel heat, a supercapacitor level from 0 to 3 (steps at 40, 70, 90) and a fixed 30.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/REALGSY/24_Wolf_4Wheel_Infantry/blob/20ceb073373a4ac8515b6968ac4ea9b4d25e54ca/README.md) | Chinese overview: folder layout, build steps and the list of settings to adapt. |
| [`Chassis/GOODFOLLOW/MDK-ARM/`](https://github.com/REALGSY/24_Wolf_4Wheel_Infantry/tree/20ceb073373a4ac8515b6968ac4ea9b4d25e54ca/Chassis/GOODFOLLOW/MDK-ARM) | Keil project for the chassis controller. Build output is in `Head_Up/`. |
| [`Chassis/GOODFOLLOW/Core/Src/freertos.c`](https://github.com/REALGSY/24_Wolf_4Wheel_Infantry/blob/20ceb073373a4ac8515b6968ac4ea9b4d25e54ca/Chassis/GOODFOLLOW/Core/Src/freertos.c) | All chassis tasks, queues, priorities and the start-up order. |
| [`Chassis/GOODFOLLOW/Task/Task_CanMsg.c`](https://github.com/REALGSY/24_Wolf_4Wheel_Infantry/blob/20ceb073373a4ac8515b6968ac4ea9b4d25e54ca/Chassis/GOODFOLLOW/Task/Task_CanMsg.c) | Which CAN ID goes to which chassis decoder. Read this for the bus map. |
| [`Chassis/GOODFOLLOW/Apps/Robot_control.c`](https://github.com/REALGSY/24_Wolf_4Wheel_Infantry/blob/20ceb073373a4ac8515b6968ac4ea9b4d25e54ca/Chassis/GOODFOLLOW/Apps/Robot_control.c) | Top chassis control call and the 0x088 message to the gimbal. The header lists all chassis modes. |
| [`Chassis/GOODFOLLOW/Apps/Chassis_control.c`](https://github.com/REALGSY/24_Wolf_4Wheel_Infantry/blob/20ceb073373a4ac8515b6968ac4ea9b4d25e54ca/Chassis/GOODFOLLOW/Apps/Chassis_control.c) | Swerve math, steering zero angles, spinning, brake pose and steering output limit by referee power. |
| [`Chassis/GOODFOLLOW/Apps/Chassis_control.h`](https://github.com/REALGSY/24_Wolf_4Wheel_Infantry/blob/20ceb073373a4ac8515b6968ac4ea9b4d25e54ca/Chassis/GOODFOLLOW/Apps/Chassis_control.h) | Chassis PID gains and `WheelMaxSpeed` (11000). |
| [`Chassis/GOODFOLLOW/Apps/`](https://github.com/REALGSY/24_Wolf_4Wheel_Infantry/tree/20ceb073373a4ac8515b6968ac4ea9b4d25e54ca/Chassis/GOODFOLLOW/Apps) | Also holds `Power_control.c` (power limit) and `RMClient_UI.c` (referee client UI). Contents not visible for this tour. |
| [`Chassis/GOODFOLLOW/Task/Task_Check.c`](https://github.com/REALGSY/24_Wolf_4Wheel_Infantry/blob/20ceb073373a4ac8515b6968ac4ea9b4d25e54ca/Chassis/GOODFOLLOW/Task/Task_Check.c) | Offline check every 200 ms for remote control, IMU, power meter and supercapacitor. |
| [`Chassis/GOODFOLLOW/Devices/`](https://github.com/REALGSY/24_Wolf_4Wheel_Infantry/tree/20ceb073373a4ac8515b6968ac4ea9b4d25e54ca/Chassis/GOODFOLLOW/Devices) | Device drivers: IMU link, power meter, supercapacitor, buzzer, motors. |
| [`Head/DJI_CIMU/MDK-ARM/`](https://github.com/REALGSY/24_Wolf_4Wheel_Infantry/tree/20ceb073373a4ac8515b6968ac4ea9b4d25e54ca/Head/DJI_CIMU/MDK-ARM) | Keil project for the gimbal controller. Build output is in `ins_task/`. |
| [`Head/DJI_CIMU/Apps/Robot_Config.h`](https://github.com/REALGSY/24_Wolf_4Wheel_Infantry/blob/20ceb073373a4ac8515b6968ac4ea9b4d25e54ca/Head/DJI_CIMU/Apps/Robot_Config.h) | Board type and feature switches for the gimbal project. |
| [`Head/DJI_CIMU/Apps/`](https://github.com/REALGSY/24_Wolf_4Wheel_Infantry/tree/20ceb073373a4ac8515b6968ac4ea9b4d25e54ca/Head/DJI_CIMU/Apps) | Gimbal, shooter and vision logic. `Robot_control.c` is the entry; `Cloud_control` and `Shot` hold the control loops. |
| [`Head/DJI_CIMU/Application/`](https://github.com/REALGSY/24_Wolf_4Wheel_Infantry/tree/20ceb073373a4ac8515b6968ac4ea9b4d25e54ca/Head/DJI_CIMU/Application) | IMU attitude task, gyro calibration with flash storage, LED task. Based on DJI example code. |
| [`Head/DJI_CIMU/Devices/`](https://github.com/REALGSY/24_Wolf_4Wheel_Infantry/tree/20ceb073373a4ac8515b6968ac4ea9b4d25e54ca/Head/DJI_CIMU/Devices) | Motor decoders. `M6020_Motor.c` holds the table from CAN ID to joint. |
| [`Chassis/GOODFOLLOW/.history/Apps/`](https://github.com/REALGSY/24_Wolf_4Wheel_Infantry/tree/20ceb073373a4ac8515b6968ac4ea9b4d25e54ca/Chassis/GOODFOLLOW/.history/Apps) | 52 old editor snapshots; the two visible ones are from November 2022. Not part of the current code; skip it. |

## To run it on your robot

- Steering zeros: replace 130.91, 190.99, 131.62 and 107.18 degrees for `M6020s[0]` to `M6020s[3]` in `Ship_calc()`, `Chassis/GOODFOLLOW/Apps/Chassis_control.c`. They are repeated in every branch, so change all copies.
- Gimbal zeros: set `Cloud_Yaw_Center` (963) and `Cloud_Pitch_Center` (4132), in encoder counts, in `Head/DJI_CIMU/Apps/Chassis_control.h`. The chassis header has other values (2750 and 4095) under the same names.
- Gimbal motor IDs: edit `M6020_Array` in `Head/DJI_CIMU/Devices/M6020_Motor.c`. Pitch is 0x207 and yaw is 0x209 on CAN1. Shooter-side motors are 0x201 to 0x203 on CAN2, in `M2006_Motor.c`.
- Bus and pins: both boards use CAN1 on PD0/PD1. CAN2 is PB12/PB13 on the chassis and PB5/PB6 on the gimbal. Bit timing works out to 1 Mbit/s. Edit `can.c` in each project if your board differs.
- Wheel layout: `Wheel_calc()` and `Ship_calc()` assume a square chassis (`theta` = 45 degrees). `Radius` (1.0) is used only in `Ship_calc()`, so change both functions together for another wheelbase. Minus signs on wheels 0 and 3 set motor direction.
- Chassis gains in `Chassis/GOODFOLLOW/Apps/Chassis_control.h`: drive 10.0 / 0.8, steering outer loop 15.0, 12.3, 15.0, 10.5 and inner loop 70, 50, 70, 50 (RF, LF, LB, RB), follow loops 1.4 and 3.0. Retune all.
- IMU mounting: change `BMI088_BOARD_INSTALL_SPIN_MATRIX` in `Head/DJI_CIMU/Application/INS_task.c` to match your board direction, then calibrate the gyro again.
- Spinning drift: `Yaw_Spin_Error` in `Omnidirectional_Formula()`, chassis `Chassis_control.c`, adds 22 degrees at an 80 W limit, 17 otherwise, 12 with the supercapacitor on and charge at 40 or more. Measure yours. Gimbal angle comes from `rc.ch0`.

## Worth reusing

- `Wheel_calc()` and `Ship_calc()` in the chassis `Chassis_control.c`: swerve math with brake pose. Needs `arm_math.h`, `M6020s`, `Robot`, `RUDTotalAngle_Calc()` and `RUDTargetAngle_Calc()`.
- `BSP_UART.c` and `.h` in `Chassis/GOODFOLLOW/BSP`: DMA receive with idle-line interrupt and one callback per UART. The header includes the HAL only for F427, F429, F103 and H750, so add your chip.
- `calibrate_task.c` in `Head/DJI_CIMU/Application`: gyro offset calibration saved in flash sector 9. Needs `INS_task.c`, `bsp_flash`, the buzzer code and `IMU_CAL`.
- CAN receive pattern in `BSP_CAN.c` and `Task_CanMsg.c`: interrupt copies each frame to a queue, a task decodes by ID. Needs HAL and FreeRTOS.
- `M6020_Motor.c` and `M2006_Motor.c` in `Head/DJI_CIMU/Devices`: feedback decoding with turn counting and offline flags. Need the `Can_Export_Data_t` type and `PID.h`.
- `Variable_Spin()` in the chassis `Chassis_control.c`: varies spinning speed with a sine factor limited to 0.7 to 1.0. After the first pass it stays above 0.86. Needs `arm_sin_f32()` and `Limit_Omega()`.

## Watch out

- Each project keeps unused copies of the other's code. The chassis has gimbal and shooter calls commented out, and the gimbal's `Ship_ChassisWorkMode_Follow()` is empty. Tune the chassis only in `Chassis/` and the gimbal only in `Head/`.
- `Check_M6020()` in the gimbal project checks table entries 4 and 5, which are yaw and an unused wheel motor. The pitch motor is entry 2, so this function never reports it offline.
- In the chassis `DEV_CIMU.h`, `InfoUpdateFrame` shares a union with the yaw float, so counting or clearing it overwrites the low bytes of yaw. IMU IDs 0x195 and 0x165 are also not handled in the chassis `Task_CanMsg.c`.
- In `Set_MaxSpeed()` the supercapacitor test is commented out, so its last branch (`Set_RudMaxOut(13999)`) can never run. The function sets only the steering output limit; the speed limits are commented out.
- Gyro calibration starts by key press, by an `IMU_CAL` status change, or by itself if flash has no valid data. It takes 20000 loops of 1 ms, about 20 s. Keep the robot still, or a wrong offset is saved.
- Chassis `DEV_Check()` runs every 200 ms, though its comment says 2 ms. It sets `Alldead` when the remote link is lost and does not check wheel motors. What `Offline_Check()` stops was not visible.
- Some includes do not match file name case, such as `AHRS_MiddleWare.h` for `AHRS_middleware.h`. This works on Windows but fails on a case-sensitive system. `ROBOT_ID` 3 in `Robot_Config.h` still means a 2021 infantry.
- No open-source license. The README allows study, exchange and technical reference only, so ask the author before reusing code. Some files carry DJI or ST notices.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
