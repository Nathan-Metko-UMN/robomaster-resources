# STM32F103C8T6 Unified Template: firmware with dart dual load-cell reader, RM2026

<!-- source: https://github.com/zzz0620/stm32f103c8t6-unified-template -->
<!-- section: embedded/dart-drone-control -->
<!-- about: Bare-metal STM32F103C8T6 firmware that reads a two-channel load cell for RM2026 dart work over RS485 Modbus, with optional device drivers; not tested on hardware. -->

Bare-metal STM32F103C8T6 firmware that reads a two-channel force transmitter over RS485 Modbus, merged from an RM2026 dart load-cell project and the NUN_DX driver library. Maintained by zzz0620 (team not stated). It builds in Keil and GCC but has not been tested on real hardware.

[Repository](https://github.com/zzz0620/stm32f103c8t6-unified-template) · C · 2026 · license: AGPL-3.0 · last change 2026-09-30

## What you need

- STM32F103C8T6 board running at 72 MHz
- Two-channel force transmitter with RS485 Modbus output (model not stated)
- RS485 transceiver that accepts 3.3 V logic; automatic direction control by default, manual DE/RE also supported
- ST-Link or J-Link
- Keil MDK 5 with the STM32F1 Device Family Pack (README reports a clean build with ARMCC 5.06)
- Or: CMake, GNU Arm Embedded Toolchain, and Ninja or MinGW Make
- PowerShell for the supplied build scripts
- External CAN transceiver, only for the optional dart-board CAN link

## Build and run

1. Wire the RS485 module: PB6 (USART1_TX) to DI/TXD, PB7 (USART1_RX) to RO/RXD, 3.3 V to VCC, common GND, and A/B to the force transmitter.
2. Set modules, slave address, poll interval, retries and UART timeout in `legacy/nun_dx_original/Core/Inc/stm32_template_config.h`.
3. If the transceiver needs manual DE/RE, set `TEMPLATE_LOADCELL_RS485_DE_ENABLED` to `1` and define the GPIO port and pin there.
4. Keil: open `legacy/nun_dx_original/MDK-ARM/stm32f103_template.uvprojx`, select target `stm32f103_template`, Rebuild, then set ST-Link or J-Link in Target Options.
5. Keil by script: `powershell -ExecutionPolicy Bypass -File .\tools\build_keil.ps1`. Add `-Uv4Path` with the path to `UV4.exe` if Keil is in an unusual folder.
6. GCC: `powershell -ExecutionPolicy Bypass -File .\tools\build_gcc.ps1`. Output is `build/stm32f103_template` as .elf, .hex and .bin.
7. Flash the image at address `0x08000000`.
8. Watch the global `g_stm32_template_data` in a debugger, or call `stm32_template_read(&data)` and check the `STM32_TEMPLATE_DATA_LOADCELL` bit before using the values.

## Where things are

| Path | What is there |
|---|---|
| `legacy/nun_dx_original/` | The only firmware project, despite the folder name |
| `legacy/nun_dx_original/Core/Inc/stm32_template_config.h` | Module switches and load-cell settings |
| `legacy/nun_dx_original/Core/Src/stm32_template_port.c` | Board handles and pin adaptation; edit when changing boards |
| `legacy/nun_dx_original/components/loadcell/` | Modbus load-cell driver and polling service |
| `legacy/nun_dx_original/components/template/` | Public API used by the application |
| `legacy/nun_dx_original/components/nun_dx/` | Optional NUN_DX device drivers, PID, FIFO and state machine |
| `legacy/nun_dx_original/app/dart_board/` | Optional dart-board OLED interface and CAN link |
| `legacy/nun_dx_original/stm32f103_template.ioc` | CubeMX configuration |
| `docs/PINOUT.md` | Default pins and resource conflicts |
| `docs/MODULES.md` | Module and API manual |
| [`tools/`](https://github.com/zzz0620/stm32f103c8t6-unified-template/tree/main/tools) | Keil project generation and build scripts |
| [`THIRD_PARTY_NOTICES.md`](https://github.com/zzz0620/stm32f103c8t6-unified-template/blob/main/THIRD_PARTY_NOTICES.md) | Origins and notices for third-party code |

## Good to know

- Not tested on a board: communication, sensor calibration and force accuracy are all unverified. The README says to check RS485 A/B polarity, slave address, baud rate, unit and decimal places first.
- Load-cell defaults: USART1 at 230400 baud 8N1, slave address 1, 20 ms polling. It reads holding registers 0x0000 (channel 1) and 0x0002 (channel 2), checks CRC16, and gets decimal places and unit from 0x0008/0x0009.
- Do not treat a zero reading as an error or as valid by itself. Check `valid_mask` and each channel status: 0 OK, -1 bad argument, -2 UART error, -3 timeout, -4 bad reply format, -5 CRC error.
- `stm32_template_read()` takes one synchronous sample on each call. There is no FreeRTOS and no background task.
- Only the load cell is on by default. Optional drivers: OLED, AHT10, AT24C64, AS5600, BH1750, MPU6050, keys, servo, ST7789, TB6612 and ZDT Emm_V5 stepper. The README advises enabling only what you need.
- Pin conflicts: the load cell uses PB6/PB7, so servo or TB6612 outputs must not use TIM4 there. The console UART and the ZDT stepper driver both default to USART3 on PB10/PB11.
- Reported GCC size: 27,920 B flash (42.60%) and 3,608 B RAM (17.62%) by default; 45,972 B flash (70.15%) and 6,128 B RAM (29.92%) with all modules on. Both builds gave 0 warnings.
- For another board, change mainly the `.ioc` file, the config header and `stm32_template_port.c`. The README does not name the force transmitter, so check its register map against the driver.
- Released under AGPL-3.0. NUN_DX, STM32 HAL/CMSIS and ZDT parts remain under their own owners' rights; see `COPYRIGHT.md` and `docs/OPEN_SOURCE_COMPLIANCE.md`.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
