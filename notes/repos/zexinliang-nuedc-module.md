# NUEDC_Module: STM32 contest firmware modules, including a GM6020 CAN driver

<!-- source: https://github.com/ZexinLiang/NUEDC_Module -->
<!-- section: embedded/drivers -->
<!-- about: Standalone STM32 Keil projects from an electronics contest, including a GM6020 CAN motor driver for STM32F407, two 2-axis gimbals and a multi-board link demo. -->

Nine separate STM32 modules written for NUEDC, a Chinese national electronics design contest, and related robotics practice. One of them, `power`, is configuration only. For RoboMaster use, the relevant one is a GM6020 gimbal motor driver over CAN on STM32F407. It is not complete robot firmware, and no RoboMaster team is named.

[Repository](https://github.com/ZexinLiang/NUEDC_Module) · C · license: MIT · last change 2026-07-08

## What you need

- STM32F407 board with CAN transceiver (`GM6020`)
- RoboMaster GM6020 motor (`GM6020`)
- STM32F103 board (most other modules)
- STM32G431 board (`25CG431`)
- Nextion serial display (`25C`)
- Keil MDK-ARM 5 (uVision 5) with ARM Compiler 5 or 6
- Keil device pack for the chip: STM32F1xx_DFP, STM32G4xx_DFP or STM32F4xx_DFP
- STM32CubeMX, to change pins or peripherals
- ST-Link programmer

## Build and run

1. Install Keil MDK-ARM 5 and the device pack for your chip, for example `Keil::STM32F4xx_DFP` for the GM6020 module.
2. Open `<Module>/MDK-ARM/<Module>.uvprojx` in uVision, for example with `GM6020` as `<Module>`. This does not apply to `power` (`.ioc` only) or `thresholedAdjustBoard` (firmware in `code/`).
3. Build with F7. Output goes to `MDK-ARM/Objects/` and `MDK-ARM/Listings/`.
4. Flash with an ST-Link (Debug, Settings, Flash Download, Program), or use the generated `.hex`.
5. To change pins or peripherals, open the module's `.ioc` in STM32CubeMX, regenerate the code, then rebuild in Keil.

## Where things are

| Path | What is there |
|---|---|
| [`GM6020/`](https://github.com/ZexinLiang/NUEDC_Module/tree/master/GM6020) | GM6020 gimbal motor driver over CAN for STM32F407, with a board support layer in `Bsp/` |
| [`BrushlessServoGimbal/`](https://github.com/ZexinLiang/NUEDC_Module/tree/master/BrushlessServoGimbal) | 2-axis brushless gimbal for camera or laser stabilization, STM32F103 |
| [`2DGGimbal/`](https://github.com/ZexinLiang/NUEDC_Module/tree/master/2DGGimbal) | 2-axis stepper gimbal with PID control for vision-based target tracking, STM32F103 |
| [`multiBoardDemo/`](https://github.com/ZexinLiang/NUEDC_Module/tree/master/multiBoardDemo) | Master/slave data exchange between boards, STM32F103 |
| [`25C/`](https://github.com/ZexinLiang/NUEDC_Module/tree/master/25C) | Programmable power/load control board with Nextion display, STM32F103; also has an IAR project in `EWARM/` |
| [`25CG431/`](https://github.com/ZexinLiang/NUEDC_Module/tree/master/25CG431) | Port of the power control module to STM32G431 |
| [`SanZiQi/`](https://github.com/ZexinLiang/NUEDC_Module/tree/master/SanZiQi) | Tic-tac-toe robot: manipulator motion and game logic, STM32F103 |
| [`thresholedAdjustBoard/`](https://github.com/ZexinLiang/NUEDC_Module/tree/master/thresholedAdjustBoard) | Threshold adjustment board: firmware in `code/`, circuit board design in `PCB/`, plus Python helper scripts |
| [`power/`](https://github.com/ZexinLiang/NUEDC_Module/tree/master/power) | STM32CubeMX `.ioc` configuration only, no application code |
| [`README.md`](https://github.com/ZexinLiang/NUEDC_Module/blob/master/README.md) | Module list, layout and build steps in English and Chinese |

## Good to know

- The README is already in English, with a Chinese version below it. The language of the code comments is not stated.
- The README does not give the GM6020 wiring, CAN ID, bit rate, control mode or PID gains. Read the code in `GM6020/` before connecting a motor.
- The README describes no referee system, power limit, shooter, chassis or auto-aim code. Treat the modules as separate examples, not a robot code base.
- The two gimbal modules run on STM32F103 and are separate from the GM6020 driver. The README does not describe a gimbal built with GM6020 motors.
- The bus or protocol used by `multiBoardDemo` is not named in the README.
- No test results, tuning data or wiring diagrams are mentioned in the README.
- Most modules follow the STM32CubeMX layout: `Core/` for application code, `Drivers/` for HAL and CMSIS, `MDK-ARM/` for the Keil project. `thresholedAdjustBoard` and `power` differ.
- Build output, including `.hex` files, is excluded from git, so you must compile before flashing.
- MIT License. The repository was created 2025-05-09, last changed 2026-07-08, and has 2 stars.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
