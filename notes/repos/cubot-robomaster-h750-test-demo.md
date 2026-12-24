# H750_2027_Demo: STM32H750 board bring-up test firmware, CUBOT, 2027 season

<!-- source: https://github.com/CUBOT-robomaster/H750_Test_Demo -->
<!-- section: electrical/debug-tools -->
<!-- about: CUBOT's 2027 FreeRTOS test firmware for a custom STM32H750VB board, checking CAN, UART, USB and the BMI088 IMU, with a pin table and flashing steps. -->

FreeRTOS test firmware from CUBOT that checks whether a newly built STM32H750VB board works: CAN, UART, USB and the BMI088 IMU. It is meant for the hardware group and is not robot control code. It runs from internal flash; IMU attitude output does not work yet.

[Repository](https://github.com/CUBOT-robomaster/H750_Test_Demo) · C · 2027 · license: not stated · last change 2026-11-21

## What you need

- Board with STM32H750VBTx (Cortex-M7, 480 MHz, 128 KB internal flash, 8 MHz crystal) wired to the README pin table
- BMI088 IMU on SPI6 (PA5/PA6/PA7, chip selects PA4 gyro and PC4 accelerometer)
- Optional W25Q128 external flash on QUADSPI Bank 2 (not yet soldered on the authors' board)
- Debug probe: CMSIS-DAP / DAPLink (tested with a Horco CMSIS-DAP) or SEGGER J-Link
- GNU Arm Embedded toolchain (`arm-none-eabi-gcc`), CMake and Ninja
- OpenOCD 0.12 or newer
- ICBSP board support library (git submodule)
- STM32CubeMX with FW_H7 V1.13.0, only to change the `.ioc`
- VS Code with EmberProbe (recommended for flashing, debugging and live variables)

## Build and run

1. Clone with the submodule: `git clone --recurse-submodules https://github.com/CUBOT-robomaster/H750_Test_Demo`. If already cloned, run `git submodule update --init`.
2. Build: `cmake --preset Debug`, then `cmake --build --preset Debug`. Output is `build/Debug/H750_2027_Demo.elf`.
3. Flash with CMSIS-DAP: `bash Flash/OpenOCD_flash.sh` (prefix `OPENOCD=<path>` to choose a newer OpenOCD). With J-Link: `bash Flash/JLink_flash.sh`, internal flash only.
4. Or use EmberProbe in VS Code: ELF as above, debugger `cmsis-dap.cfg`, target `stm32h7x.cfg`. Check that it did not pick `icbsp_boot.elf`, the bootloader.
5. CAN test: join CAN1 H/L to CAN2 H/L with 120 ohm termination at both ends and a common ground. Watch `hw_can_test` in the debugger.
6. UART test: cross-connect TX and RX of any two of USART2, UART4, USART6 and UART8. The firmware detects the pairing; watch `hw_uart_test`.
7. USB test: plug the board into a PC and open the virtual serial port, e.g. `picocom /dev/ttyACM1`. Any baud rate works.
8. Send `status` for all test results, `info` for device data, `stream 10` for a 10 s throughput test, `stop` to end it, `help` for the command list.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/CUBOT-robomaster/H750_Test_Demo/blob/main/README.md) | Pin table, build and flash steps, test wiring, USB commands, known problems (Chinese) |
| [`H750_2027_Demo.ioc`](https://github.com/CUBOT-robomaster/H750_Test_Demo/blob/main/H750_2027_Demo.ioc) | STM32CubeMX project: pins, clocks and peripherals |
| `user/app/hw_test/` | The connectivity tests; `hw_test.hpp` holds the `HW_TEST_ENABLE` switch, `usb_test.cpp` the USB commands |
| `user/app/app_main.cpp` | Application entry point, `app_init()` |
| `user/board/` | Board configuration: `hardware_config.h`, `board_cfg.hpp`, `board_cfg.cpp`; mostly generated |
| `user/board/icbsp_selection.json` | Selected peripherals, devices and optimization level; edit this, then regenerate |
| `Middlewares/Third_Party/ICBSP/` | ICBSP submodule: drivers, services, bootloader, `tools/integrate.py`, web UI and `docs/` |
| [`Flash/`](https://github.com/CUBOT-robomaster/H750_Test_Demo/tree/main/Flash) | Flashing scripts, OpenOCD configurations and their own README |
| `Flash/emberprobe/` | OpenOCD target script that lets EmberProbe use the external QSPI flash |
| [`CMakePresets.json`](https://github.com/CUBOT-robomaster/H750_Test_Demo/blob/main/CMakePresets.json) | Build presets, including the flash layout variants |
| [`Core/`](https://github.com/CUBOT-robomaster/H750_Test_Demo/tree/main/Core) | CubeMX-generated code; edit only the USER CODE sections |

## Good to know

- Internal flash is about 96% full (126 of 128 KB). Before adding code, set the CubeMX sources to `-Os` in the ICBSP web UI or set `HW_TEST_ENABLE` to 0. Debug uses `-Og` because `-O0` does not fit.
- BMI088 attitude (VQF filter) does not run: gyro INT3 is not mapped to an EXTI pin, so the driver only refreshes readings on a 10 ms timeout. Fix: set that pin as a rising-edge EXTI in CubeMX, select gyro INT3 in the web UI and regenerate.
- SPI6 is polled only. Its BDMA can reach only SRAM4, while the DMA buffer section sits in AXI SRAM, so `use_dma = false`.
- The FreeRTOS heap is raised to 64 KB; the CubeMX default of 15 KB is too small for the ICBSP tasks, BMI088 and VQF.
- Layouts: `INTERNAL`, `QSPI_RAM`, `QSPI_XIP`. QSPI ones need the W25Q128 fitted. After switching, delete `build/<preset>`; CMake caches the old value. In `QSPI_RAM`, EmberProbe's sidebar download does not work; use the `launch.json` entries.
- The UART test skips USART1 (debug print, 115200), USART3 (receive only, 100000, DBUS remote) and UART5 (RS485). These need a separate check.
- With no CAN partner connected, the test shows `TX_FAIL` and TEC = 128. A UART with its own TX wired to its RX shows `LOOPBACK`.
- To change peripherals or devices, edit `icbsp_selection.json`, then run `python3 Middlewares/Third_Party/ICBSP/tools/integrate.py --apply user/board/icbsp_selection.json`. Do not hand-edit blocks marked `ICBSP-GEN`.
- No license is stated, and the file list shows no schematic or PCB files. The `status` and `stream` figures in the README only illustrate the format; they are not measurements.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
