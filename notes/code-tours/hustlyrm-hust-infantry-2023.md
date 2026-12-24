# Code tour: HUST_Infantry_2023: infantry chassis, gimbal and IMU firmware (Langya, HUST, 2023)

<!-- source: https://github.com/HUSTLYRM/HUST_Infantry_2023 -->
<!-- section: embedded/robot-code -->
<!-- about: HUST Langya 2023 infantry firmware: STM32F405 chassis and gimbal boards with swerve or mecanum drive, power limiting, supercapacitor control and operator UI, plus an STM32F042 IMU board. -->

Firmware for infantry robots with swerve or mecanum wheels. Two STM32F405 boards run FreeRTOS, one for chassis and power, one for gimbal and shooter. A separate STM32F042 project reads an ICM20602 IMU. It holds tuned settings for several real robots, chosen by `Robot_ID`.

[Repository](https://github.com/HUSTLYRM/HUST_Infantry_2023) · LANGYA (Huazhong University of Science and Technology) · 2023 · license: GPL-3.0 · commit `85405c9` of 2023-09-14 · [README notes](../repos/hustlyrm-hust-infantry-2023.md)

## How it runs

1. Gimbal boot, `F405_Gimbal/User/main.c`: `Infantry_Init()` loads per-robot values, `BSP_Init()` sets up UART, CAN and servo, `Robot_Init()` sets PIDs and waits for the IMU, then `startTast()` creates the tasks (its file was not shown to me).
2. Attitude, `F405_Gimbal/INS/GimbalEstimateTask.c`: `GimbalEstimate_task` calls `INS_Task(&IMUReceive, &IMUData)` every 1 ms.
3. Operator input, `F405_Gimbal/Task/ActionTask.c`: `ModeChoose_task` runs every 5 ms. Switch `s1` picks remote (1), keyboard and mouse (3) or power-down (2). `Status_Act()` sets chassis, gimbal and shooter modes and sends flags with `F405Can1Send`.
4. Chassis command, `F405_Gimbal/Task/ChassisTask.c`: every 5 ms `Chassis_CurrentPid_Cal()` runs. `Chassis_Act_Cal` handles driving and gimbal follow, `Chassis_SelfProtect_Cal` handles spinning. Results are `carSpeedx`, `carSpeedy`, `carSpeedw`.
5. Motor output, `F405_Gimbal/Task/ControlTask.c`: `Control_task` runs every 2 ms, computes gimbal, feeder wheel and friction wheel currents, and sends yaw and feeder on CAN1, pitch and friction wheels on CAN2.
6. Board link, `F405_Chassis/Task/DataReceiveTask.c`: `Can2Receive1` reads CAN ID `0x101` (x, y, w speed, yaw angle x100) and `0x102` (supercapacitor, mode, pitch, UI flags). `Can1Receive0` and `Can1Receive1` read the wheel and steering motors.
7. Referee data, `F405_Chassis/Task/DataReceiveTask.c`: `JudgeReceive_task` wakes on a notification from `Chassis_task`. `JudgeBuffReceive` checks CRC and stores power limit, buffer energy, barrel heat, HP and muzzle speed.
8. Chassis loop, `F405_Chassis/Task/ChassisTask.c`: `Chassis_task` runs every 2 ms (swerve) or 1 ms (other). It switches capacitor charging off below 20 J of buffer energy, runs `Chassis_Loop_Cal()`, then reports to the gimbal with `Can2Send0(&F105)`.
9. Wheel solving, `F405_Chassis/Task/ChassisTask.c`: `motion_decomposition` turns speeds into wheel targets. For swerve, `controlSteering_wheel` sets angle and speed per wheel and `ChassisSteer_cal` runs the steering position and speed PIDs.
10. Side tasks: `F405_Chassis/Task/CharSendTask.c` checks UI text every 50 ms, `F405_Chassis/SD/SDCardTask.c` logs faults at 10 Hz. `Offline_Check_task` sets a 60 W limit (chassis, referee system lost) or motor-angle mode (gimbal, IMU lost).

## Read in this order

| File | What is there |
|---|---|
| [`F405_Gimbal/User/main.h`](https://github.com/HUSTLYRM/HUST_Infantry_2023/blob/85405c9fe79844f746ee7457335734af7e98ac5d/F405_Gimbal/User/main.h) | Gimbal `Robot_ID`, `SingleGyro` and the `RobotInit_Struct` settings structure. |
| [`F405_Gimbal/User/main.c`](https://github.com/HUSTLYRM/HUST_Infantry_2023/blob/85405c9fe79844f746ee7457335734af7e98ac5d/F405_Gimbal/User/main.c) | Start-up, per-robot motor IDs, encoder zeros and pitch limits in `Infantry_Init()`, plus gimbal-side offline checks. |
| [`F405_Gimbal/Task/ActionTask.c`](https://github.com/HUSTLYRM/HUST_Infantry_2023/blob/85405c9fe79844f746ee7457335734af7e98ac5d/F405_Gimbal/Task/ActionTask.c) | Remote and keyboard mapping. The comment above `MouseKey_Act_Cal` lists every key. |
| [`F405_Gimbal/Task/ActionTask.h`](https://github.com/HUSTLYRM/HUST_Infantry_2023/blob/85405c9fe79844f746ee7457335734af7e98ac5d/F405_Gimbal/Task/ActionTask.h) | Mode numbers for control, chassis, gimbal and shooter. |
| [`F405_Gimbal/Task/ChassisTask.c`](https://github.com/HUSTLYRM/HUST_Infantry_2023/blob/85405c9fe79844f746ee7457335734af7e98ac5d/F405_Gimbal/Task/ChassisTask.c) | Operator input to chassis speed, gimbal-follow PID and feedforward, spinning mode. |
| [`F405_Gimbal/Task/ControlTask.c`](https://github.com/HUSTLYRM/HUST_Infantry_2023/blob/85405c9fe79844f746ee7457335734af7e98ac5d/F405_Gimbal/Task/ControlTask.c) | 2 ms loop that computes and sends gimbal and shooter motor currents. |
| [`F405_Gimbal/Task/`](https://github.com/HUSTLYRM/HUST_Infantry_2023/tree/85405c9fe79844f746ee7457335734af7e98ac5d/F405_Gimbal/Task) | Also `GimbalTask.c`, `ShootTask.c`, `DataReceiveTask.c`, `DataSendTask.c` and `Start_Task.c`. Contents were not shown to me. |
| [`F405_Gimbal/INS/`](https://github.com/HUSTLYRM/HUST_Infantry_2023/tree/85405c9fe79844f746ee7457335734af7e98ac5d/F405_Gimbal/INS) | Attitude estimation: `icm20602.c`, `ins.c`, `QuaternionEKF.c`, `kalman_filter.c`, and the 1 kHz `GimbalEstimateTask.c`. |
| [`F405_Chassis/User/main.h`](https://github.com/HUSTLYRM/HUST_Infantry_2023/blob/85405c9fe79844f746ee7457335734af7e98ac5d/F405_Chassis/User/main.h) | Chassis `Robot_ID` and the wheel type macro `Mecanum` (0 omni, 1 mecanum, 2 swerve). |
| [`F405_Chassis/User/main.c`](https://github.com/HUSTLYRM/HUST_Infantry_2023/blob/85405c9fe79844f746ee7457335734af7e98ac5d/F405_Chassis/User/main.c) | Chassis start-up, bring-up advice in the header comment, and `Offline_Check_task`. |
| [`F405_Chassis/Task/ChassisTask.h`](https://github.com/HUSTLYRM/HUST_Infantry_2023/blob/85405c9fe79844f746ee7457335734af7e98ac5d/F405_Chassis/Task/ChassisTask.h) | Power model constants per robot, capacitor size, and the `Power_Limit_type` and `chassis_type` structures. |
| [`F405_Chassis/Task/ChassisTask.c`](https://github.com/HUSTLYRM/HUST_Infantry_2023/blob/85405c9fe79844f746ee7457335734af7e98ac5d/F405_Chassis/Task/ChassisTask.c) | Wheel kinematics, swerve control, power limiting and PID start values. |
| [`F405_Chassis/Task/DataReceiveTask.c`](https://github.com/HUSTLYRM/HUST_Infantry_2023/blob/85405c9fe79844f746ee7457335734af7e98ac5d/F405_Chassis/Task/DataReceiveTask.c) | Motor feedback, board-to-board CAN messages and referee system parser. |
| [`F405_Chassis/Task/PowerControlTask.c`](https://github.com/HUSTLYRM/HUST_Infantry_2023/blob/85405c9fe79844f746ee7457335734af7e98ac5d/F405_Chassis/Task/PowerControlTask.c) | Named as the power control task. Contents not shown to me; the README also lists a power control PDF. |
| [`F405_Chassis/SD/SDCardTask.c`](https://github.com/HUSTLYRM/HUST_Infantry_2023/blob/85405c9fe79844f746ee7457335734af7e98ac5d/F405_Chassis/SD/SDCardTask.c) | CSV log of referee damage causes, motor dropouts and capacitor voltage. |
| [`IMU2022/`](https://github.com/HUSTLYRM/HUST_Infantry_2023/tree/85405c9fe79844f746ee7457335734af7e98ac5d/IMU2022) | STM32CubeMX and Keil project for the STM32F042 IMU board: ICM20602 over SPI, heater control, gyro offset calibration, CAN. |

## To run it on your robot

- Robot choice: set `Robot_ID` in both `F405_Chassis/User/main.h` and `F405_Gimbal/User/main.h`. 44 and 45 are mecanum robots, 46 is swerve, 47 is a spare. The chassis header derives `Mecanum` from it.
- Gimbal: add a block in `Infantry_Init()` (`F405_Gimbal/User/main.c`) with `YawMotorID`, `PitchMotorID`, `FricMotorID`, `BodanMotorID` (feeder wheel), `Yaw_init`, `Pitch_init`, pitch limits in degrees, direction signs and magazine servo positions.
- Chassis CAN IDs: drive motors are `0x201` to `0x204` and steering motors `0x205` to `0x208`, fixed in `Can1Receive0` and `Can1Receive1` in `F405_Chassis/Task/DataReceiveTask.c`.
- Swerve zero angles: `SteeringAnglePosition_init` in `F405_Chassis/Task/ChassisTask.c` is 5147, 3061, 4921, 326 encoder counts (8192 per turn). Measure your own. `SMALLTOP_CIRCLE` in `ChassisTask.h` is 45 degrees and assumes a square wheel layout.
- Power model: refit `RM3508_R`, `RM3508_K`, `RM3508_P0` and the K limits in `F405_Chassis/Task/ChassisTask.h`. For robot 46 they are 0.2314, 0.001538 and 23.0. Set `CAP_C` for your capacitor bank.
- Power thresholds: `Min_remainEnergy` (J), `Min_capVol` (16.5 or 17.0 V), `Add_HalfCAP_Power` (10 W) and `No_limited_Power` are set in the init code of `F405_Chassis/Task/ChassisTask.c`.
- Gains: wheel speed and steering PIDs are in `F405_Chassis/Task/ChassisTask.c`. Chassis-follow PID and feedforward are per `Robot_ID` in `F405_Gimbal/Task/ChassisTask.c`.
- Referee protocol: message IDs and byte offsets in `JudgeBuffReceive` follow the format used in 2023, for example the power limit at byte 24 of `0x0201`. Check each one against the current protocol.

## Worth reusing

- Swerve math: `controlSteering_wheel`, `calculateShortestDistance` and `Add_vector` in `F405_Chassis/Task/ChassisTask.c`. Needs `arm_math`, the global `chassis` structure and the filters in `FIR.c`.
- CRC8 and CRC16 for referee frames: `F405_Chassis/Algorithm/algorithmOfCRC.c`. Plain C once `main.h` is replaced by `stdint.h` and prototypes.
- Fault logger: `F405_Chassis/SD/`. Writes `Infantry.csv` and can send it back over serial with `SD_READ_MODE`. Needs the bundled FatFs files, the SPI card driver and FreeRTOS.
- Operator UI text: `F405_Chassis/Task/CharSendTask.c` sends only on change to save bandwidth. Needs `referee_data_pack_handle` and the UI structures from other files.
- IMU board firmware: `IMU2022/` is a separate project with temperature control and offset calibration. Needs an STM32F042 and an ICM20602.
- CPU and stack monitor: `F405_Gimbal/RTOS_Test/CPU_Task.c` prints task state, free stack and CPU use. The chassis copy is an empty loop with no delay: its `INCLUDE_uxTaskGetStackHighWaterMark` is commented out.

## Watch out

- The two boards ship with different settings: chassis `Robot_ID` is 46 (swerve), gimbal `Robot_ID` is 44 (mecanum). Flashing both unchanged mixes two robots.
- Gimbal start-up can hang: `while (!checkIMUOn());` has no timeout. The gimbal `IWDG_Config` call in `BSP_Init()` is commented out, although tasks still call `IWDG_Feed()`.
- Steering over-temperature check (above 90) in `ChassisSteer_cal` zeroes all four outputs inside the loop, but later loop passes write new values. If motor 0 overheats, motors 1 to 3 still get power.
- In `JudgeBuffReceive` the buffer shift `memcpy` is inside the byte scan loop, so the older half is overwritten after the first byte. Referee frames split across two receive buffers can be lost.
- The omni wheel branch (`Mecanum == 0`) of `motion_decomposition` is missing a closing parenthesis on wheel 1, so it will not compile. No `Robot_ID` selects it.
- Values are truncated to integers: `CAP_C` as `(60/9)` or `(55/9)` gives 6, `F405.Yaw_100/100` drops fractions of a degree, and `init_delta_pitch` is a `short` that receives values such as -2.11.
- The gimbal SD log is useless as written: `OFFLINE` and `ONLINE` are both defined as 0 in `F405_Gimbal/SD/SDCardTask.h`. With no card, that task also retries `SD_Init()` forever with no delay.
- License is GPL-3.0. I saw 45 of 240 text files, some cut. Most of the power limiting code, gimbal PID, shooter, heat limit and Kalman filter code was not visible, so this tour cannot confirm how they work.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
