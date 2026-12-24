# SC5.5 supercapacitor controller board, PnX (HKUST Guangzhou), RoboMaster 2025

<!-- source: https://github.com/HKUSTGZ-ROBOMASTER-PNX/RM25_SC5.5_OpenSource -->
<!-- section: electrical/supercapacitors -->
<!-- about: STM32G474 buck-boost supercapacitor controller from PnX (2025) with PCB, firmware and test data; the board ran at a regional, but the published firmware is only bench-tested. -->

A 68 x 45 mm bidirectional buck-boost supercapacitor controller with schematics, PCB, firmware and test records. PnX ran the board on its hero, omni wheel infantry, parallel leg infantry and sentry at the 2025 regional. The published October 2025 firmware is a rewrite tested only on a bench.

[Repository](https://github.com/HKUSTGZ-ROBOMASTER-PNX/RM25_SC5.5_OpenSource) · C · PnX (Hong Kong University of Science and Technology, Guangzhou) · 2025 · license: GPL-3.0 · last change 2026-03-04 · **[Code tour](../code-tours/hkustgz-robomaster-pnx-rm25-sc5-5-opensource.md)**

## What you need

- STM32G474CBT6 MCU at 100 MHz, 8 MHz active oscillator
- MOSFETs: CSD18540 or HYG025N06LS1C2; gate drivers: SLM27211
- Inductor: 15 uH, SER2918H-153 or PQ2918 type
- Sensing: INA240A2, REF3030, LTC8333XC5/R6, LTC8631XT5/R6
- Supplies: LGS5148 (24 V to 10 V to 5 V), LGS5116B (digital 3.3 V), HE9073A33M5R LDO
- CAN transceiver: SIT1044QTK/3
- Tools: LCEDA Professional (PCB), Keil (debug), STM32 LL library, C and C++
- Bench: adjustable supply, electronic load, oscilloscope, multimeter
- Soldering: hot air, hot plate, iron, 183 C leaded paste

## Build and run

1. Order the 4-layer PCB with JLCPCB economy SMT, using the fabrication files in the engineering folder. Default stackup: FR4, 1.6 mm, 7628, 1 oz outer and 0.5 oz inner copper.
2. Solder the 24 V to 10 V and 10 V to 5 V stages and the battery XT30, then the 3.3 V and 3 V reference parts. Check for shorts, then power at 24 V, 0.2 A and measure every rail.
3. Solder the remaining sense resistors and analog parts and measure the analog outputs. Then solder the MCU.
4. In `BuckBoostController.cpp`, set `debug_pwm_set` to 29000 and `debug_flag` and `debug_check_flag` to true (fixed duty cycle, no protection). Flash, then check ADC readings in Keil and HRTIM and CAN waveforms on an oscilloscope.
5. Solder the gate drivers and check gate waveforms; supply power should be under 0.5 W. Then fit MOSFETs, capacitors and diodes with the hot plate at 220 C, and check diode drops with a multimeter.
6. Fit the inductor, through-hole capacitors, TVS diodes and last XT30. Check for shorts, then power up: expect under 1 W idle and about 3.5 V at the capacitor port.
7. Set the supply to 24 V, 1 A and test the capacitor port with a 5 A constant-current load.
8. Fit y = a*x + b for the 5 ADC channels with 5 points each, fit the duty cycle formulas, then tune the PID loops using a current probe.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/RM25_SC5.5_OpenSource/blob/main/README.md) | Full write-up in Chinese: theory, schematic, layout, firmware, tests, soldering order, version history |
| [`Readme.html`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/RM25_SC5.5_OpenSource/blob/main/Readme.html) | HTML file at the top level, by its name a copy of the write-up |
| Code folder (Chinese name) | STM32G474 firmware. Start with `main.cpp` (`SystemClock_Config`), `BuckBoostController.cpp` and the function `bsp_hrtim_set` |
| Engineering files folder (Chinese name) | Hardware design files; its fabrication subfolder holds the parts list |
| Test records folder (Chinese name) | Test records, including a PDF of a Mathematica calibration fit |
| Reference material folder (Chinese name) | Reference documents; contents not listed |
| Pictures folder (Chinese name) | Images, by its name; contents not listed |
| [`LICENSE`](https://github.com/HKUSTGZ-ROBOMASTER-PNX/RM25_SC5.5_OpenSource/blob/main/LICENSE) | GPL-3.0 |

## Good to know

- Measured by the team: 0.8 W idle (24 V in, 25.1 V out); 97.6% efficiency from 45 to 200 W and 98.2% peak at 100 W (24 V in, 12 V out, wire loss removed); 20 A maximum output.
- Known firmware gaps: no robot test, no feedforward control, unfinished board-to-board CAN, CAN filter off, noisy input current sensing, and error in the maximum-voltage fit.
- An update with feedforward and full CAN communication was planned for late December 2025. The repository last changed 2026-03-04, but the README does not say whether that update arrived.
- Pushing an unpowered robot destroyed earlier boards: motor back-voltage started the converter. Version 5.4 raised the 24 V to 10 V enable threshold to about 17 V. Keep this divider.
- PWM is 100 kHz. HRTIM burst mode cuts switching on the always-on side to 6.25 kHz. Burst mode disturbs dead time and idle output levels, so the authors advise testing peripheral changes on a minimal G474 board.
- ADC sampling is triggered by HRTIM, one channel per trigger, so all 5 channels update at 20 kHz. Stated resolution is about 0.01 V and 0.02 A.
- Hard to solder: 0402 parts and vias in pads. Yield was about 80% on versions 5.2 and 5.4, and the authors expect 5.5 to be harder. Ten boards cost about 150 RMB with parts and SMT.
- The authors advise against copying the whole design because it includes experimental circuits. They warn that the UCC27211 gate driver has undervoltage lockout faults and use SLM27211 instead.
- Ignore some schematic part numbers (BSC028N06NS, input and output capacitors) and use the parts list. The README gives no Keil version, build steps or CAN message format.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
