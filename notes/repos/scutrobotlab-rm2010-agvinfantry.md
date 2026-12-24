# AGV Infantry: swerve infantry firmware, South China Tiger (SCUT), season 2021

<!-- source: https://github.com/scutrobotlab/RM2010_AGVinfantry -->
<!-- section: embedded/robot-code -->
<!-- about: Keil C++ firmware for South China Tiger's 2021 swerve infantry: gimbal, drive wheel, steering and servo boards, with power control and client UI. -->

Embedded control code for a swerve infantry robot by South China Tiger (South China University of Technology), RoboMaster 2021. Four Keil C++ projects cover the gimbal, drive wheels, steering and a servo board. It was published once, in August 2021.

[Repository](https://github.com/scutrobotlab/RM2010_AGVinfantry) · C · SouthChinaTiger (South China University of Technology) · 2021 · license: Apache-2.0 · last change 2021-08-24 · **[Code tour](../code-tours/scutrobotlab-rm2010-agvinfantry.md)**

## What you need

- 3 STM32F405 boards per the library index (README says STM32F407): gimbal board, current sampling board, chassis main controller
- STM32F103 servo control board
- 4 GM6020 motors for steering
- 4 M3508 motors for the drive wheels
- Supercapacitor
- DR16 remote receiver
- RoboMaster referee system
- Windows 10
- Keil with C++ compilation (version not stated)

## Build and run

1. Open the Keil project in `21AGVinfantryGimbal`, compile as C++, and flash it to the gimbal board.
2. Build `21AGVinfantryChassis` and flash it to the current sampling board, which controls the drive wheels.
3. In `21AGVInfantryCan`, follow the code comments to add or remove the steering angle settings for your chassis; the team's two chassis use different angles.
4. Build `21AGVInfantryCan` and flash it to the chassis main controller, which relays CAN data and controls steering.
5. Build `21AGVinfantryrescue` and flash it to the servo control board.
6. If a project fails to compile because of an SRML library mismatch, copy the `SRML` folder from `21AGVinfantryGimbal` into it and rebuild.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/scutrobotlab/RM2010_AGVinfantry/blob/main/README.md) | Board assignments, folder guide, block diagrams and swerve kinematics images (Chinese) |
| [`21AGVinfantryGimbal/`](https://github.com/scutrobotlab/RM2010_AGVinfantry/tree/main/21AGVinfantryGimbal) | Gimbal board: remote input, pitch, yaw, shooter, auto-aim data link, target speeds sent to the chassis; holds the reference SRML library copy |
| [`21AGVinfantryChassis/`](https://github.com/scutrobotlab/RM2010_AGVinfantry/tree/main/21AGVinfantryChassis) | Current sampling board: drive wheels, power control, client UI, referee, auto-aim and shooting data uplink, target speeds to the CAN board |
| [`21AGVInfantryCan/`](https://github.com/scutrobotlab/RM2010_AGVinfantry/tree/main/21AGVInfantryCan) | Chassis main controller: receives target speeds over CAN, converts them to steering angles and controls the steering motors |
| [`21AGVinfantryrescue/`](https://github.com/scutrobotlab/RM2010_AGVinfantry/tree/main/21AGVinfantryrescue) | Servo control board: holds a servo at its upright angle |
| [`resource/`](https://github.com/scutrobotlab/RM2010_AGVinfantry/tree/main/resource) | Not described in the README; probably the images it uses |
| [`LICENSE`](https://github.com/scutrobotlab/RM2010_AGVinfantry/blob/main/LICENSE) | Apache-2.0 license text |

## Good to know

- Chassis work is split across two boards: one runs wheels, power control and UI, the other only turns received target speeds into steering angles. Both must be flashed and linked by CAN.
- Steering angle values are specific to each chassis. Another robot will need its own values set in the CAN board code.
- The README gives the hardware as STM32F407, while the library index lists STM32F405 for the three main boards. Check the target device in each Keil project before flashing.
- Inside the projects, `RobotTemplate` holds power control, `Algorithm` holds PID and filters, `Devices` holds gyro, referee, DR16 and motor drivers, `Components` holds peripheral wrappers, and `Moudle` (spelled this way) holds infantry functions.
- The kinematics, block diagrams, software architecture and test data are given as images, so this note has no equations or measured results from them.
- The authors list two open improvements: power control, including hardware changes to cut output ripple and gain torque, and faster gimbal response through other control methods.
- The README does not give a Keil version, wiring or pin tables, CAN IDs, PID tuning steps or a flashing tool.
- The Apache-2.0 license allows reuse and modification; keep the license and copyright notices and mark changed files.
- The repository was created and last changed on 2021-08-24, so it shows no later maintenance. Check power limits and referee system protocol against current rules.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
