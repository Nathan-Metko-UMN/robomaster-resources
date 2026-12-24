# RM_Framework_H723: swerve engineer firmware, Tiangong University (TGURM304), 2025

<!-- source: https://github.com/TGURM304/RM2025_Robot_Engineering -->
<!-- section: embedded/robot-code -->
<!-- about: C and C++ firmware for Tiangong University's 2025 swerve engineer on the Damiao MC02 (STM32H723) board, with FreeRTOS, a serial terminal and gyro calibration. -->

Embedded control firmware for the 2025 swerve-drive engineer of RoboMaster 304, Tiangong University. It runs FreeRTOS on a Damiao MC02 board, with C++ robot logic over a C board layer. The README covers setup and the framework, not the robot's mechanisms or how complete the code is.

[Repository](https://github.com/TGURM304/RM2025_Robot_Engineering) · C · 304 (Tiangong University) · 2025 · license: not stated · last change 2025-03-20

## What you need

- Damiao MC02 development board (STM32H723); other boards need a port
- STM32CubeMX, to generate code from the `.ioc` file
- CLion, the IDE the README uses
- FreeRTOS
- DAPLink or ST-Link debug probe (a config file for each is in the repository)
- Serial terminal program at 2000000 baud; the README recommends Termius

## Build and run

1. Fork the repository, clone it with `git clone`, and open it in CLion.
2. Open `RM_Framework_H723.ioc` in STM32CubeMX and generate the code. The `Core` folder is not in the repository, so this step must come first.
3. In `Core/Src/main.c`, add startup calls: set the `Pump` and `Valve` pins low with `HAL_GPIO_WritePin`, then call `bsp_can_init` for `E_CAN1`, `E_CAN2` and `E_CAN3` with `&hfdcan1` to `&hfdcan3`.
4. In the same place, add `bsp_uart_init(E_UART_DEBUG, &huart1);` and change the serial port if your wiring differs.
5. Set `ROBOT_BRIEF` in `app_conf.h` to match your robot, then build and flash.
6. Keep the board still while the green LED is solid, because the gyro is initializing. Two beeps and a white breathing LED mean the system is running.
7. Connect a serial terminal to the debug port at 2000000 baud. Enter `help` to list commands and `ins cali` to calibrate the gyro.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/TGURM304/RM2025_Robot_Engineering/blob/master/readme.md) | Setup steps, code rules, LED and buzzer signals, terminal commands (Chinese) |
| [`APP/`](https://github.com/TGURM304/RM2025_Robot_Engineering/tree/master/APP) | Main robot logic in C++; the README names `app_gimbal` and `app_chassis` as the modules to fill in |
| [`BSP/`](https://github.com/TGURM304/RM2025_Robot_Engineering/tree/master/BSP) | Board support layer in C that wraps the on-board peripherals |
| [`Components/`](https://github.com/TGURM304/RM2025_Robot_Engineering/tree/master/Components) | Optional components and device drivers, meant to hold no robot logic |
| [`External/`](https://github.com/TGURM304/RM2025_Robot_Engineering/tree/master/External) | Third-party static libraries |
| [`RM_Framework_H723.ioc`](https://github.com/TGURM304/RM2025_Robot_Engineering/blob/master/RM_Framework_H723.ioc) | STM32CubeMX project used to generate the missing startup code |
| [`CMakeLists_template.txt`](https://github.com/TGURM304/RM2025_Robot_Engineering/blob/master/CMakeLists_template.txt) | CMake build template |
| [`USB_DEVICE/`](https://github.com/TGURM304/RM2025_Robot_Engineering/tree/master/USB_DEVICE) | USB device code |
| [`daplink.cfg`](https://github.com/TGURM304/RM2025_Robot_Engineering/blob/master/daplink.cfg) | Debug probe configuration for DAPLink |
| [`stlink.cfg`](https://github.com/TGURM304/RM2025_Robot_Engineering/blob/master/stlink.cfg) | Debug probe configuration for ST-Link |
| [`board_manual.pdf`](https://github.com/TGURM304/RM2025_Robot_Engineering/blob/master/board_manual.pdf) | Board manual |
| [`chip_manual.pdf`](https://github.com/TGURM304/RM2025_Robot_Engineering/blob/master/chip_manual.pdf) | Chip manual |

## Good to know

- No license is stated, so reuse terms are unclear. Ask the team before copying code.
- The README does not describe the arm, motors, motor IDs, wiring, control method or test results. The `Pump` and `Valve` pins are the only hint of a suction or pneumatic system.
- The README gives no compiler version, command-line build steps or flashing commands. It only says to generate code, then build and run from CLion.
- The build uses `-Werror`, so any compiler warning stops it. A different compiler version may therefore need small code fixes.
- The three layers are meant to stay independent: no low-level code in `APP`, no robot logic in `Components`, and `BSP` usable on its own. The README also advises keeping code in `Core` to a minimum.
- If no gyro data can be read from flash, the firmware runs a quick calibration and stores the result. Its sampling time is short, so the README recommends recalibrating with `ins cali`.
- Status LED: red at power-on, then blue with one beep when FreeRTOS starts, solid green during gyro setup, white breathing in normal operation.
- A fast-blinking yellow LED means the program's identity does not match the data stored on the board. Check it with `about`; if the right code is flashed, clear the stored data with `flash clear`.
- The last change was on 2025-03-20, so later 2025 season work may not be included.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
