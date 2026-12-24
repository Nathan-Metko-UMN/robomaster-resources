# OSU_Robomaster_Embedded_Dev: robot firmware, Ohio State University, 2019

<!-- source: https://github.com/tony3641/OSU_Robomaster_Embedded_Dev -->
<!-- section: embedded/robot-code -->
<!-- about: Ohio State University's 2019 C firmware for infantry, hero, engineer and sentry robots, with TX2 auto-aim over CAN and a Chinese development log but no build instructions. -->

C firmware from Ohio State University's 2019 season, with separate project folders for infantry, hero, engineer and sentry. The July 23, 2019 log entry calls it fully functional; a first chassis power limiter followed a day later. The README is only a dated development log in Chinese.

[Repository](https://github.com/tony3641/OSU_Robomaster_Embedded_Dev) · C · The Ohio State University · 2019 · license: not stated · last change 2019-09-19

## What you need

- RoboMaster development board (schematic and component location drawings are in the repository; exact model not stated)
- C620 ESC (demo project and manual included)
- GM6020 motor (demo project and manual included)
- NVIDIA TX2 onboard computer with a camera on the gimbal, for auto-aim over CAN
- DBUS remote control receiver, plus keyboard and mouse control
- Manuals for the M3508 motor, M2006 motor and C610 ESC are included; which robots use them is not stated

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/tony3641/OSU_Robomaster_Embedded_Dev/blob/master/README.md) | Development log in Chinese, January 30 to July 24, 2019, newest entry first |
| [`OSU_RoboMaster_Embeded_Infantry_#5/`](https://github.com/tony3641/OSU_Robomaster_Embedded_Dev/tree/master/OSU_RoboMaster_Embeded_Infantry_%235) | Infantry firmware, robot 5; a second folder with the suffix " - Copy" also exists |
| [`OSU_RoboMaster_Embeded_Infantry_#3/`](https://github.com/tony3641/OSU_Robomaster_Embedded_Dev/tree/master/OSU_RoboMaster_Embeded_Infantry_%233) | Infantry firmware, robot 3 |
| [`OSU_RoboMaster_Embeded_Infantry_#4/`](https://github.com/tony3641/OSU_Robomaster_Embedded_Dev/tree/master/OSU_RoboMaster_Embeded_Infantry_%234) | Infantry firmware, robot 4 |
| [`OSU_RoboMaster_Embeded_Hero_#1/`](https://github.com/tony3641/OSU_Robomaster_Embedded_Dev/tree/master/OSU_RoboMaster_Embeded_Hero_%231) | Hero firmware, robot 1 |
| [`OSU_RoboMaster_Embeded_Hero/`](https://github.com/tony3641/OSU_Robomaster_Embedded_Dev/tree/master/OSU_RoboMaster_Embeded_Hero) | Another hero firmware folder; its relation to the #1 folder is not explained |
| [`OSU_RoboMaster_Embeded_Engineering/`](https://github.com/tony3641/OSU_Robomaster_Embedded_Dev/tree/master/OSU_RoboMaster_Embeded_Engineering) | Engineer firmware |
| [`OSU_RoboMaster_Embeded_Guard/`](https://github.com/tony3641/OSU_Robomaster_Embedded_Dev/tree/master/OSU_RoboMaster_Embeded_Guard) | Sentry firmware |
| [`RM Standard Robot Open Source Code/`](https://github.com/tony3641/OSU_Robomaster_Embedded_Dev/tree/master/RM%20Standard%20Robot%20Open%20Source%20Code) | Standard robot open-source code, also stored as a .rar archive |
| [`power_monitor/`](https://github.com/tony3641/OSU_Robomaster_Embedded_Dev/tree/master/power_monitor) | Power monitor folder; the README does not describe it |
| [`GroupDelayTable.xlsx`](https://github.com/tony3641/OSU_Robomaster_Embedded_Dev/blob/master/GroupDelayTable.xlsx) | Spreadsheet that the May 18, 2019 log entry says is no longer needed |

## Good to know

- The README gives no build, flashing, wiring or configuration steps, and does not name the toolchain or say which robot folder is the most current.
- Auto-aim: the TX2 sends target data to the robot over CAN. The gimbal target combines delayed vision data with the encoder reading from the same earlier moment, computed in a separate thread in `user_task.c`.
- Vision delay was a major problem: about 200 ms on April 23, 2019 and about 190 ms on April 24. The team chose a Butterworth IIR filter with 50 ms group delay, after trying a Chebyshev II low-pass filter.
- A fourth-order Kalman filter and the spinning mode were finished on May 7, 2019, and target prediction was logged as complete on May 11. Shaking when auto-aim turned on was fixed on May 18 by adding a delay.
- In the July 23 version, with the upper-right remote switch in the middle, the right mouse button toggles manual mode (encoder feedback) and auto-aim mode (gyroscope feedback). F, V, C and B move the aim point by 5 per press; no unit is given.
- The July 24 version ramps the chassis up and down within 1 second. Its power limiter is labeled alpha, and no power measurements are given.
- On May 18 the engineer arm control program was written but not yet called, and the hero's pneumatic cannon GPIO code was untested. The log does not mention either again by name.
- A full chip erase allows the gyroscope to be recalibrated. A small bug found during an erase in May 2019 is never logged as fixed. In April, a loose DBUS connection made the chassis drop out at random.
- No license is stated, so ask the authors before reusing code. The last change was on September 19, 2019.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
