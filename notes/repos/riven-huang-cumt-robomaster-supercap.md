# CUMT Cubot bidirectional supercapacitor board (STM32F334), 2023

<!-- source: https://github.com/Riven-Huang/cumt-RoboMaster-SuperCap -->
<!-- section: electrical/supercapacitors -->
<!-- about: Bidirectional buck-boost supercapacitor board with 200 W maximum charge power, STM32F334 firmware, PCB project and Gerbers, by CUMT team Cubot for swerve infantry and hero robots. -->

A buck-boost supercapacitor board with firmware from team Cubot, China University of Mining and Technology, for swerve infantry and friction wheel hero robots. It stores unused chassis power and returns it later. PCB project, Gerbers and code are listed; two hardware issues remain open.

[Repository](https://github.com/Riven-Huang/cumt-RoboMaster-SuperCap) · C · CUBOT (China University of Mining and Technology) · license: CERN-OHL-S v2 · last change 2026-02-25

## What you need

- STM32F334C8Tx microcontroller
- 24 V battery input
- Supercapacitor bank, 26 V target voltage
- RoboMaster main controller that sends power commands over CAN
- Keil MDK-ARM
- STM32CubeMX for configuration changes
- J-Link or ST-Link programmer
- LCEDA (EasyEDA) to edit the PCB project

## Build and run

1. Get the board made from the Gerber files; `manufacture/` is the likely location.
2. Open `F334_series.uvprojx` in Keil MDK-ARM. The README places the Keil project in an `MDK-ARM/` folder.
3. Select STM32F334C8Tx as the target chip.
4. Recalibrate the ADC fit parameters in the code for the sampling chips on your board.
5. Build the project to produce a hex file.
6. Flash the hex file with a J-Link or ST-Link.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Riven-Huang/cumt-RoboMaster-SuperCap/blob/main/README.md) | Specifications, control flow, build steps and known problems |
| [`program/`](https://github.com/Riven-Huang/cumt-RoboMaster-SuperCap/tree/main/program) | Firmware, judging by the folder name; the README tree uses an older name |
| [`circuit/`](https://github.com/Riven-Huang/cumt-RoboMaster-SuperCap/tree/main/circuit) | PCB design, judging by the folder name; the README lists an LCEDA `.epro` project dated 2023-06-19 |
| [`manufacture/`](https://github.com/Riven-Huang/cumt-RoboMaster-SuperCap/tree/main/manufacture) | Gerber files, judging by the folder name |
| [`Screenshots/`](https://github.com/Riven-Huang/cumt-RoboMaster-SuperCap/tree/main/Screenshots) | Product pictures |
| `function.c` | In `MDK-ARM/bsp_user/` of the firmware: core control logic, state machine and mode switching |
| `power_calc.c` | Same folder: ADC sampling and power calculation |
| `drv_can.c` | Same folder: receives power commands and sends capacitor status |
| `drv_pid.c` | Same folder: PID controller |
| `F334_series.ioc` | STM32CubeMX configuration, in the firmware project |
| [`LICENSE`](https://github.com/Riven-Huang/cumt-RoboMaster-SuperCap/blob/main/LICENSE) | CERN-OHL-S v2 text |

## Good to know

- Maximum charge power is 200 W and HRTIM PWM runs at 46.08 kHz. No efficiency, discharge power, capacitance or test results are given.
- One power stage handles charge and discharge, with PID loops for voltage, current and power. Listed protections: overvoltage, undervoltage, overcurrent and short circuit.
- Unsolved: with 9025 motors, the TVS diodes inside the motor ESC may burn out.
- The shielded inductor limits current capacity. The authors advise replacing it with a toroidal inductor.
- Early boards blew up at power-on. The authors report this fixed by feedforward that suppresses the inrush; soft start is also used.
- Buck/boost mode is chosen from duty cycle instead of voltage, because voltage-based switching was unstable.
- ADC fit parameters differ between batches of sampling chips, so each build needs its own calibration.
- The README gives no CAN IDs or message format, bill of materials, assembly guide or wiring guide. Read `drv_can.c` for the CAN protocol. Its folder tree also does not match the current top-level names.
- License is CERN-OHL-S v2: commercial use is allowed, but distributed derivatives must publish source under the same license. STM32 HAL is BSD-3-Clause and CMSIS is Apache 2.0.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
