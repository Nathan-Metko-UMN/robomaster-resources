# G4_Framework: STM32G473VET6 main controller firmware framework (team not stated)

<!-- source: https://github.com/ckq1115/G4_Framework -->
<!-- section: embedded/frameworks -->
<!-- about: Unfinished layered C firmware framework for STM32G473VET6 RoboMaster controllers, with FreeRTOS, motor and referee system drivers, IMU filters and power control. -->

Layered C firmware framework for RoboMaster robots on an STM32G473VET6 main controller, by GitHub user ckq1115. It covers board drivers, motors, referee system, IMU filters, chassis math and power control. The author calls it incomplete: low-level driver optimization is nearly done, and higher-level task functions may be added later.

[Repository](https://github.com/ckq1115/G4_Framework) · C · license: not stated · last change 2026-06-16

## What you need

- Main controller with STM32G473VET6 (board design not named)
- ICM42688P IMU
- W25N01GV flash chip
- DJI, DM (Damiao) or LK (Lingkong) motors, as supported by the drivers
- DBUS remote receiver or VT13 video link receiver
- FreeRTOS and STM32G4 HAL (driver and middleware folders are in the repository)
- CLion with CMake
- GCC ARM None EABI toolchain
- OpenOCD, GDB and Ozone for debugging

## Where things are

| Path | What is there |
|---|---|
| `User/App/Src/All_Task.c` | Creates and schedules the FreeRTOS tasks |
| `User/App/Src/` | Chassis, IMU, dart (Boomerang_Task.c) and test tasks |
| `User/Algorithm/` | PID, Kalman filter, Mahony filter, quaternion EKF, chassis math, power control |
| `User/Device/` | Drivers for DJI, DM and LK motors, IMU, DBUS, VT13, referee system, supercapacitor, serial servo, flash |
| `User/BSP/` | Thin HAL wrappers: FDCAN, SPI, QSPI, DWT timing, WS2812 LEDs |
| `User/Middleware/` | CAN message definitions and system state machine |
| `User/Utils/` | Global definitions, system initialization, math, DJI CRC, Vofa+ communication |
| `User/UI/` | Referee system operator UI: generated code, adapter, and .rmui/.json source files |
| [`G4_Framework.ioc`](https://github.com/ckq1115/G4_Framework/blob/master/G4_Framework.ioc) | STM32CubeMX project: pins, clocks and peripherals |
| [`CMakeLists.txt`](https://github.com/ckq1115/G4_Framework/blob/master/CMakeLists.txt) | Build definition; presets are in CMakePresets.json |
| [`STM32G473XX_FLASH.ld`](https://github.com/ckq1115/G4_Framework/blob/master/STM32G473XX_FLASH.ld) | Linker script |

## Good to know

- The README gives no build or flash commands. It names only the tools, so start from `CMakeLists.txt`, `CMakePresets.json` and the `cmake/` folder.
- Intended layering is App over Device, Algorithm and Middleware, then BSP, then HAL, with Utils open to all layers. The author says layers still call each other and this is not yet fixed.
- Most code is ported from older C-board and MC02 frameworks, then restructured with redundant code removed.
- No schematic, pin table or wiring guide is mentioned. For a different board, compare `G4_Framework.ioc` with your hardware first.
- The listed tasks cover chassis, IMU, dart and testing. No separate gimbal or shooter task is listed.
- The README does not say which robot or chassis type the code targets, and gives no test results or control loop rates.
- The author says everything in the README after the overview (tools, file structure, layer diagram) was written by AI, so check it against the source tree.
- No license is stated. Ask the author before reusing the code.
- The repository was created 2026-01-18 and last changed 2026-06-16.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
