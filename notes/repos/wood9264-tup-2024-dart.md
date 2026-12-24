# TUP_2024_Dart: dart launcher firmware with serial-screen tuning, TUP, season 2024

<!-- source: https://github.com/Wood9264/TUP_2024_Dart -->
<!-- section: embedded/dart-drone-control -->
<!-- about: TUP's 2024 dart launcher firmware for the RoboMaster C board (C++, HAL, FreeRTOS), with per-dart speed and yaw settings edited on a serial touch screen. -->

Embedded control code for the 2024 dart launcher of team TUP (Shenyang Aerospace University). It drives four friction wheels, yaw, a loading pusher and a turntable holding four darts, and talks to a touch screen for tuning and monitoring. Operation is documented in detail; the tuning, wiring and design sections are empty.

[Repository](https://github.com/Wood9264/TUP_2024_Dart) · C · TUP (Shenyang Aerospace University) · 2024 · license: not stated · last change 2025-07-03

## What you need

- RoboMaster Development Board Type C (STM32F407IGH6)
- 5x RoboMaster M3508: four friction wheels (rotor-side drive) and one yaw
- 1x RoboMaster GM6020 (turntable) and 1x M2006 (loading pusher)
- TJC (Taojingchi) T1 series 4.3 inch IPS capacitive serial screen
- RoboMaster red-dot laser for aiming, and a contact switch at the bottom of the pusher travel
- Remote controller with two sticks and two 3-position switches
- Keil uVision V5.29.0.0, or VS Code 1.93.1 with Keil Assistant 1.7.0
- Ozone V3.30a for debugging
- STM32 HAL and FreeRTOS

## Build and run

1. Build and flash: the README gives no steps. The Keil files should be in `MDK-ARM/`; `ozone.jdebug` is the Ozone debug project.
2. Load the companion screen program onto the TJC screen (see `serial_screen_project/`) and connect it to the C board by UART at 115200 baud, 8 data bits, 1 stop bit, no parity.
3. Set motor IDs. CAN1: friction wheels 1 to 4 (left front, right front, left rear, right rear). CAN2: yaw M3508 ID 1, GM6020 ID 1, M2006 ID 6.
4. Turn on the remote with both switches down (zero-force mode), then power the launcher.
5. Both switches middle: sticks down-left and down-right auto-calibrate the pusher. If it reaches the bottom and does not move back up, leave calibration mode at once: the contact switch circuit has a fault.
6. Left switch down, right middle: move yaw with the left stick until the laser is on the outpost. Then both switches middle, sticks up-right and up-left, to store yaw zero.
7. Enter friction wheel speed and yaw offset for each dart on the screen, then press refresh to confirm the board stored them. Left switch down, right up, sticks up-right and up-left: initialize from dart 1.
8. Check the warning page is empty. Manual (left middle, right up): first start the wheels in initialization with sticks up-left and up-right. Auto (both up) starts them itself. Left stick up-left fires one dart; hold to keep firing.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Wood9264/TUP_2024_Dart/blob/dev/README.md) | Operating modes, stick commands, screen pages, parts list, motor IDs and serial protocol (Chinese) |
| [`Tasks/`](https://github.com/Wood9264/TUP_2024_Dart/tree/dev/Tasks) | C++ application layer: system, revolver (friction wheels and yaw), load, screen, monitor and detect tasks |
| [`serial_screen_project/`](https://github.com/Wood9264/TUP_2024_Dart/tree/dev/serial_screen_project) | Project for the TJC serial screen |
| [`BSP/`](https://github.com/Wood9264/TUP_2024_Dart/tree/dev/BSP) | Board support package for the C board |
| [`Hardware/`](https://github.com/Wood9264/TUP_2024_Dart/tree/dev/Hardware) | Probably the drivers for the launcher's modules, which the README calls the Modules layer |
| [`Math/`](https://github.com/Wood9264/TUP_2024_Dart/tree/dev/Math) | Filters and controllers, despite the folder name |
| [`algorithm/`](https://github.com/Wood9264/TUP_2024_Dart/tree/dev/algorithm) | Math algorithms, including AHRS and Mahony |
| [`MDK-ARM/`](https://github.com/Wood9264/TUP_2024_Dart/tree/dev/MDK-ARM) | Keil uVision project folder |
| [`hero_test_1.ioc`](https://github.com/Wood9264/TUP_2024_Dart/blob/dev/hero_test_1.ioc) | STM32CubeMX pin and peripheral configuration |
| [`ozone.jdebug`](https://github.com/Wood9264/TUP_2024_Dart/blob/dev/ozone.jdebug) | Ozone debugger project |

## Good to know

- Each dart has its own friction wheel speed and yaw offset for outpost and base, 16 values in total. In manual mode, both sticks down-left target the outpost, both down-right the base. Entering shoot mode or its initialization submode resets the target to the outpost.
- Firing does not use referee system serial data. The team chose this to avoid problems from delayed data.
- Interlocks: the turntable cannot turn while the pusher is in the dart holder, the pusher cannot advance unless an empty slot is aligned, and neither moves before the pusher is calibrated.
- Zero-force mode is an emergency stop only while the program is running normally. If the firmware faults and the motors run away, cut the power.
- Ticking too many monitored values can crash the screen to white with a stack error. Power-cycle the screen to recover. Ticked values update at 1.25 Hz.
- A dart index stuck at -1, or 99999 in every offset field, means the screen receives nothing from the C board. Check the wiring between them.
- The README has headings for wiring rules, program design and parameter tuning with no text under them. It gives no accuracy, spread or muzzle speed results.
- The code is built on the team's older 2023 C++ framework. The authors say the low-level BSP and device code is not ideally structured and some folders are misnamed.
- No license is stated, so ask the authors before reusing the code. For another launcher, expect to change motor IDs, calibration and the dart settings.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
