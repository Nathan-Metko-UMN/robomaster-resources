# stm32cube_cli: STM32 setup, build, flash and serial monitor without STM32CubeMX

<!-- source: https://github.com/Zerius486/stm32cube_cli -->
<!-- section: embedded/tools -->
<!-- about: Python command-line tool that generates STM32 HAL setup from a TOML or CubeMX file, checks pins and DMA, and builds, flashes and monitors firmware on Linux and Windows. -->

A Python command-line tool (`stm32`) for Linux and Windows that generates STM32 HAL setup code from a TOML file, then builds, flashes and monitors the firmware. It is a general development tool, not robot code. Published by GitHub user Zerius486 in December 2026; no team is named.

[Repository](https://github.com/Zerius486/stm32cube_cli) · Python · license: MITNC-1.0 (MIT terms plus a clause excluding Anthropic; read before use) · last change 2026-12-22

## What you need

- Linux or Windows
- Python and `uv` for installation (Python version not stated in the README)
- `arm-none-eabi-gcc`, including `objcopy`, `size` and `nm`, in PATH
- `cmake` 3.22 or newer and `ninja` in PATH
- For SWD flashing: `probe-rs` (recommended), `openocd` or `pyocd`, plus a CMSIS-DAP, ST-Link or J-Link probe
- For USB DFU flashing (optional): `dfu-util`
- For serial bootloader flashing: a serial port; the flashing code is built in, so no extra program is needed
- STM32 chip: H7, F4, G4 and F1 have the fullest support

## Build and run

1. Install: `uv tool install git+https://github.com/Zerius486/stm32cube_cli.git`, or `uv tool install --editable .` from a source copy.
2. Check the compiler and flashing tools on your computer: `stm32 doctor`.
3. New project: `stm32 init my_robot --mcu STM32H723ZG --hse 25000000 --sysclk 480000000`, then `cd my_robot`. Set the crystal frequency (`--hse`, in Hz) to match your board.
4. Edit `stm32.toml` (clock, HAL time base, linker sections, peripherals, DMA), then run `stm32 gen` to write the code into `generated/`.
5. Build with `stm32 build` (Debug by default, `-r` for Release). Check memory use with `stm32 size --top 10`.
6. Flash and open the serial monitor: `stm32 flash --monitor`. For the serial bootloader use `-b uart --port <PORT>`; for USB DFU use `-b dfu`.
7. From a CubeMX project: `stm32 import-ioc path/to/board.ioc --init-dir ./board_fw`, then `cd board_fw` and `stm32 gen && stm32 build && stm32 size`.
8. In an existing CMake STM32 project, no `stm32.toml` is needed: run `stm32 build`, `stm32 flash -b probe-rs --chip STM32H723VG`, `stm32 monitor --baud 921600` in its root folder.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Zerius486/stm32cube_cli/blob/main/README.md) | Feature list, installation, three ways to start, chip support table |
| [`docs/config-reference.md`](https://github.com/Zerius486/stm32cube_cli/blob/main/docs/config-reference.md) | All fields of `stm32.toml` |
| [`docs/cli-reference.md`](https://github.com/Zerius486/stm32cube_cli/blob/main/docs/cli-reference.md) | All subcommands and their options |
| [`docs/migrating-from-cubemx.md`](https://github.com/Zerius486/stm32cube_cli/blob/main/docs/migrating-from-cubemx.md) | Guide for moving a CubeMX `.ioc` project to this tool |
| [`docs/architecture.md`](https://github.com/Zerius486/stm32cube_cli/blob/main/docs/architecture.md) | Design, module roles and cache layout |
| [`src/stm32cube_cli/cli.py`](https://github.com/Zerius486/stm32cube_cli/blob/main/src/stm32cube_cli/cli.py) | Command-line entry point |
| [`src/stm32cube_cli/generator.py`](https://github.com/Zerius486/stm32cube_cli/blob/main/src/stm32cube_cli/generator.py) | Generates HAL config, linker script, peripheral code and CMake file |
| [`src/stm32cube_cli/clock_solver.py`](https://github.com/Zerius486/stm32cube_cli/blob/main/src/stm32cube_cli/clock_solver.py) | Clock tree and PLL calculation for H7, F4, G4 and F1 |
| [`src/stm32cube_cli/chip_db.py`](https://github.com/Zerius486/stm32cube_cli/blob/main/src/stm32cube_cli/chip_db.py) | Chip data lookup, pin function checks, DMA checks and assignment |
| [`src/stm32cube_cli/flasher.py`](https://github.com/Zerius486/stm32cube_cli/blob/main/src/stm32cube_cli/flasher.py) | Common front end for all flashing tools; the serial bootloader client is in `uart_isp.py` |
| [`src/stm32cube_cli/templates/`](https://github.com/Zerius486/stm32cube_cli/tree/main/src/stm32cube_cli/templates) | Jinja2 templates for generated code, linker script and new projects |
| [`tests/`](https://github.com/Zerius486/stm32cube_cli/tree/main/tests) | Tests for config, chip data, clock, DMA, import, flashing and an end-to-end build |

## Good to know

- License: the README calls it MITNC-1.0, "MIT + NO CLAUDE", and GitHub does not recognize it as a standard license. The name suggests a restriction involving the Claude AI. The LICENSE text was not read for this note, so read it before using or copying the code.
- Generated code goes only into `generated/`, and `src/` is never overwritten. This replaces CubeMX's `USER CODE BEGIN/END` blocks.
- Pin functions, pin conflicts and DMA choices are checked against chip data from `embassy-rs/stm32-data-generated`. The data is cached, so the tool can work offline after download.
- ST's CMSIS and HAL driver repositories are downloaded as needed, so CubeMX, CubeIDE and CubeCLT are not required.
- Automatic PLL setup covers only H7, F4, G4 and F1. Others (F0, F3, F7, G0, L4, H5, U5) start from a basic HSI clock with manual override and have only basic peripheral generation.
- It can use a dedicated hardware timer such as TIM6 as the HAL time base for FreeRTOS, and add custom linker sections such as a DMA buffer in RAM_D2 on H7.
- The `.ioc` import is a one-time conversion. It reports settings it could not convert, so check that list and set those by hand.
- Very new: created 2026-12-08, last changed 2026-12-22, 0 stars. The README gives no list of boards tested on hardware. CI is set up for Linux and Windows.
- The README is in Chinese; the language of the files in `docs/` was not checked. Commands, options and file names are in English.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
