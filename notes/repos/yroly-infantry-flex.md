# Infantry_Flex: two-board firmware for a mecanum infantry with extending legs, 2026

<!-- source: https://github.com/Yroly/Infantry_Flex -->
<!-- section: embedded/robot-code -->
<!-- about: 2026 mecanum infantry firmware with basic extending-leg control: STM32F407 gimbal and STM32H723 chassis boards on FreeRTOS, with no build, wiring or tuning guide. -->

Embedded control firmware for a 2026 season mecanum wheel infantry with extending legs, titled "AT Infantry"; the school is not named. One board runs the gimbal and shooter, a second runs the chassis. Core control is in place, but the leg control is only a basic framework and the project was still in development.

[Repository](https://github.com/Yroly/Infantry_Flex) · C · 2026 · license: not stated · last change 2026-05-23

## What you need

- Gimbal main controller with STM32F407
- Chassis main controller with STM32H723
- BMI088 IMU on both boards
- DM motors and a Unitree device (drivers are in the chassis project; models not stated)
- SBUS remote control receiver
- Mini PC for auto-aim, linked to the gimbal board by USB
- 12-circuit slip ring in the lower position
- Keil MDK-ARM and STM32CubeMX (versions not stated)
- FreeRTOS on both boards

## Where things are

| Path | What is there |
|---|---|
| `Flex_Chassis/Infantry_ws/task/` | Chassis, attitude (INS), UART and buzzer tasks; start here for the chassis |
| `Flex_Chassis/Infantry_ws/agency/` | Chassis control and board-to-board communication logic |
| `Flex_Chassis/Infantry_ws/devices/` | Drivers for the BMI088, DM motors and Unitree device |
| `Flex_Chassis/Infantry_ws/middlewares/` | Remote control, referee system, watchdog and plotter code |
| `Flex_Chassis/Infantry_ws/Algorithm/` | Mahony, Kalman and PID modules |
| `Flex_Chassis/MDK-ARM/` | Keil project for the chassis board |
| [`Flex_Gimbal-3/`](https://github.com/Yroly/Infantry_Flex/tree/master/Flex_Gimbal-3) | One of two numbered gimbal projects; the README describes a single Flex_Gimbal folder with Agency, Components, RM_Lib and MDK-ARM inside |
| [`Flex_Gimbal-4/`](https://github.com/Yroly/Infantry_Flex/tree/master/Flex_Gimbal-4) | Second numbered gimbal project; its difference from Flex_Gimbal-3 is not explained |
| [`2P_Gimbal/`](https://github.com/Yroly/Infantry_Flex/tree/master/2P_Gimbal) | Another gimbal project, not mentioned in the README |
| [`docs/`](https://github.com/Yroly/Infantry_Flex/tree/master/docs) | Project pictures and structure diagrams |

## Good to know

- There are no build, flashing or tuning instructions. Each board has a Keil project in its `MDK-ARM/` folder, but the README lists these guides as still to be written.
- Wiring notes, the communication protocol, module dependencies and chassis kinematics are also listed as missing, so expect to recover them from the code.
- The README describes one `Flex_Gimbal` folder, but the repository has `Flex_Gimbal-3`, `Flex_Gimbal-4` and `2P_Gimbal`. Nothing says which is current or which robot each one fits.
- Gimbal features listed: closed-loop yaw and pitch, centering at startup, normal and auto-aim modes, shooter task, USB exchange with the Mini PC, and a watchdog for offline devices.
- Auto-aim here means the embedded side of the link. The README does not describe any vision software for the Mini PC.
- Autonomous extension of the rear legs is marked done only as a basic control framework. No test results are given.
- The slip ring carries Mini PC, gimbal and shooter power plus CAN.
- Some project folders include build output and third-party library files. The authors advise reading the application folders and task entry points first.
- No license is stated, so ask the authors about reuse terms. The authors present the repository as a season development record and a reference for control structure and two-board communication.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
