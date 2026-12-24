# RM_Framework_F407: infantry firmware, RoboMaster 304 (Tiangong University), 2025

<!-- source: https://github.com/TGURM304/RM2025_Robot_Infantry -->
<!-- section: embedded/robot-code -->
<!-- about: Archived 2025 infantry firmware framework from Tiangong University for the DJI Type C board, with gimbal and chassis builds and a serial terminal; many features are untested. -->

STM32F407 firmware framework for an infantry robot on the DJI Type C board, by Tiangong University's RoboMaster 304 team. It has separate gimbal and chassis builds and a serial terminal. The readme says it is in development, with many untested features and no stability guarantee.

[Repository](https://github.com/TGURM304/RM2025_Robot_Infantry) · C · 304 (Tiangong University) · 2025 · license: not stated · last change 2025-03-25

## What you need

- DJI Type C development board (STM32F407)
- STM32CubeMX to generate the base code from the `.ioc` file
- CLion, the IDE named in the readme
- FreeRTOS
- Debug probe: OpenOCD-style config files for DAPLink and ST-Link are in the root
- Serial terminal program at 2000000 baud; Termius is recommended

## Build and run

1. Fork and `git clone` the repository, then open it in CLion.
2. Open `RM_Framework_F407.ioc` in STM32CubeMX and generate the code.
3. In `Core/Src/main.c`, add the `bsp_*_init` calls listed in the readme: remote control, LED, ADC, flash, buzzer, `hcan1`, `hcan2` and the UARTs.
4. Check the UART assignments. Chassis example: referee on `huart6`, debug on `huart1`. Gimbal example: vision on `huart1`, referee on `huart6`, debug commented out.
5. Set `ROBOT_BRIEF` in `app_conf.h` for your robot. The readme's init code switches on `COMPILE_CHASSIS` and `COMPILE_GIMBAL`.
6. Build and flash. The LED goes red at power-up, then blue with one beep when FreeRTOS starts. Keep the board still while the LED is solid green (gyro initialization).
7. Wait for two beeps and a white breathing LED, which mean normal operation.
8. Connect a serial terminal to the debug UART at 2000000 baud. Use `help` to list commands and `ins cali` to calibrate the gyro.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/TGURM304/RM2025_Robot_Infantry/blob/master/readme.md) | Setup steps, LED and buzzer status codes, terminal use and code layering rules |
| [`APP/`](https://github.com/TGURM304/RM2025_Robot_Infantry/tree/master/APP) | Robot logic in C++; the readme says `app_gimbal` and `app_chassis` are the parts most users need to complete |
| [`BSP/`](https://github.com/TGURM304/RM2025_Robot_Infantry/tree/master/BSP) | C wrappers for the board's peripherals |
| [`Components/`](https://github.com/TGURM304/RM2025_Robot_Infantry/tree/master/Components) | Device drivers and optional modules, meant to hold no robot logic |
| [`External/`](https://github.com/TGURM304/RM2025_Robot_Infantry/tree/master/External) | Third-party static libraries |
| [`USB_DEVICE/`](https://github.com/TGURM304/RM2025_Robot_Infantry/tree/master/USB_DEVICE) | USB device code |
| [`RM_Framework_F407.ioc`](https://github.com/TGURM304/RM2025_Robot_Infantry/blob/master/RM_Framework_F407.ioc) | STM32CubeMX project used to generate the base code |
| [`CMakeLists_template.txt`](https://github.com/TGURM304/RM2025_Robot_Infantry/blob/master/CMakeLists_template.txt) | CMake template for the build |
| [`daplink.cfg`](https://github.com/TGURM304/RM2025_Robot_Infantry/blob/master/daplink.cfg) | Debug probe configuration for DAPLink |
| [`stlink.cfg`](https://github.com/TGURM304/RM2025_Robot_Infantry/blob/master/stlink.cfg) | Debug probe configuration for ST-Link |
| [`board_manual.pdf`](https://github.com/TGURM304/RM2025_Robot_Infantry/blob/master/board_manual.pdf) | Board manual |
| [`chip_manual.pdf`](https://github.com/TGURM304/RM2025_Robot_Infantry/blob/master/chip_manual.pdf) | Microcontroller manual |

## Good to know

- The readme describes a general framework and gives no infantry details: no chassis type, motor list, wiring, control method or measured results.
- No `Core` folder is in the top-level listing, so a fresh clone needs CubeMX code generation and manual edits to `main.c` before it can build. The readme advises keeping code in `Core` to a minimum.
- The readme gives no compiler version, CubeMX version or flashing command. `-Werror` is on, so any compiler warning stops the build.
- If no gyro data can be read from flash, the board runs a quick calibration and saves the result. Its sampling time is short, so the readme recommends recalibrating through the terminal.
- A fast-blinking yellow LED means the firmware's identity data does not match what is stored on the board. Check it with `about`; if the firmware is the right one, clear the stored data with `flash clear`.
- Calibration and other stored data use the microcontroller's internal flash because the board has no external flash. The readme asks users to limit erase and write cycles.
- The gimbal example gives `huart1` to vision and comments out the debug UART on the same port. The terminal uses the debug UART by default, so using it on the gimbal board means changing that assignment.
- Only the DJI Type C board is supported. Any other board requires your own port.
- No license is stated. The repository is archived and was last changed on 2025-03-25.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
