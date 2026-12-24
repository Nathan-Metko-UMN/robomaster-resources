# dart_guidance: STM32G431 guided dart controller firmware (Alliance, NJUST, 2026)

<!-- source: https://github.com/Alliance-Hardware/dart_guidance -->
<!-- section: embedded/dart-drone-control -->
<!-- about: STM32G431 firmware for a guided dart, with BMI088 IMU, Mahony attitude filter, PID servo control and an undocumented OpenMV script. -->

C firmware for the main controller of a guided dart, by team Alliance (Nanjing University of Science and Technology). It reads a BMI088 IMU, estimates attitude with a Mahony filter, and drives servos by PID. The README gives no test results or completeness status.

[Repository](https://github.com/Alliance-Hardware/dart_guidance) · C · Alliance (Nanjing University of Science and Technology) · 2026 · license: MIT (stated in README; no LICENSE file in repo) · last change 2026-05-27

## What you need

- STM32G431 microcontroller board
- BMI088 IMU on SPI
- Servos on PWM outputs
- CMake 3.16 or later
- GCC ARM None EABI toolchain
- STM32CubeG4 HAL library
- STM32CubeIDE or another IDE with STM32 support
- STM32CubeProgrammer or another flashing tool
- OpenMV camera, implied by `openmv.py` but not mentioned in the README

## Build and run

1. Clone the repository and enter its folder. The README uses `cd STM32`, but a default clone creates `dart_guidance`.
2. Configure: `mkdir build`, `cd build`, then `cmake .. -DCMAKE_TOOLCHAIN_FILE=../cmake/gcc-arm-none-eabi.cmake`.
3. Build with `make`.
4. Flash the resulting binary to the STM32G431 with STM32CubeProgrammer or another tool.
5. Connect the BMI088 to SPI and the servos to the PWM pins, and check power and communication wiring. Pin assignments are in `STM32.ioc`.
6. Power on. Per the README, the firmware initializes the sensors and starts the control loop automatically.
7. Read debug messages and sensor data over UART.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Alliance-Hardware/dart_guidance/blob/main/README.md) | Chinese overview, build steps and configuration pointers |
| [`STM32.ioc`](https://github.com/Alliance-Hardware/dart_guidance/blob/main/STM32.ioc) | STM32CubeMX project: pin assignments and peripheral setup |
| [`APP/Src/imu.c`](https://github.com/Alliance-Hardware/dart_guidance/blob/main/APP/Src/imu.c) | IMU application code |
| [`APP/Inc/imu.h`](https://github.com/Alliance-Hardware/dart_guidance/blob/main/APP/Inc/imu.h) | IMU sample rate and filter parameters, per the README |
| [`Drv/`](https://github.com/Alliance-Hardware/dart_guidance/tree/main/Drv) | 6 files, not named in the listing supplied for this note |
| [`Lib/`](https://github.com/Alliance-Hardware/dart_guidance/tree/main/Lib) | 4 files, not named in the listing supplied for this note |
| [`Core/Src/main.c`](https://github.com/Alliance-Hardware/dart_guidance/blob/main/Core/Src/main.c) | Firmware entry point |
| [`Core/Inc/`](https://github.com/Alliance-Hardware/dart_guidance/tree/main/Core/Inc) | Peripheral headers; the README places UART baud rate in `usart.h` |
| [`CMakeLists.txt`](https://github.com/Alliance-Hardware/dart_guidance/blob/main/CMakeLists.txt) | Build configuration; `CMakePresets.json` sits beside it |
| [`cmake/`](https://github.com/Alliance-Hardware/dart_guidance/tree/main/cmake) | CMake support files, including the GCC toolchain file named in the README |
| [`openmv.py`](https://github.com/Alliance-Hardware/dart_guidance/blob/main/openmv.py) | OpenMV camera script, undocumented in the README |
| [`Drivers/`](https://github.com/Alliance-Hardware/dart_guidance/tree/main/Drivers) | 1161 files, including the ARM CMSIS library and its DSP tests; mostly safe to skip |

## Good to know

- This note is based on the README and a partial file list. The source code was not read, so the described functions are the README's claims.
- The README contains unresolved Git merge conflict markers. Check that the source files are clean before building.
- The README says MIT and points to a LICENSE file, but no such file is in the top-level listing and GitHub reports no license. Ask the team before reusing code.
- The README does not explain how the dart finds or steers toward a target, or how `openmv.py` communicates with the STM32.
- PID gains are said to be in `pid.h` and servo settings in `servo.h`. For another dart, expect to review these, the IMU settings and the pin assignments.
- No board design or CAD files appear in the top level, and the README gives no servo model, wiring diagram or tuning procedure.
- The README reports no flight tests, accuracy, control rate or other measurements.
- The repository was created 2026-04-05 and last changed 2026-05-27.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
