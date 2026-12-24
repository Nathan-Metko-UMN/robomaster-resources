# RM2026_Engineering_New: engineer robot firmware, Tiangong University, 2026 season

<!-- source: https://github.com/gyj0415/RM2026_Engineering_New -->
<!-- section: embedded/engineer-control -->
<!-- about: STM32H723 firmware for Tiangong University's 2026 engineer robot on the DaMiao MC02 board; the README covers only the base framework, not the arm code. -->

STM32H723 firmware repository for Tiangong University's 2026 engineer robot, built on the RM_Framework_H723 base framework for the DaMiao MC02 board. The README documents only that framework. The index entry says it adds an arm controller and kinematics and dynamics solvers.

[Repository](https://github.com/gyj0415/RM2026_Engineering_New) · C · 304 (Tiangong University) · 2026 · license: not stated · last change 2026-05-24

## What you need

- DaMiao MC02 development board (STM32H723); other boards need a port you do yourself
- STM32CubeMX, to generate code from the `.ioc` file
- CLion, the IDE the README uses
- FreeRTOS
- Debug probe: config files for DAPLink and ST-Link are included
- Serial terminal such as Termius, 2000000 baud

## Build and run

1. Fork the repository, clone it with `git clone`, and open it in CLion.
2. Open `RM_Framework_H723.ioc` in STM32CubeMX and generate the code.
3. Edit the settings in `app_conf.h` to match your robot.
4. Build and flash from CLion. `daplink.cfg` and `stlink.cfg` are the probe configurations at the top level.
5. Power on and keep the board still while the green LED is solid, because the gyroscope is initializing. Two beeps and then a breathing white LED mean normal operation.
6. Connect a serial terminal to the debug UART (`E_UART_DEBUG` by default) at 2000000 baud and enter `help` to list commands.
7. Enter `ins cali` to recalibrate the gyroscope. The README prefers this to the automatic quick calibration, which samples only briefly.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/gyj0415/RM2026_Engineering_New/blob/master/readme.md) | Base framework guide in Chinese: setup, LED and buzzer signals, terminal, code layout |
| [`APP/`](https://github.com/gyj0415/RM2026_Engineering_New/tree/master/APP) | Main robot logic in C++; look here first for engineer-specific code |
| [`BSP/`](https://github.com/gyj0415/RM2026_Engineering_New/tree/master/BSP) | C wrappers for the board's peripherals |
| [`Components/`](https://github.com/gyj0415/RM2026_Engineering_New/tree/master/Components) | Device drivers and optional modules, meant to contain no robot logic |
| [`External/`](https://github.com/gyj0415/RM2026_Engineering_New/tree/master/External) | Third-party static libraries |
| [`Matlab/`](https://github.com/gyj0415/RM2026_Engineering_New/tree/master/Matlab) | MATLAB folder; the README does not describe its contents |
| [`RM_Framework_H723.ioc`](https://github.com/gyj0415/RM2026_Engineering_New/blob/master/RM_Framework_H723.ioc) | STM32CubeMX project used to generate code |
| [`CMakeLists_template.txt`](https://github.com/gyj0415/RM2026_Engineering_New/blob/master/CMakeLists_template.txt) | CMake template |
| [`USB_DEVICE/`](https://github.com/gyj0415/RM2026_Engineering_New/tree/master/USB_DEVICE) | USB device code |
| [`board_manual.pdf`](https://github.com/gyj0415/RM2026_Engineering_New/blob/master/board_manual.pdf) | Board manual |
| [`chip_manual.pdf`](https://github.com/gyj0415/RM2026_Engineering_New/blob/master/chip_manual.pdf) | Chip manual |

## Good to know

- The README never mentions the arm, its joints, motors, wiring or solvers. Expect to read the source in `APP/` and the files in `Matlab/` to learn how the arm works.
- No license is stated, so reuse terms are unclear. Ask the author before copying code.
- The README says the base framework is fairly complete and will be updated only for serious problems. It names https://github.com/lym12321/trobot as the successor still in development.
- For most use cases, the README says basic control only requires completing `app_gimbal` and `app_chassis`. It gives no equivalent guidance for an engineer arm.
- The framework keeps three layers separate: robot logic in `APP`, board peripherals in `BSP`, and drivers in `Components`. It advises against putting much code in `Core`.
- The build uses `-Werror`, so any compiler warning stops it.
- A fast-blinking yellow LED means the flash check failed: the program's identity data does not match what the board has stored. Check with `about`; if the firmware is the right one, clear the data with `flash clear`.
- No toolchain versions, build commands, test results or robot photos are given in the README.
- The repository was created and last changed on the same day, 2026-05-24, so it shows no later maintenance.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
