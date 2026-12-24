# 24_Wolf_4Wheel_Infantry: STM32 firmware for a swerve infantry, 2024 season

<!-- source: https://github.com/REALGSY/24_Wolf_4Wheel_Infantry -->
<!-- section: embedded/robot-code -->
<!-- about: 2024 STM32 and FreeRTOS firmware in C for a swerve infantry, with separate Keil projects for chassis and gimbal; hardware models are not documented and no license is declared. -->

C firmware for a RoboMaster infantry with four swerve modules, published by GitHub user REALGSY. It has two separate STM32 projects, one for the chassis and one for the gimbal. The author describes it as 2024 competition code kept for archive, review and reference.

[Repository](https://github.com/REALGSY/24_Wolf_4Wheel_Infantry) · C · 2024 · license: not stated · last change 2026-06-01 · **[Code tour](../code-tours/realgsy-24-wolf-4wheel-infantry.md)**

## What you need

- STM32 main controllers for chassis and gimbal (models not stated)
- ST-Link programmer
- Keil MDK-ARM (version not stated)
- STM32CubeMX (version not stated)
- FreeRTOS and STM32 HAL drivers, listed as folders inside the projects
- CAN motors and an IMU (models not stated)
- Remote controller (model not stated; channel mapping must be set)

## Build and run

1. Clone: `git clone https://github.com/REALGSY/24_Wolf_4Wheel_Infantry.git`
2. Check which main controller model each project targets before flashing; the README does not name them.
3. Open the chassis project from `Chassis/GOODFOLLOW/MDK-ARM` in Keil MDK.
4. Open the gimbal project from `Head/DJI_CIMU/MDK-ARM` in Keil MDK.
5. Set serial ports, CAN bus assignment, motor models and IDs, remote controller channels, IMU mounting direction and gimbal zero for your robot.
6. Set wheel track, wheelbase, swerve module mounting direction and power limit parameters.
7. Build each project and flash it to its own board with ST-Link.
8. Check CAN, serial and power wiring, then do the first run with the robot raised off the ground in case motor directions or PID values are wrong.

## Where things are

| Path | What is there |
|---|---|
| `Chassis/GOODFOLLOW/MDK-ARM` | Keil project for the chassis board |
| `Chassis/GOODFOLLOW/Apps/Chassis_control.c` | Swerve chassis motion control |
| `Chassis/GOODFOLLOW/Apps/Power_control.c` | Chassis power control |
| `Chassis/GOODFOLLOW/Apps/Robot_control.c` | Overall robot control logic |
| `Chassis/GOODFOLLOW/Apps/Cloud_control.c` | Coordination between gimbal and chassis |
| `Chassis/GOODFOLLOW/Apps/Control_Vision.c` | Vision control interface |
| `Chassis/GOODFOLLOW/Apps/DevicesCheck.c` | Device status checks |
| `Chassis/GOODFOLLOW/Apps/RMClient_UI.c` | Drawing of the operator client UI |
| `Chassis/GOODFOLLOW/Task` | FreeRTOS tasks: CAN messages, robot control, IMU, device checks, UI, host communication |
| `Head/DJI_CIMU/MDK-ARM` | Keil project for the gimbal board |
| `Head/DJI_CIMU/Apps` | Gimbal control and shooter modules |
| `Head/DJI_CIMU/Task` | FreeRTOS tasks for the gimbal board |

## Good to know

- Control is split between two boards that exchange data. The chassis side handles swerve motion, gimbal following, power limit and offline detection; the gimbal side handles yaw and pitch, IMU attitude, shooter and the auto-aim link.
- Shooter code is listed in both projects: `Shot.c` in `Chassis/GOODFOLLOW/Apps` and a shooter module in `Head/DJI_CIMU/Apps`. The README does not say how the work is divided, so check both.
- The README gives no board models, motor models, wiring diagram, CAN ID table or tool versions. Expect to recover these from the source code and project files.
- The README does not explain the swerve kinematics, the power limit method or the PID tuning, and it reports no test or match results.
- Motor ID, serial port or CAN changes must be made consistently in both the initialization code and the task code.
- The referee system and vision module protocols must be adapted to your setup. The README does not document either message format.
- The vision item is a communication interface only; the README does not mention any auto-aim detection software in this repository.
- No open-source license is declared. The README says the code is only for study, exchange and RoboMaster technical reference, so ask the author before reusing it.
- The README does not name a university or team. No mechanical or circuit design files are mentioned.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
