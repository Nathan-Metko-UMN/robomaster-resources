# Adernal: STM32G474 supercapacitor controller and capacitor bank, NOMAD member, 2024

<!-- source: https://github.com/ZhuaX0/RoboMasterSuperCapCtrller_Adernal -->
<!-- section: electrical/supercapacitors -->
<!-- about: STM32G474 four-switch buck-boost supercapacitor controller rated 200 W, with an 11-cell 2 kJ bank, board files, firmware, simulations and documented control loop flaws. -->

Bidirectional four-switch buck-boost supercapacitor controller, wired in parallel with the chassis supply, plus an 11-cell capacitor bank. A personal release by a former NOMAD member, who explored this design in the 2023 season and finished it for 2024. It has board files, firmware, simulations and a manual.

[Repository](https://github.com/ZhuaX0/RoboMasterSuperCapCtrller_Adernal) · C · NOMAD · 2024 · license: GPL-3.0 with a non-commercial restriction · last change 2026-03-20

## What you need

- Controller chip: STM32G474CET6
- MOSFETs: STL130N6F7 (author now prefers CSD18540); gate driver: 2EDF7275KXUMA1
- Power passives: BCIHP2213-150M 15 uH inductor, ZE11000UF35V119EC0014 1000 uF capacitors
- Sensing: INA197AIDBVT (bus current), INA240A1DR (converter current), COS722SR op amp, CJ431 reference
- Bank: 11 WTR3V050F0Z-1840L cells in series (50 F, 3 V, 22 mOhm, 12 A each)
- Bank balancing: BW6103 protection chips with external AO3400A MOSFETs and resistors
- Altium for the boards, Keil for the firmware (per the library index)
- MATLAB R2022a for the Simulink loop model; Multisim for the soft-start circuit
- Robot main controller with a CAN link to the supercapacitor controller

## Build and run

1. Order controller parts from the BOM, not the schematic. The schematic part numbers are for reference and only the footprints match.
2. Open the STM32 project under `Software/` and set `LowOptZone.c` and `Safety.c` to `-O0`. The author warns of faulty control execution otherwise.
3. Implement the CAN protocol from the user manual PDF on the robot main controller. The firmware unpacks received frames and packs its replies in the UsrMsg module.
4. Choose one of the three converter modes: Silent, Work or Charge. The manual explains each mode and the safety handling.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/ZhuaX0/RoboMasterSuperCapCtrller_Adernal/blob/main/README.md) | Design rationale, part choices, control equations and known flaws (Chinese) |
| User manual PDF (V1.6, Chinese file name) | Operating modes, safety handling and CAN protocol |
| [`Hardware/`](https://github.com/ZhuaX0/RoboMasterSuperCapCtrller_Adernal/tree/main/Hardware) | Controller hardware design files |
| [`Software/`](https://github.com/ZhuaX0/RoboMasterSuperCapCtrller_Adernal/tree/main/Software) | STM32 controller firmware |
| [`CapBank/`](https://github.com/ZhuaX0/RoboMasterSuperCapCtrller_Adernal/tree/main/CapBank) | Capacitor bank board project |
| [`Picture/`](https://github.com/ZhuaX0/RoboMasterSuperCapCtrller_Adernal/tree/main/Picture) | Image folder |
| [`LICENSE`](https://github.com/ZhuaX0/RoboMasterSuperCapCtrller_Adernal/blob/main/LICENSE) | License terms; read before reuse |

## Good to know

- Limits set in firmware: 200 W maximum charge and discharge power, 13.5 A maximum on the capacitor side. Switching runs at 160 kHz and the control loop at 10 kHz.
- Control chain: bus power PID, feedforward corrected for bank ESR, then capacitor current PID. Before enabling PWM, preload the current loop integral with bank voltage / bus voltage to avoid a current surge. With a 205 W target, feedback was about 203 W.
- Known flaw: when a capacitor voltage loop takes over, the main loop integrators wind up to their limits, so the converter can respond very slowly afterward. The author says the firmware does not reach the hardware's full performance.
- Suggested fixes are untested: replace the bus power PID with feedforward on the referee system's 10 Hz buffer energy, and iterate the ESR model for better accuracy at low bank voltage.
- The INA240 can misread for about 1 us after each switching edge; the two edges together take about 32% of a cycle at 160 kHz. The author recommends low-side sensing with op amps for the converter currents, but not for bus current.
- Bank: 4.54 F, 33 V rating, 242 mOhm total ESR from the cells. It stores about 2045 J at the intended 30 V full charge. Check this against current season rules.
- 47 nF Samsung CL21B473KBCNNNC capacitors sit at key points on the supply rails to suppress 40 to 50 MHz switching noise that had disturbed the controller.
- GitHub detects no standard license. The README grants one named company commercial use from 2025-04-05 to 2026-04-05, so read `LICENSE` before any reuse.
- The README gives no flashing, calibration or bring-up steps and no measured efficiency. Its performance section is only a video link of a mecanum robot spinning. The manual is a Chinese PDF, V1.6, not read for this note.

## Known problems and fixes

- **After flashing, the STM32G474 never reaches main() in the Keil debugger** The user got it running after the author pointed to wrong boot option bytes. Check nBOOT1, nBOOT0 and nSWBOOT0 with ST-Link Utility or CubeProgrammer so it boots from flash. Exact values were not given; see ST RM0440. ([issue 1](https://github.com/ZhuaX0/RoboMasterSuperCapCtrller_Adernal/issues/1))
- **Controller stays at Vcap_Level = Risk and never enters work state with the capacitor bank at 1.5 V** This is undervoltage protection. Keep the bank at 3.5 V or higher. The author suggests precharging it with a constant current, constant voltage module. ([issue 1](https://github.com/ZhuaX0/RoboMasterSuperCapCtrller_Adernal/issues/1))
- **Why is the battery-side resistor called Ichassis_R in Simulink but battery current in the code?** Both mean the same current. The Simulink name follows the referee system, and the code name follows the actual wiring. ([issue 2](https://github.com/ZhuaX0/RoboMasterSuperCapCtrller_Adernal/issues/2))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
