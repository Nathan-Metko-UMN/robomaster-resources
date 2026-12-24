# RM_Sentry_2026_New: Tiangong University 2026 sentry firmware (STM32H723)

<!-- source: https://github.com/TGURM304/RM_Sentry_2026_New -->
<!-- section: embedded/robot-code -->
<!-- about: Tiangong University's 2026 sentry firmware for the Damiao MC02 (STM32H723) board with FreeRTOS; the README covers only the base framework. -->

Embedded control firmware for the 2026 sentry of Tiangong University (team RoboMaster 304), built on the team's own RM_Framework_H723 with FreeRTOS. The README documents only that base framework, so sentry features and their state of completion are not described.

[Repository](https://github.com/TGURM304/RM_Sentry_2026_New) · C · 304 (Tiangong University) · 2026 · license: not stated · last change 2026-04-04

## What you need

- Damiao MC02 development board (STM32H723); other boards need a port
- STM32CubeMX to generate the startup and peripheral code
- CLion as the IDE
- Debug probe: OpenOCD-style configs are listed for DAPLink and ST-Link
- Serial terminal at 2000000 baud, Termius recommended

## Build and run

1. Fork the repository and clone it with `git clone`.
2. Open the project in CLion.
3. Open `RM_Framework_H723.ioc` in STM32CubeMX and generate code.
4. Edit `app_conf.h` to match your hardware.
5. Build and flash. `daplink.cfg` and `stlink.cfg` are in the top folder; the README gives no flash command.
6. Keep the board still while the green LED is solid, because the gyroscope is initializing. Two beeps and a white breathing LED mean the system is running.
7. Connect a serial terminal to the debug UART (`E_UART_DEBUG` by default) at 2000000 baud and enter `help` to list commands.
8. Run `ins cali` in the terminal to recalibrate the gyroscope; this is preferred over the short automatic calibration.

## Where things are

| Path | What is there |
|---|---|
| [`APP/`](https://github.com/TGURM304/RM_Sentry_2026_New/tree/master/APP) | Main program logic in C++; start here for sentry behavior |
| [`BSP/`](https://github.com/TGURM304/RM_Sentry_2026_New/tree/master/BSP) | C wrappers for the board's peripherals |
| [`Components/`](https://github.com/TGURM304/RM_Sentry_2026_New/tree/master/Components) | Device drivers and optional modules, meant to hold no robot logic |
| [`External/`](https://github.com/TGURM304/RM_Sentry_2026_New/tree/master/External) | Third-party static libraries |
| [`RM_Framework_H723.ioc`](https://github.com/TGURM304/RM_Sentry_2026_New/blob/master/RM_Framework_H723.ioc) | STM32CubeMX project used to generate code |
| [`CMakeLists_template.txt`](https://github.com/TGURM304/RM_Sentry_2026_New/blob/master/CMakeLists_template.txt) | CMake build template |
| [`USB_DEVICE/`](https://github.com/TGURM304/RM_Sentry_2026_New/tree/master/USB_DEVICE) | USB device code |
| [`board_manual.pdf`](https://github.com/TGURM304/RM_Sentry_2026_New/blob/master/board_manual.pdf) | Board manual |
| [`chip_manual.pdf`](https://github.com/TGURM304/RM_Sentry_2026_New/blob/master/chip_manual.pdf) | Chip manual |
| [`TODOLIST.md`](https://github.com/TGURM304/RM_Sentry_2026_New/blob/master/TODOLIST.md) | To-do list; contents not reviewed for this note |
| [`daplink.cfg`](https://github.com/TGURM304/RM_Sentry_2026_New/blob/master/daplink.cfg) | Debug probe configuration for DAPLink |
| [`stlink.cfg`](https://github.com/TGURM304/RM_Sentry_2026_New/blob/master/stlink.cfg) | Debug probe configuration for ST-Link |

## Good to know

- The README does not cover the sentry's mechanics, motors, wiring, navigation, auto-aim link or decision logic. Read `APP/` for these.
- The framework says most robots only need changes in `app_gimbal` and `app_chassis`. The README does not say how far this sentry version departs from that.
- The framework is effectively frozen: its authors plan no updates except for major usability faults. Development continues in the successor project, trobot (https://github.com/lym12321/trobot).
- No `Core` folder is in the top-level listing, so generate code with STM32CubeMX before building. The README advises against putting much of your own code in `Core`.
- The build uses `-Werror`, so any compiler warning stops it.
- A fast-blinking yellow LED means the program's identity data does not match what is stored in flash. Check with `about`; if the right firmware is loaded, clear the stored data with `flash clear`.
- If no gyroscope calibration can be read from flash, the board runs a quick calibration and saves it. Its sampling time is limited, so accuracy may be lower than a terminal calibration.
- No license is stated, so ask the team about reuse terms before copying code.
- The repository was created 2025-11-22 and last changed 2026-04-04. The README gives no test results or competition record.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
