# OPEN_SUP_CUP: two-phase buck-boost supercapacitor controller, GUET Evolution, RM2024

<!-- source: https://github.com/suifengyingzhu/OPEN_SUP_CUP -->
<!-- section: electrical/supercapacitors -->
<!-- about: RM2024 two-phase bidirectional buck-boost supercapacitor controller from GUET Evolution: PCB files, manuals, PC tool and test data, 20 A continuous, no firmware source. -->

Supercapacitor control board that moves chassis energy in both directions through a two-phase, 4-MOSFET-per-phase buck-boost converter. Built by team Evolution (Guilin University of Electronic Technology) and used in 2024 matches. PCB files, manuals, PC tool and test results are published; firmware source is not.

[Repository](https://github.com/suifengyingzhu/OPEN_SUP_CUP) · Evolution (Guilin University of Electronic Technology) · 2024 · license: GPL-2.0 · last change 2024-10-26

## What you need

- Controller board made from the files in `PCB/` (Altium, V6.2 per the library index; about 200 RMB per board)
- STM32G474 microcontroller (per the library index)
- Eight MOSFETs, four per phase (part number not given in the README; choose for low Rds(on) and low gate charge)
- LM5109 half-bridge gate drivers, 1 A drive current
- Molded inductors with 30 A saturation current, one per phase
- Supercapacitor bank, 2-30 V at the capacitor port (bank design not described in the README)
- 8-30 V input supply
- PC for the team's desktop tool, which downloads the firmware

## Build and run

1. Read the two PDF manuals in the top level first: one covers the power control module, the other the PC tool. Both have Chinese file names.
2. Have the board made and assembled from the design files in `PCB/`. The current-sense amplifier for output current can be left off, since the firmware does not use it.
3. Unpack the PC tool zip in the top level and use it to download the firmware to the board. The README gives no detailed steps; see the PC tool manual.
4. If a latching protection trips, clear the fault, then power-cycle the board to reset it.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/suifengyingzhu/OPEN_SUP_CUP/blob/main/README.md) | Topology, control method, loss analysis, ratings, protections and the full test report (Chinese) |
| [`PCB/`](https://github.com/suifengyingzhu/OPEN_SUP_CUP/tree/main/PCB) | Board design files: Altium schematics and PCB |
| Power control module manual (PDF, top level, Chinese file name) | User manual for the controller board |
| PC tool manual (PDF, top level, Chinese file name) | User manual for the desktop program |
| PC tool archive (zip, top level, Chinese file name) | Desktop program used for maintenance and firmware download |
| Pictures folder (top level, Chinese name) | Named "pictures"; the README does not describe its contents |
| [`LICENSE`](https://github.com/suifengyingzhu/OPEN_SUP_CUP/blob/main/LICENSE) | GPL-2.0 text |

## Good to know

- Firmware source is withheld: the authors call it messy and uncommented and planned to release it after cleanup. You can flash their build, but changing control behavior or communication means writing your own firmware.
- Ratings without heatsink or fan: 10 A continuous and 30 A transient per channel, 20 A continuous and 60 A transient for both. Capacitor port 2-30 V, chassis output 12-30 V (up to 40 V on a single-channel boost version).
- At low power the phases interleave 180 degrees apart at 100 kHz each (200 kHz effective) to cut ripple and switching loss. At high power and during load jumps they run in parallel for lower conduction loss and faster response.
- Measured efficiency: 93% at low load and above 96.5% beyond 60% of rated current. Static loss is about 2.7 W.
- Output ripple is 71 mV at 16 A and 162 mV at 20 A. The authors blame limited output capacitance due to board size.
- A 1 A to 12 A load step at 2.5 A/us gives 1.2 V peak-to-peak ringing and 1.6 ms recovery; the step down gives 1 V and 0.8 ms. The authors rate this weaker than a Keysight E36150 bench supply.
- Input undervoltage, capacitor or output overvoltage, overcurrent and MOSFET failure latch the board off until a power cycle. Shutdown takes under 1 ms. The team reports no trips or failures in matches. Severe damage may defeat the protection.
- Two high-current jumper points allow other uses: two independent channels, single-channel AC output, or a regulated-output UPS. The authors say these were verified, but their code is not released.
- The license file is GPL-2.0, but the README also forbids commercial use without permission. Ask the authors if that matters to you. The repository last changed in October 2024.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
