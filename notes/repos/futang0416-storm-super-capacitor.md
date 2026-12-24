# Storm Super Capacitor: STM32G474 supercapacitor firmware reworked from HKUST 2025

<!-- source: https://github.com/futang0416/Storm_Super_Capacitor -->
<!-- section: electrical/supercapacitors -->
<!-- about: STM32G474 firmware for a four-switch buck-boost supercapacitor controller, reworked from the HKUST 2025 design, with a Keil project but no schematic or PCB. -->

Firmware for a supercapacitor controller that stores spare chassis power and releases it during acceleration while respecting the referee power limit. It reworks the HKUST 2025 open-source design; the author's own team is not named. Firmware only: no board files are listed.

[Repository](https://github.com/futang0416/Storm_Super_Capacitor) · C · 2025 · license: MIT (README badge only, no license file) · last change 2026-04-27

## What you need

- STM32G474RET6 microcontroller on a four-switch synchronous buck-boost board
- Inductor: high-current molded type, 10 to 22 uH
- Low on-resistance N-channel MOSFETs (no part number given)
- Capacitor bank: 6 to 10 supercapacitors of 2.7 V / 50 F in series
- Precision current-sense resistors, 1 to 5 mOhm
- Keil MDK v5.30 or later, or STM32CubeIDE
- STM32G4 software package
- Adjustable DC supply with current limit for first power-up
- VOFA+ or similar plotting tool, with an FDCAN-to-serial adapter

## Build and run

1. Clone the repository and install the STM32G4 software package.
2. Open the Keil project in `MDK-ARM/`, or open `power.ioc` in the STM32 tools.
3. Set the sampling coefficients in `user_adc.h` to match your sensing circuit, e.g. `#define VOLTAGE_SAMPLE_RATIO 11.0f` (an example voltage divider ratio).
4. Build and download to the STM32G4 board.
5. For first power-up, use an adjustable DC supply limited to 1 A or less. Wear eye protection and have a physical fuse in the circuit.
6. Tune the inner current loop first, until inductor current follows its setpoint. Watch waveforms in VOFA+ through an FDCAN-to-serial adapter.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/futang0416/Storm_Super_Capacitor/blob/main/README.md) | Overview, hardware values, setup and debugging advice (Chinese) |
| [`UserApp/`](https://github.com/futang0416/Storm_Super_Capacitor/tree/main/UserApp) | Application code, kept separate from the low-level drivers; the README places the files below here |
| supercap_ctrl.c (in UserApp/) | Buck-boost mode switching and constant-power state machine |
| user_hrtim.c (in UserApp/) | HRTIM setup, duty cycle updates and dead time |
| user_adc.c (in UserApp/) | Bus voltage, capacitor voltage and inductor current sampling and filtering |
| pid.c (in UserApp/) | Discrete PID with anti-windup and output limits |
| user_can.c (in UserApp/) | FDCAN commands (power setting, enable) and status reporting |
| user_task.c (in UserApp/) | 500 Hz / 1 kHz task scheduling |
| User_Interface.c (in UserApp/) | Global control variables and system initialization entry |
| [`power.ioc`](https://github.com/futang0416/Storm_Super_Capacitor/blob/main/power.ioc) | STM32CubeMX pin and peripheral configuration |
| [`MDK-ARM/`](https://github.com/futang0416/Storm_Super_Capacitor/tree/main/MDK-ARM) | Keil project folder |
| [`Core/`](https://github.com/futang0416/Storm_Super_Capacitor/tree/main/Core) | STM32CubeMX project code folder |

## Good to know

- No schematic, PCB or bill of materials is listed. You need the original HKUST 2025 hardware files or your own compatible board, and the README gives no link to the HKUST release.
- Control is nested: an inner inductor current loop, and an outer loop on capacitor voltage or input power that adjusts charging current from measured chassis power. PWM comes from the STM32G4 high-resolution timer (HRTIM).
- The README states a control frequency of 100 to 200 kHz, with separate tasks at 500 Hz and 1 kHz.
- Protection uses the STM32 internal comparators for cycle-by-cycle current limiting. The internal op-amps amplify the current-sense signal, which reduces external parts.
- The state machine covers precharge, standby, constant-power charging, discharge assist and fault protection.
- It reports capacitor voltage, power reserve and input current to the main controller over FDCAN, described as compatible with classic CAN. The README does not give message IDs, frame layout or bit rate, so read `user_can.c`.
- No efficiency, power or match test results are given, and the README does not say what was changed from the HKUST code. Treat it as unproven until bench tested.
- The README says MIT License and asks users to keep the original copyright notice, but no LICENSE file is listed and GitHub shows none. Check the terms of the HKUST original too.
- The repository was created and last changed on 2026-04-27. Two `hs_err_pid` log files at the top level look like leftover tool crash logs, not part of the firmware.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
