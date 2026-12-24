# SentryUC: STM32F405 sentry robot firmware (Jichuan Zhang, team and season not stated)

<!-- source: https://github.com/zhangjichuan1009-create/SentryUC -->
<!-- section: embedded/robot-code -->
<!-- about: STM32F405 FreeRTOS firmware for a mecanum wheel sentry with sliding mode gimbal control, RLS power limiting, referee UI and a NUC serial link. -->

C++ embedded control firmware for a mecanum wheel sentry by Jichuan Zhang. It covers chassis, gimbal, shooter, power limit, referee system, supercapacitor and a serial link to an onboard NUC. Auto-aim and navigation code for the NUC is not in the file list.

[Repository](https://github.com/zhangjichuan1009-create/SentryUC) · C++ · license: GPL-3.0 · last change 2026-05-02

## What you need

- Main controller: STM32F405RG
- Chassis motors: DJI M3508 with mecanum wheels
- Feeder wheel motor: DJI M2006
- Gimbal motors: Damiao DM-J series direct drive or DJI M6020
- IMU: HI226 or CH010 (IMU601 parsing also listed)
- Power meter module; supercapacitor for the charge management feature
- Onboard computer: NUC on a serial port; DR16 remote receiver
- PC tools: Visual Studio, VisualGDB plugin, ARM toolchain (versions not given)
- Software base: STM32 HAL and FreeRTOS; ST-Link or J-Link for flashing

## Build and run

1. Install Visual Studio with the VisualGDB plugin and set up the matching ARM toolchain.
2. Open `FreeRTOS.sln` and build the `Debug` or `Release` configuration.
3. Check the chassis motor IDs against the enums in `STM32F405/motor.h`.
4. Adjust the gimbal PID or sliding mode parameters in `STM32F405/control.cpp`.
5. Connect the board through ST-Link or J-Link and flash it from VisualGDB.

## Where things are

| Path | What is there |
|---|---|
| [`STM32F405/control.cpp`](https://github.com/zhangjichuan1009-create/SentryUC/blob/master/STM32F405/control.cpp) | Robot state machine and main control logic; gimbal tuning values |
| [`STM32F405/taskslist.cpp`](https://github.com/zhangjichuan1009-create/SentryUC/blob/master/STM32F405/taskslist.cpp) | FreeRTOS tasks: motor update, CAN send, control loop, data decoding |
| [`STM32F405/PowerLimiter.cpp`](https://github.com/zhangjichuan1009-create/SentryUC/blob/master/STM32F405/PowerLimiter.cpp) | Chassis power limit with recursive least squares (RLS) estimation |
| [`STM32F405/slidingmodec.cpp`](https://github.com/zhangjichuan1009-create/SentryUC/blob/master/STM32F405/slidingmodec.cpp) | Sliding mode controller |
| [`STM32F405/motor.cpp`](https://github.com/zhangjichuan1009-create/SentryUC/blob/master/STM32F405/motor.cpp) | DJI motor wrapper and closed-loop control; IDs are in motor.h |
| [`STM32F405/DMmotor.cpp`](https://github.com/zhangjichuan1009-create/SentryUC/blob/master/STM32F405/DMmotor.cpp) | Damiao motor driver |
| [`STM32F405/nuc.cpp`](https://github.com/zhangjichuan1009-create/SentryUC/blob/master/STM32F405/nuc.cpp) | Serial protocol to the NUC for auto-aim and navigation |
| [`STM32F405/judgement.cpp`](https://github.com/zhangjichuan1009-create/SentryUC/blob/master/STM32F405/judgement.cpp) | Referee system parsing and custom operator UI drawing |
| [`STM32F405/imu.cpp`](https://github.com/zhangjichuan1009-create/SentryUC/blob/master/STM32F405/imu.cpp) | Decoding for several IMU models |
| [`STM32F405/supercap.cpp`](https://github.com/zhangjichuan1009-create/SentryUC/blob/master/STM32F405/supercap.cpp) | Supercapacitor communication |
| [`STM32F405/can.cpp`](https://github.com/zhangjichuan1009-create/SentryUC/blob/master/STM32F405/can.cpp) | CAN bus send and receive setup |
| [`STM32F405/RC.cpp`](https://github.com/zhangjichuan1009-create/SentryUC/blob/master/STM32F405/RC.cpp) | Remote control data handling |

## Good to know

- The power limiter reads chassis motor current and speed, estimates friction and resistive loss online with RLS, predicts power, then scales motor current down to stay under the limit.
- In `AUTO` mode the gimbal follows target angles from the NUC. With no target detected, it sweeps using `AUTOMATION::autoScan`.
- Chassis modes are spinning, follow, independent and navigation. The gimbal logic includes angle limits and cable wrap protection, and the shooter reverses the feeder wheel when it detects a jam.
- The README gives no wiring diagram, pin map, CAN ID table, NUC packet format or measured results. Expect to get these details from the source.
- The documented build depends on Visual Studio with VisualGDB. No CMake, Makefile, Keil or CubeMX project appears in the file list.
- The repository root holds 10 zip files, several named as numbered copies of the STM32F405 folder. Their contents are not explained; the README points to the unpacked `STM32F405/` folder as the core code.
- A separate vehicle overview document with a Chinese file name sits in the root. Its text was not available for this note.
- To use it on another robot, check at least the motor IDs, gimbal parameters and IMU model.
- License is GPL-3.0. The repository was created and last changed on 2026-05-02, while the README says last updated 2025.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
