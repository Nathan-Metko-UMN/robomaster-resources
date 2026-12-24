# damiao_mc02_bsp: STM32H7 board support package for the Damiao DM-MC02 board

<!-- source: https://github.com/yssickjgd/damiao_mc02_bsp -->
<!-- section: embedded/drivers -->
<!-- about: Board support package for the Damiao DM-MC02 (STM32H723) with math, communication, IMU, RoboMaster motor and Damiao motor libraries, tests and an empty starter project. -->

Embedded control base code for the Damiao DM-MC02 (STM32H723) board by GitHub user yssickjgd. It has math, communication, onboard-module, RoboMaster motor and Damiao motor libraries with test routines. It is a board library with examples, not a complete robot program.

[Repository](https://github.com/yssickjgd/damiao_mc02_bsp) · C · license: not stated · last change 2026-08-17 · **[Code tour](../code-tours/yssickjgd-damiao-mc02-bsp.md)**

## What you need

- Damiao DM-MC02 board (STM32H723VGTx, onboard BMI088 IMU)
- DAPLink or ST-Link debug probe
- STM32CubeMX, latest version
- CLion 2025.2 (its bundled CMake and ninja are used)
- arm-none-eabi-gcc 13.3.1-20240614
- MinGW 12.0-w64
- OpenOCD 20231002-0.12.0
- Vofa+ for plotting (Serialplot 0.12.0 is an alternative)
- RoboMaster or Damiao motors, only if you want to use the motor libraries

## Build and run

1. Install the tools listed under needs. The README suggests trying the newest versions first and going back to the versions in its setup video if the build fails.
2. Open `dm02_test` in CLion for the full example, or `dm02_test_pure` for the empty starter project.
3. Build with the CMake and ninja bundled in CLion and the arm-none-eabi-gcc toolchain.
4. Flash through OpenOCD with `dm02_test/User_Config/daplink.cfg` or `dm02_test/User_Config/stlink.cfg`, depending on your probe.
5. Connect the board to a PC by USB and open Vofa+. The example sends its plot data over a USB virtual serial port.
6. Check that the attitude data in Vofa+ looks normal, which confirms that the IMU works.
7. Optional, only after that check: in `dm02_test/User_File/2_Device/BSP/BMI088/bsp_bmi088.cpp`, change `BMI088_Accel.Init(false);` to `true` to turn on the IMU heater.
8. For the mouse demo, flash `dm02_mouse_test` and connect the board to a PC with a USB Type-C cable. Moving the board then moves the pointer.

## Where things are

| Path | What is there |
|---|---|
| [`dm02_test/`](https://github.com/yssickjgd/damiao_mc02_bsp/tree/main/dm02_test) | Main project with all libraries and test routines |
| [`dm02_test/User_File/4_Task/tsk_config_and_callback.cpp`](https://github.com/yssickjgd/damiao_mc02_bsp/blob/main/dm02_test/User_File/4_Task/tsk_config_and_callback.cpp) | Test routines; start reading here |
| [`dm02_test/User_File/2_Device/BSP/BMI088/bsp_bmi088.cpp`](https://github.com/yssickjgd/damiao_mc02_bsp/blob/main/dm02_test/User_File/2_Device/BSP/BMI088/bsp_bmi088.cpp) | BMI088 IMU driver and the heater on/off setting |
| [`dm02_test/User_Config/`](https://github.com/yssickjgd/damiao_mc02_bsp/tree/main/dm02_test/User_Config) | OpenOCD configuration files for DAPLink and ST-Link |
| [`dm02_test_pure/`](https://github.com/yssickjgd/damiao_mc02_bsp/tree/main/dm02_test_pure) | Empty starter project for writing your own code |
| [`dm02_mouse_test/`](https://github.com/yssickjgd/damiao_mc02_bsp/tree/main/dm02_mouse_test) | Demo that turns the board into a gyro-controlled USB mouse |
| [`dm02_mouse_test/User_File/1_Middleware/Algorithm/`](https://github.com/yssickjgd/damiao_mc02_bsp/tree/main/dm02_mouse_test/User_File/1_Middleware/Algorithm) | Math code: basic, complex, matrix, state machine, and frequency, Kalman and EKF filters |
| [`data/`](https://github.com/yssickjgd/damiao_mc02_bsp/tree/main/data) | Accelerometer and gyro calibration CSV files with Python processing scripts |
| [`data/accel_calib_raw/calibration.m`](https://github.com/yssickjgd/damiao_mc02_bsp/blob/main/data/accel_calib_raw/calibration.m) | MATLAB-style script stored with the raw accelerometer calibration recordings |
| [`ref/`](https://github.com/yssickjgd/damiao_mc02_bsp/tree/main/ref) | Board reference documents collected by the author, including schematic and pinout PDFs |
| [`readme.md`](https://github.com/yssickjgd/damiao_mc02_bsp/blob/main/readme.md) | Setup notes and tool versions, in Chinese |

## Good to know

- Safety: the IMU heater is wired directly to 24 V, so the code leaves it off by default. Turn it on only after the first flash shows normal IMU data.
- No license is stated. Ask the author before you reuse or redistribute the code.
- The README gives no command-line build steps. It relies on CLion and a setup video: https://www.bilibili.com/video/BV1Rx4y1C7d4
- The README does not list the supported motor models, the wiring or the CAN IDs. Look for these in the source code.
- The README says a demo video for this project will come later. A general tutorial series by the author is at https://space.bilibili.com/337732684/lists/1043942
- Plot output uses USB virtual serial by default. The README says it can be changed to a UART port or to Serialplot.
- User code is in C++ files under `User_File`, on top of the C code that STM32CubeMX generates.
- The author also keeps a development log in the top-level folder, in Chinese. This note does not cover its contents.
- Damiao's official repository for the board is https://gitee.com/kit-miao/dm-mc02

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
