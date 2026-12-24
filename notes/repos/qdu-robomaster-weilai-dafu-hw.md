# DAFU: load-cell sensing board for a power rune with ring scoring, Future (Qingdao Univ.)

<!-- source: https://github.com/QDU-Robomaster/WEILAI-DAFU-HW -->
<!-- section: mechanical/field-props -->
<!-- about: KiCad 10 board that reads four 50 kg half-bridge load cells for ring scoring on a homemade power rune, with production files but no firmware or measured impact data. -->

KiCad 10 design and production files for a 30.0 x 31.6 mm board that amplifies four 50 kg half-bridge load cells so a homemade power rune can detect which ring was hit. By team Future, Qingdao University. PCB version DAFU-DEMO-V0.2.1. Hardware only: no firmware and no measured impact data.

[Repository](https://github.com/QDU-Robomaster/WEILAI-DAFU-HW) · WEILAI (Qingdao University) · license: not stated · last change 2026-11-06

## What you need

- KiCad 10.0.5 (version used for the project)
- 4 three-wire half-bridge load cells: 50 kg, 1 mV/V, 2 kOhm total (1 kOhm / 1 kOhm)
- 5 V supply for the board and load cell excitation
- STM32F030C6Tx, LQFP-48 (main controller)
- 4x INA180A4 (200 V/V) and 1x TI TLC2274AIDR quad op amp
- UMW OPA333AIDBVR reference buffer and ME6206A33XG 3.3 V LDO
- 4x JST GH 1.25 mm 3-pin and 1x Molex CLIK-Mate 1.25 mm 4-pin connectors
- SWD programmer for J5
- Your own STM32 firmware

## Build and run

1. Open `DAFU.kicad_pro` in KiCad 10. Symbol and footprint libraries are referenced relative to the project folder.
2. Order bare boards with `production/dafu-gerbers.zip`: 2 layers, 1.6 mm thick. Do not mirror the Gerbers.
3. Buy parts from `production/dafu/assembly/DAFU-BOM.csv`, matching part number, package and manufacturer.
4. Assemble the 42 parts, all on the front side, using the placement file and drawing in `production/dafu/assembly/`. Leave C11 empty.
5. Wire load cells to J1-J4 by pad number: 1 = +5 V, 2 = midpoint signal, 3 = GND. Orient each cell so a hit raises the midpoint voltage.
6. Feed 5 V to TP1 and GND to TP2 on the front side.
7. Connect SWD to J5: 1 = SWDIO, 2 = SWCLK, 3 = GND, 4 = +3.3 V. For a reset, use bottom pads TP5 (NRST) and TP6 (GND).
8. Write and flash firmware that samples PA3, PA4, PA5 and PA6, then calibrate the zero and range of each channel.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/QDU-Robomaster/WEILAI-DAFU-HW/blob/main/README.md) | Specifications, pinouts, circuit description, main parts and check results (Chinese) |
| [`DAFU.kicad_pro`](https://github.com/QDU-Robomaster/WEILAI-DAFU-HW/blob/main/DAFU.kicad_pro) | KiCad project file, open this first |
| [`DAFU.kicad_sch`](https://github.com/QDU-Robomaster/WEILAI-DAFU-HW/blob/main/DAFU.kicad_sch) | Schematic |
| [`DAFU.kicad_pcb`](https://github.com/QDU-Robomaster/WEILAI-DAFU-HW/blob/main/DAFU.kicad_pcb) | Board layout |
| [`DAFU_Local.kicad_sym`](https://github.com/QDU-Robomaster/WEILAI-DAFU-HW/blob/main/DAFU_Local.kicad_sym) | Project symbol library |
| [`DAFU_PCB.pretty/`](https://github.com/QDU-Robomaster/WEILAI-DAFU-HW/tree/main/DAFU_PCB.pretty) | Project footprint library |
| `docs/images/` | Pictures of both board sides |
| `production/dafu-gerbers.zip` | Package for ordering bare boards |
| `production/dafu.zip` | Complete production package |
| `production/dafu/assembly/` | BOM, placement coordinates and assembly drawings |
| `production/dafu/documentation/` | DRC and ERC reports, board data and export notes |
| `production/dafu/README.md` | Production notes with detailed check records |

## Good to know

- No firmware is included. Sampling rate, hit triggering, waveform storage and data transfer are left to the user, and the README gives no method for turning the four signals into a ring score.
- The README says the repository contains no measured impact response, noise or effective resolution results. All signal figures are nominal calculations.
- Signal chain: load cell midpoint, TLC2274A voltage follower, INA180A4 at 200 V/V against a shared buffered reference, 100 Ohm series resistor, STM32 ADC. All four channels share one ADC.
- Nominal levels: 50 kg gives about 5 mV at the input and 1 V after gain. Output goes from about 1.55 V unloaded to 2.55 V at full scale, so each channel needs calibration.
- The reference sits slightly below half of the 5 V supply to leave headroom for positive signals. A load cell wired so that hits lower the midpoint voltage will not use the intended range.
- J1-J4 (JST GH) and J5 (Molex CLIK-Mate) are different connector families. Go by pad number, not wire color.
- ERC, active DRC violations and unconnected items are all reported as 0. Remaining warnings cover a C11 do-not-place mismatch and missing U2 pads 10, 17, 18 and 19, which are unused. One U2 library mismatch is excluded.
- U2 uses a custom footprint, and U9 must match the UMW manufacturer and pinout in the project. Check both before substituting parts.
- The file list and README show no mechanical design for the target or load cell mounting, and no license is stated. Manufacturing files were exported from the project saved on 2026-10-12.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
