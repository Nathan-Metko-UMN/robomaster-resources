# PSP_supercapacitor: two-phase supercapacitor controller, Pacific Spirit (UBC), RM2024

<!-- source: https://github.com/wele0612/PSP_supercapacitor -->
<!-- section: electrical/supercapacitors -->
<!-- about: Robot-tested RM2024 supercapacitor controller from Pacific Spirit (UBC): STM32G474 firmware with CAN, a PCB project on OSHWHUB and a Chinese technical report. -->

STM32G474 firmware and a Chinese design report for a supercapacitor module that stores spare chassis power and releases it at peaks, to get around the chassis power limit. Made by Pacific Spirit (University of British Columbia). Version V1.2.2, tested on a robot. The PCB project is hosted on OSHWHUB.

[Repository](https://github.com/wele0612/PSP_supercapacitor) · C · Pacific Spirit (University of British Columbia) · 2024 · license: GPL-3.0; documents CC BY-SA · last change 2026-03-29 · **[Code tour](../code-tours/wele0612-psp-supercapacitor.md)**

## What you need

- Supercapacitor controller PCB V1.2.2 (schematic and layout on OSHWHUB, not in the listed repository files)
- STM32G474 main controller (linker script is for STM32G474RB)
- REF3033 (3.3 V) or REF3030 (3.0 V) ADC voltage reference
- Capacitor bank whose full voltage matches the value defined in the firmware
- CAN connection to the robot, GH 2-pin connector
- Debug probe supported by OpenOCD, for example ST-Link or CMSIS-DAP
- arm-none-eabi GCC (developed with 12.2.0) and GNU make 4.4
- OpenOCD 0.12.0
- VS Code with the `cortex-debug` extension (for debugging)

## Build and run

1. Get the PCB project from https://oshwhub.com/ltyxh/psp-zhan-dui-duo-xiang-chao-dian and order boards, preferably with factory SMT assembly. Build several so a single bad solder joint is easier to rule out.
2. Check which reference chip is fitted (REF3030 or REF3033) and set the matching reference voltage in the header `dcdc.h`. Also check that the full capacitor voltage in the firmware matches your bank.
3. Install GNU make, `gcc-arm-none-eabi` and OpenOCD, and add each to PATH (for OpenOCD, its `bin` folder). Create an environment variable `OPENOCD_HOME` that points to the OpenOCD folder.
4. Edit `flash.mk`: set the project name, the MCU target (example `stm32g4x`) and the debug probe interface (example `stlink-v2`). The name must match the built ELF file. These may already be set.
5. Run `make` to build only, or `make -f flash.mk` to build and flash.
6. To debug, create `.vscode/launch.json` from the README template, fill in the ELF name, the OpenOCD path, the probe and `stm32g4x`, then start `Debug with OpenOCD` in VS Code.
7. Connect CAN with the correct polarity and implement the messages described in `USER/Inc/cap_canmsg_protocal.h` on the robot's main controller.

## Where things are

| Path | What is there |
|---|---|
| [`USER/`](https://github.com/wele0612/PSP_supercapacitor/tree/master/USER) | Main control code, kept as separate as possible from generated code |
| `USER/Inc/cap_canmsg_protocal.h` | CAN message protocol |
| [`Core/`](https://github.com/wele0612/PSP_supercapacitor/tree/master/Core) | STM32CubeMX generated project code |
| [`Drivers/`](https://github.com/wele0612/PSP_supercapacitor/tree/master/Drivers) | Driver code for the STM32 project |
| [`supercapv4.ioc`](https://github.com/wele0612/PSP_supercapacitor/blob/master/supercapv4.ioc) | STM32CubeMX project: pins, clocks and peripherals |
| [`Makefile`](https://github.com/wele0612/PSP_supercapacitor/blob/master/Makefile) | Firmware build |
| [`flash.mk`](https://github.com/wele0612/PSP_supercapacitor/blob/master/flash.mk) | Build and flash through OpenOCD; set project name, target and probe here |
| [`STM32G474RBTx_FLASH.ld`](https://github.com/wele0612/PSP_supercapacitor/blob/master/STM32G474RBTx_FLASH.ld) | Linker script |
| [`README.md`](https://github.com/wele0612/PSP_supercapacitor/blob/master/README.md) | Chinese setup guide, troubleshooting and version history, with a short English summary at the end |
| PDF in the top folder (Chinese file name) | RM2024 supercapacitor technical report, 21 pages, Chinese only: design, project notes and hardware tests |

## Good to know

- Most common mistake: the ADC reference in `dcdc.h` does not match the chip on the board. Several teams that copied the design hit this. REF3030 is the safer part, because REF3033 cannot output 3.3 V correctly if the 3.3 V supply sags.
- Design: phases in parallel, each a four-switch buck-boost converter. The library index lists two phases and a 350 kHz control loop.
- The README states a 1200 W maximum (20 V, 60 A). According to the library index, this is a calculated limit and the firmware caps capacitor current at 13.8 A, so do not plan around 1200 W.
- Current response: the Chinese text says tens to hundreds of microseconds, the English text says under 200 us.
- Hand soldering may give a low yield. The authors strongly advise factory SMT; the parts list is cost-optimized for JLCPCB. To save money, have only passives placed and solder the MCU and other costly parts by hand.
- If a board fails, first check the soldering of the DC-DC converter, the MOSFET drivers and the current-sense amplifiers. The vertical and flat GH 2-pin CAN connectors have opposite polarity, so choose the right board version.
- V1.0 (UCC27211 drivers) often burned out at power-up, as did UCC27201 in V1.1/V1.2; LM5106 was more stable. V1.2.2 added RC filters on the PWM signals, and the stability problems did not return.
- Avoid the older V0.1 and V0.2 designs on OSHWHUB. V0.1 has serious current-sensing problems, and V0.2 (SC8802 chip) tends to go unstable at high loop frequency.
- Code is GPL-3.0 and documents are CC-BY-SA: credit the source and share changes under the same license. Demo video: https://www.bilibili.com/video/BV1VtHreHE9r

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
