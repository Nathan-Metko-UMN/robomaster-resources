# RM2024 Supercapacitor Controller: KiCad boards and STM32F334 firmware, HKUST ENTERPRIZE

<!-- source: https://github.com/hkustenterprize/RM2024-SuperCapacitorController -->
<!-- section: electrical/supercapacitors -->
<!-- about: KiCad boards and C++ firmware for an STM32F334 four-switch buck-boost supercapacitor controller, by HKUST ENTERPRIZE for the 2024 season. -->

A supercapacitor controller module from ENTERPRIZE (Hong Kong University of Science and Technology) for the 2024 season. It is a two-board four-switch buck-boost converter run by an STM32F334. The repository holds KiCad projects for both boards, C++ firmware and a calibration spreadsheet.

[Repository](https://github.com/hkustenterprize/RM2024-SuperCapacitorController) · C · ENTERPRIZE (Hong Kong University of Science and Technology) · 2024 · license: GPL-3.0 · last change 2026-10-01 · **[Code tour](../code-tours/hkustenterprize-rm2024-supercapacitorcontroller.md)**

## What you need

- Control board: SuperCap2024_Control V1.1R (F3, ISOPWR)
- Power board: SuperCap2024_Power V1.2R
- MCU: STM32F334R8Tx
- J-Link probe and SEGGER Ozone for flashing
- arm-none-eabi-gcc toolchain and make (MSYS2 on Windows)
- STM32CubeMX to open or change the .ioc project
- KiCad for the board files, or KiCanvas to view them in a browser

## Build and run

1. Preview the schematics and PCBs through the KiCanvas links in the README, then open the two projects under `hardware/` in KiCad to order boards.
2. Install the GCC environment. On Windows the README uses MSYS2, with its directories added to the system PATH.
3. Install `arm-none-eabi-gcc`.
4. Build with `make -j HARDWARE_ID=xxx`, replacing xxx with the ID of your board. The build stops with an error if HARDWARE_ID is missing.
5. Check that `build/RM2024-SuperCap-F3-V1R.elf` exists. That file means the build succeeded.
6. Create a new project in Ozone, open the `.elf` file and flash the MCU through J-Link.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/hkustenterprize/RM2024-SuperCapacitorController/blob/master/readme.md) | Chinese README: file layout, build steps, wiring picture, KiCanvas preview links |
| [`hardware/`](https://github.com/hkustenterprize/RM2024-SuperCapacitorController/tree/master/hardware) | KiCad projects for the control board (V1.1R) and the power board (V1.2R) |
| [`Core/Src/PowerManager.cpp`](https://github.com/hkustenterprize/RM2024-SuperCapacitorController/blob/master/Core/Src/PowerManager.cpp) | Power management source; by its name, the main place to read the control logic |
| [`Core/Src/SuperCap.cpp`](https://github.com/hkustenterprize/RM2024-SuperCapacitorController/blob/master/Core/Src/SuperCap.cpp) | Supercapacitor application source |
| [`Core/Inc/Config.hpp`](https://github.com/hkustenterprize/RM2024-SuperCapacitorController/blob/master/Core/Inc/Config.hpp) | Configuration header; check it first when adapting to your own board |
| [`Core/Src/Communication.cpp`](https://github.com/hkustenterprize/RM2024-SuperCapacitorController/blob/master/Core/Src/Communication.cpp) | Communication source; the project also has CAN and USART peripheral files |
| [`Core/Src/IncrementalPID.cpp`](https://github.com/hkustenterprize/RM2024-SuperCapacitorController/blob/master/Core/Src/IncrementalPID.cpp) | Incremental PID controller |
| [`Core/Inc/calibration.hpp`](https://github.com/hkustenterprize/RM2024-SuperCapacitorController/blob/master/Core/Inc/calibration.hpp) | Calibration header |
| [`Calibration/cal.xlsx`](https://github.com/hkustenterprize/RM2024-SuperCapacitorController/blob/master/Calibration/cal.xlsx) | Excel sheet used for calibration |
| [`RM2024-SuperCap-F3-V0.2.ioc`](https://github.com/hkustenterprize/RM2024-SuperCapacitorController/blob/master/RM2024-SuperCap-F3-V0.2.ioc) | STM32CubeMX project with the pin and peripheral setup |
| [`SuperCap-F3.mk`](https://github.com/hkustenterprize/RM2024-SuperCapacitorController/blob/master/SuperCap-F3.mk) | The team's shared make library |
| [`STM32F334R8Tx_SuperCap_FLASH.ld`](https://github.com/hkustenterprize/RM2024-SuperCapacitorController/blob/master/STM32F334R8Tx_SuperCap_FLASH.ld) | Modified linker script in use, paired with `startup_stm32f334x8_SuperCap.s` |

## Good to know

- Library index figures, not in the README: 24 V, 15 A continuous, 50 x 66 x 24 mm, under 100 RMB per module.
- The design report is not in the file tree. The README says it is on the GitHub Releases page; the library index lists it as 48 pages.
- The README does not explain what HARDWARE_ID values mean, how to use the calibration sheet, or the CAN message format. Look in the report and in `Core/`.
- Porting: user code sits in `Core/` and mostly goes through the STM32 HAL. The README names the STM32G474 as a possible development MCU. HRTIM and ADC setup must be changed by hand.
- The README lists `CMakeLists.txt` and `CMakeLists_template.txt` for CLion, but neither is in the top-level file list. Use the Makefile.
- The startup file and linker script in use are the edited SuperCap versions, not the CubeMX originals. Keep them if you regenerate the project.
- According to the library index, the team's 2025 post still recommends this design over its newer one, which is harder to tune.
- License is GPL-3.0: if you distribute modified versions, you must release their source under the same license.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
