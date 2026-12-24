# Code tour: RP_HERO: two-board mecanum hero firmware, RobotPilots (Shenzhen University), RM2023

<!-- source: https://github.com/WilliamGwok/RP_HERO -->
<!-- section: embedded/robot-code -->
<!-- about: Two-board STM32F4 firmware for RobotPilots' RM2023 mecanum hero: chassis, gimbal and shooter control, referee data relay, operator UI, and a practice outpost prop. -->

Keil C firmware with FreeRTOS for two STM32F4 boards on a mecanum hero. `HeroMaster` runs chassis, gimbal and shooter. `HeroSlave` relays referee data, talks to the supercapacitor and draws the UI. `Outpost` drives a practice outpost prop. The README calls it real robot code; not every file was visible for this tour.

[Repository](https://github.com/WilliamGwok/RP_HERO) · RobotPilots (Shenzhen University) · 2023 · license: not stated · commit `5f50fab` of 2024-12-04

## How it runs

1. Start-up, `HeroMaster/Core/Src/main.c`: sets 168 MHz, pulls PB14 low, loops on `BMI_Init()` until the IMU answers, sets up CAN, UART and watchdog, then calls `Device_Init()`, `Driver_Init()` and starts FreeRTOS.
2. Input, `HeroMaster/Application/Tasks/my_tasks.c`: `Task_H1` runs remote control, referee and vision ticks; `Task_H2` runs `imu_update()` and `Hero_Heartbeat()`. Both loop with `osDelay(1)`, about 1 ms.
3. CAN receive, `HeroMaster/Application/Configs/config_can.c`: `CAN1_rxDataHandler` and `CAN2_rxDataHandler` run in the interrupt, pass motor feedback to each `motor_t` and copy referee data from IDs 0x100 to 0x102 into `My_Judge`.
4. Control loop, `Task_M` in `my_tasks.c`: `Hero_Status_Update()` sets the robot mode, then `My_Gimbal_Work()`, `My_Chassis_Work()` and `My_Launcher_Work()` run. `My_Vision_Transmit()` runs on every sixth pass.
5. Gimbal, `HeroMaster/Application/Modules/my_gimbal.c`: modes `G_Sleep`, `G_Init`, `G_Imu`, `G_Mec`, `G_Auto`. Cascaded PID drives yaw and pitch. `G_Auto` takes vision angles only if vision is online and `capture_Y_O_N` is 1.
6. Chassis, `HeroMaster/Application/Modules/my_chassis.c`: turns sticks or WASD into front, right and rotation targets. In `Imu_Mode` travel is rotated by the gimbal yaw offset, and the chassis follows the gimbal (`C_S_follow`) or spins (`C_S_top`).
7. Wheels, `HeroMaster/Application/Supports/rp_chassis.c`: `Chassis_Work()` does mecanum kinematics, wheel speed PID, a straight-line correction and `Chassis_Power_Limit()`, then fills `can1_0x200_send_buff`.
8. Output, end of `Task_M` in `my_tasks.c`: sends motor frames 0x1FF and 0x200 on both CAN buses, calls `My_Slave_Transmit_Task()` for the lower board and refreshes the watchdog.
9. Lower board, `HeroSlave/User/configs/config_judge.c`: `judge_update()` stores referee packets, forwards power, heat, status and shot data to the upper board, and sends 0x2E and 0x2F to the supercapacitor on CAN2.
10. UI, `HeroSlave/User/tasks/tasks.c`: `Control_Task` calls `tick_task()` in `HeroSlave/User/rpui/my_judge.c` every 12 passes. It cycles through 8 slots of shapes and text, sent through `huart4`.

## Read in this order

| File | What is there |
|---|---|
| [`README_ENG.md`](https://github.com/WilliamGwok/RP_HERO/blob/5f50fab0696b40e54d05bcebf9e216a4eecd5a38/README_ENG.md) | English README, linked from the top of the Chinese one. The repository root also holds a PDF season review with tuning lessons (its file name is in Chinese). |
| [`HeroMaster/Application/Tasks/my_tasks.c`](https://github.com/WilliamGwok/RP_HERO/blob/5f50fab0696b40e54d05bcebf9e216a4eecd5a38/HeroMaster/Application/Tasks/my_tasks.c) | The three upper board tasks. Best starting point: it shows the call order of everything else. |
| [`HeroMaster/Core/Src/main.c`](https://github.com/WilliamGwok/RP_HERO/blob/5f50fab0696b40e54d05bcebf9e216a4eecd5a38/HeroMaster/Core/Src/main.c) | Start-up order, clock settings and the blocking IMU check. |
| [`HeroMaster/Application/Hardwares/`](https://github.com/WilliamGwok/RP_HERO/tree/5f50fab0696b40e54d05bcebf9e216a4eecd5a38/HeroMaster/Application/Hardwares) | Motor tables for chassis, gimbal and shooter: bus, motor type and CAN ID of all 10 motors. |
| [`HeroMaster/Application/Configs/`](https://github.com/WilliamGwok/RP_HERO/tree/5f50fab0696b40e54d05bcebf9e216a4eecd5a38/HeroMaster/Application/Configs) | CAN receive routing, UART buffer sizes, IMU filter values, key hold times. |
| [`HeroMaster/Application/Modules/my_chassis.c`](https://github.com/WilliamGwok/RP_HERO/blob/5f50fab0696b40e54d05bcebf9e216a4eecd5a38/HeroMaster/Application/Modules/my_chassis.c) | Chassis modes, operator input, gimbal following, spinning. Speeds are in `my_chassis.h`. |
| [`HeroMaster/Application/Modules/my_gimbal.c`](https://github.com/WilliamGwok/RP_HERO/blob/5f50fab0696b40e54d05bcebf9e216a4eecd5a38/HeroMaster/Application/Modules/my_gimbal.c) | Gimbal modes, PID gains, 180 degree head swap, auto-aim targets. Centre angles and limits are in `my_gimbal.h`. |
| [`HeroMaster/Application/Modules/`](https://github.com/WilliamGwok/RP_HERO/tree/5f50fab0696b40e54d05bcebf9e216a4eecd5a38/HeroMaster/Application/Modules) | Remaining modules: robot mode logic, shooter, vision, referee data, link to the lower board. Their source was not visible for this tour. |
| [`HeroMaster/Application/Supports/motor.c`](https://github.com/WilliamGwok/RP_HERO/blob/5f50fab0696b40e54d05bcebf9e216a4eecd5a38/HeroMaster/Application/Supports/motor.c) | Motor package: feedback decoding, PID, online check, stall detection. Types are in `motor_def.h`. |
| [`HeroMaster/Application/Supports/rp_chassis.c`](https://github.com/WilliamGwok/RP_HERO/blob/5f50fab0696b40e54d05bcebf9e216a4eecd5a38/HeroMaster/Application/Supports/rp_chassis.c) | Mecanum kinematics, wheel PID and power limit. Usage notes (Chinese) are in `rp_chassis.h`. |
| [`HeroMaster/Application/Protocols/`](https://github.com/WilliamGwok/RP_HERO/tree/5f50fab0696b40e54d05bcebf9e216a4eecd5a38/HeroMaster/Application/Protocols) | Remote control decoding (`remote_potocol.c`) and CRC8/CRC16. Other files were not visible. |
| [`HeroSlave/User/configs/`](https://github.com/WilliamGwok/RP_HERO/tree/5f50fab0696b40e54d05bcebf9e216a4eecd5a38/HeroSlave/User/configs) | Lower board routing: `config_can.c` decodes upper board and supercapacitor frames, `config_judge.c` handles referee packets. |
| [`HeroSlave/User/protocols/cap_protocol.c`](https://github.com/WilliamGwok/RP_HERO/blob/5f50fab0696b40e54d05bcebf9e216a4eecd5a38/HeroSlave/User/protocols/cap_protocol.c) | Supercapacitor CAN messages: 0x2E and 0x2F out, 0x030 in. |
| [`HeroSlave/User/rpui/my_judge.c`](https://github.com/WilliamGwok/RP_HERO/blob/5f50fab0696b40e54d05bcebf9e216a4eecd5a38/HeroSlave/User/rpui/my_judge.c) | The UI code that `tasks.c` calls: drawing helpers, frame packing and the drawing schedule. |
| [`HeroSlave/User/rpui/UI.c`](https://github.com/WilliamGwok/RP_HERO/blob/5f50fab0696b40e54d05bcebf9e216a4eecd5a38/HeroSlave/User/rpui/UI.c) | A second UI version that sends through UART5 from `Up_Data()`. No visible file calls it, although the README links to it. |
| [`Outpost/USER/`](https://github.com/WilliamGwok/RP_HERO/tree/5f50fab0696b40e54d05bcebf9e216a4eecd5a38/Outpost/USER) | Outpost prop: one motor with feedback ID 0x204 on CAN1. `control_task.c` calls `armer_init()` and `armer_control()`. |

## To run it on your robot

- Motor IDs, `Hardwares/*.h`: CAN1 has wheels 0x201 to 0x204, feeder wheel 0x207, yaw 0x208. CAN2 has a second launch motor (RM2006) 0x202, pitch 0x205, friction wheels 0x206 and 0x207. Wheel IDs are repeated in `config_can.h`; change both.
- Chassis size, `rp_chassis.c`: `rotate_ratio_f` 6.63 and `wheel_rpm_ratio` 2.42 match 432 mm wheelbase, 329 mm track, 150 mm wheels and 19:1 reduction. The size macros are not used in the maths, so recalculate both numbers by hand.
- Gimbal centre and travel, `my_gimbal.h`: `GIMBAL_YAW_MIDDLE_ANGLE` 5000 and `GIMBAL_PITCH_MIDDLE_ANGLE` 4595 are encoder counts for one robot. Pitch limits are +730/-450 counts and +38/-25 degrees. Measure your own.
- PID gains: wheel speed gains are in `wheels_speed_param` (`my_chassis.c`), and eight gimbal sets are at the top of `my_gimbal.c`. Inner gimbal gains are negative, so check motor direction before enabling output.
- Speeds, `my_chassis.h`: `CHASSIS_MAX_SPEED` 8000 is halved and `CHASSIS_TOP_SPEED` 3200 divided by 10 in `My_Chassis_Control()`: about 4 m/s and 320 deg/s by the wheel ratios. Accelerate doubles spin, and travel only with keyboard control.
- Board, `main.c` and `can.c`: the PLL settings need a 25 MHz crystal. CAN1 is PD0/PD1 and CAN2 is PB5/PB6, both at 1 Mbit/s. The IMU I2C pins are PB13 and PB15. Set these again in CubeMX for another board.
- Board link: `HeroSlave/User/configs/config_can.c` expects 0x0FF and 0x0FE from the upper board on CAN1; `HeroMaster/Application/Configs/config_can.c` expects 0x100 to 0x102 back. Keep these IDs free.
- Referee system: the UI code follows serial protocol appendix V1.3. Check command IDs and packet lengths against the current season. `client_info_update()` in the lower board's `my_judge.c` only accepts robot IDs 1 and 101.

## Worth reusing

- `motor.c`, `motor.h`, `motor_def.h`: one interface for GM6020, RM3508 and RM2006 with PID, multi-turn angle and stall check. Needs only the STM32 HAL headers; you send the CAN frames.
- `rp_chassis.c`: mecanum kinematics and buffer-energy power limit. Needs the motor package. Also tied to `my_chassis.h`, `math_support.h`, `drv_can.h` and `config_can.h`; untangle these first.
- Drawing helpers in `HeroSlave/User/rpui/my_judge.c` (`draw_line`, `draw_arc`, `client_send_seven_graphic` and others): build referee UI frames. Need `crc8.c`, `crc16.c` and a UART.
- `crc8.c` and `crc16.c`: table-based checksums for referee system frames, with append and verify functions. No dependency beyond the HAL header.
- `remote_potocol.c`: decodes the 18-byte remote control frame into sticks, switches, mouse and keys. Needs the `rc_base_info_t` type from `remote.h`, and `math_support.h`.
- `cap_protocol.c`: example of sending referee power data to a supercapacitor board and reading its voltage, current and fault bits. Fits only a board that uses the same messages.

## Watch out

- `Chassis_Power_Limit()` tests the constant `CHASSIS_POWER_LIMIT_ON`, so the on/off setting does nothing. It also reads the buffer through a pointer that stays null until the first referee data arrives.
- `Chassis_Speed_Limit()` runs after wheel speeds are calculated, so it does not limit them. `Chassis_Init()` also swaps the two defaults: `speed_max` gets 12000 and `output_max` gets 8000.
- `main.c` waits forever if the IMU does not answer, before the watchdog starts. These lines sit outside the CubeMX user code blocks, so regenerating the project deletes them.
- In `C_M_special` with keyboard control, `front_hub` is overwritten before `right_hub` uses it, so the rotation is wrong when the gimbal is off centre. The remote control branch is correct.
- The straight-line correction in `Chassis_Pid_Calculating()` compares targets in chassis units with measured motor rpm. The scales differ by about 2.42 for travel and 16 for rotation, so the correction can push the wrong way.
- Motor loss: `motor_class_init()` starts the counter at 0, so a missing motor reads as online for the first 100 heartbeats. `My_Chassis_Offline()` is empty. Test remote control loss yourself; that code was not visible.
- UI rate: the comment in `HeroSlave/User/tasks/tasks.c` says at most 30 Hz, but the counter fires every 12 passes of `osDelay(1)`, up to about 80 times a second. The author points to his Priority_UI fork as the newer UI.
- No license is stated, so ask the author before reusing code. Comments are in Chinese, and `__packed` with the `MDK-ARM` folders ties the project to Keil.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
