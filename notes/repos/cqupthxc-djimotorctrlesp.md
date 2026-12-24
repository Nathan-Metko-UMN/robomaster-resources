# DJIMotorCtrlESP: ESP32 Arduino library for DJI motors, team HXC (CQUPT)

<!-- source: https://github.com/CQUPTHXC/DJIMotorCtrlESP -->
<!-- section: embedded/drivers -->
<!-- about: ESP32 Arduino library from team HXC for speed and position control of DJI M3508, M2006 and GM6020 motors over CAN, with ESP-IDF support files. -->

C++ library by team HXC of Chongqing University of Posts and Telecommunications that drives M3508, M2006 and GM6020 motors over CAN from an ESP32. It provides closed-loop speed and position control. It is a motor driver only, not robot firmware. The README describes V2.4.0.

[Repository](https://github.com/CQUPTHXC/DJIMotorCtrlESP) · C++ · HXC (Chongqing University of Posts and Telecommunications) · license: GPL-3.0 · last change 2025-12-15 · **[Code tour](../code-tours/cqupthxc-djimotorctrlesp.md)**

## What you need

- ESP32-series chip (exact models not listed)
- One external CAN transceiver (part not named)
- DJI M3508, M2006 or GM6020 motors
- Arduino framework for ESP32
- PlatformIO, which pulls in HXC_CAN as a dependency from V2.4.0
- HXC_CAN module, added by hand if the library is copied into `lib`
- ESP-IDF as an alternative, using `IDFCompatible/`

## Build and run

1. Add the library to an ESP32 Arduino project. If you copy the repository into `lib`, also add the HXC_CAN module (required from V2.4.0).
2. Include `DJIMotorCtrlESP.hpp` and `HXC_TWAI.hpp`.
3. Create the bus with your transceiver pins, for example `HXC_TWAI CAN_BUS(8, 18);` (TX, then RX).
4. Create motor objects with the bus and motor ID, for example `M3508_P19 motor1(&CAN_BUS, 1);` or `GM6020 motor2(&CAN_BUS, 2);`.
5. In `setup()`, call `CAN_BUS.setup()` before using any motor.
6. Optionally set gains with `set_speed_pid(...)` and `set_location_pid(...)`. Arguments are Kp, Ki, Kd, dead zone, then maximum current or maximum speed.
7. Call `setup()` on each motor, then command it with `set_speed(200)`, `set_location(...)` or, on the GM6020, `set_angle(180.0)`.
8. For ESP-IDF, copy the files from `IDFCompatible/` into the project and add them to the build.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/CQUPTHXC/DJIMotorCtrlESP/blob/main/README.md) | Usage order, API reference, control diagram and sample code (Chinese text) |
| [`examples/`](https://github.com/CQUPTHXC/DJIMotorCtrlESP/tree/main/examples) | Example programs |
| [`include/`](https://github.com/CQUPTHXC/DJIMotorCtrlESP/tree/main/include) | Library headers |
| [`src/`](https://github.com/CQUPTHXC/DJIMotorCtrlESP/tree/main/src) | Library source |
| [`IDFCompatible/`](https://github.com/CQUPTHXC/DJIMotorCtrlESP/tree/main/IDFCompatible) | Files for using the library in ESP-IDF |
| [`library.json`](https://github.com/CQUPTHXC/DJIMotorCtrlESP/blob/main/library.json) | PlatformIO package manifest |
| [`library.properties`](https://github.com/CQUPTHXC/DJIMotorCtrlESP/blob/main/library.properties) | Arduino library manifest |
| [`LICENSE`](https://github.com/CQUPTHXC/DJIMotorCtrlESP/blob/main/LICENSE) | GPL-3.0 text |

## Good to know

- Closed-loop control and current sending both default to 1000 Hz. `set_control_frequency()` changes the control loop rate.
- `M3508_P19` and `M2006_P36` report and accept speed at the gearbox output. For an M3508 or M2006 without its gearbox, use the base class `DJI_MOTOR`.
- Motor IDs are documented as 1 to 8, but the internal bus table has only 7 GM6020 slots beside 8 general ones. The README says calling the internal classes directly is unsafe.
- Other features: multi-turn position, online check, acceleration setting, current limit, and a user function that maps position to current. `GM6020` adds an angle offset and a choice of turn direction.
- You can register a callback per CAN address for other devices on the bus. To use a different CAN interface, write a class that inherits from `HXC_CAN`.
- README slips: one sample uses `M2006_P19` although the documented class is `M2006_P36`, and a comment labels the speed PID call as position. Misspelled names such as `set_max_curunt` are how the API is documented.
- The README does not state units for `set_speed` or `set_location`. It also gives no wiring diagram, PID tuning advice, default gains, measured performance or supported framework versions.
- Licensed under GPL-3.0. Check its source-sharing terms before including the library in code you distribute.
- The README badges point to `qingmeijiupiao/DJIMotorCtrlESP`, so that account may hold another copy. Compare the two before choosing one.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
