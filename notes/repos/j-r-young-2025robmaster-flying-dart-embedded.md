# Dart launcher firmware for STM32F427, TRoMaC (Taiyuan Univ. of Technology), RM2025

<!-- source: https://github.com/J-R-Young/2025RobMaster-Flying-Dart-Embedded -->
<!-- section: embedded/dart-drone-control -->
<!-- about: STM32F427 and FreeRTOS firmware for TRoMaC's 2025 dart launcher: 9 motors on two CAN buses, 4-dart auto-loading, self-homing, vision aiming and firing interlocks. -->

Embedded control code for a RoboMaster 2025 dart launcher by team TRoMaC; the README claims a national first prize. It runs 9 motors and the release servo through loading, vision aiming and firing of 4 darts. The author says it was used in 11 official matches. The README is short and has unfilled placeholders.

[Repository](https://github.com/J-R-Young/2025RobMaster-Flying-Dart-Embedded) · C · TRoMaC (Taiyuan University of Technology) · 2025 · license: Conflicting: LICENSE file is MIT, README says all rights reserved · last change 2026-09-14 · **[Code tour](../code-tours/j-r-young-2025robmaster-flying-dart-embedded.md)**

## What you need

- Main controller with STM32F427VET6 (as named in the README)
- 6x M3508 motors
- 2x M2006 motors
- 1x GM6020 motor
- PWM servo for dart release (model not stated)
- Onboard computer running separate vision software, linked by UART
- Referee system UART link
- Keil MDK 5 and STM32CubeMX
- FreeRTOS and STM32 HAL (folders for both are in the repository)

## Build and run

1. Clone the repository: `git clone https://github.com/J-R-Young/2025RobMaster-Flying-Dart-Embedded.git`
2. Open the Keil project. The README calls it `Project.uvprojx` without giving a folder; look in `MDK-ARM/` first.
3. Build in Keil MDK 5 and flash the STM32F427 main controller.
4. To change pins or peripherals, open `2025_Flying_Dart.ioc` in STM32CubeMX and regenerate the initialization code.
5. At power-on, let 5 motors find their zero positions by stall detection. The README gives about 1.5 minutes from power-on to ready to fire.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/J-R-Young/2025RobMaster-Flying-Dart-Embedded/blob/main/README.md) | Feature list, motor counts, match results and short build steps, in Chinese |
| [`Task/`](https://github.com/J-R-Young/2025RobMaster-Flying-Dart-Embedded/tree/main/Task) | Main control logic; the README names Dart.c and Auto_Load.c (automatic loading) |
| [`Core/`](https://github.com/J-R-Young/2025RobMaster-Flying-Dart-Embedded/tree/main/Core) | main.c and peripheral setup: can.c, gpio.c, usart.c |
| [`2025_Flying_Dart.ioc`](https://github.com/J-R-Young/2025RobMaster-Flying-Dart-Embedded/blob/main/2025_Flying_Dart.ioc) | STM32CubeMX configuration for pins, clocks and peripherals |
| [`MDK-ARM/`](https://github.com/J-R-Young/2025RobMaster-Flying-Dart-Embedded/tree/main/MDK-ARM) | Probably the Keil project, judging by the folder name |
| [`Application/`](https://github.com/J-R-Young/2025RobMaster-Flying-Dart-Embedded/tree/main/Application) | Not described in the README |
| [`HDK/`](https://github.com/J-R-Young/2025RobMaster-Flying-Dart-Embedded/tree/main/HDK) | Not described in the README |
| [`Libraries/`](https://github.com/J-R-Young/2025RobMaster-Flying-Dart-Embedded/tree/main/Libraries) | Not described in the README |
| [`Middlewares/`](https://github.com/J-R-Young/2025RobMaster-Flying-Dart-Embedded/tree/main/Middlewares) | FreeRTOS |
| [`Drivers/`](https://github.com/J-R-Young/2025RobMaster-Flying-Dart-Embedded/tree/main/Drivers) | STM32 HAL and CMSIS |
| [`LICENSE`](https://github.com/J-R-Young/2025RobMaster-Flying-Dart-Embedded/blob/main/LICENSE) | License file; GitHub detects it as MIT |

## Good to know

- License terms conflict: GitHub detects MIT, but the README reserves all rights and bars modification, redistribution, and commercial or competition use without permission. Ask the author before reusing code.
- Motors are split by function over CAN1 and CAN2 to lower bus load: 5 for loading, 3 for energy storage (charging the launch mechanism), 1 for aiming. Control uses cascade PID and runs on a 2 ms period.
- The state machine has four states: standby, aim, fire, recover. It supports single or continuous fire from a 4-dart magazine, at about 4 s per cycle.
- The servo releases only when the mechanism is in position, vision is aligned, the green light is recognized, and the 15 s firing window has not expired.
- Aiming feeds the pixel error from the vision computer into a motor speed loop. If the target is lost, the launcher sweeps to find it again. The top-level listing shows no vision code folder.
- The author reports about 110 shots in 11 official matches (southern regional and national finals) with 0 accidental launches and 0 jams. No hit rate or accuracy figure is given.
- Missing from the README: wiring, CAN IDs, the UART protocol for vision, PID tuning steps and mechanical drawings. The architecture picture and portfolio PDF link are unfilled placeholders.
- The README's opening line says STM32F407, but its body and the GitHub description say STM32F427. Check the chip in the .ioc file before flashing.
- For another launcher, expect to recheck motor assignment, travel limits, homing stall thresholds, PID gains and the vision message format. The README gives no porting guide.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
