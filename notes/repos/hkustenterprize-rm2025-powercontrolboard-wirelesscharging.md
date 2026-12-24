# RM2025 supercapacitor controller with wireless charging, ENTERPRIZE (HKUST), 2025

<!-- source: https://github.com/hkustenterprize/RM2025-PowerControlBoard-WirelessCharging -->
<!-- section: electrical/supercapacitors -->
<!-- about: KiCad 8 boards, field firmware and reports for ENTERPRIZE's 2025 STM32G474 supercapacitor controller with peak-current control and wireless charging. -->

KiCad hardware, field firmware and reports for a supercapacitor controller that also runs the wireless charging receiver on one MCU. HKUST's ENTERPRIZE team used the controller on all its competing robots in 2025; only infantry and hero had wireless charging.

[Repository](https://github.com/hkustenterprize/RM2025-PowerControlBoard-WirelessCharging) · C · ENTERPRIZE (Hong Kong University of Science and Technology) · 2025 · license: GPL-3.0 · last change 2026-09-27

## What you need

- KiCad 8.0 to open the board projects
- STM32G474 MCU on the controller
- Two-board controller: control (upper) board and power (lower) board
- Wireless charging transmitter board and receiver coil board, only if you want wireless charging
- Hand-wound resonant inductor for the transmitter: iron powder core and litz wire
- High-power Schottky diode to add across the high-side switch of the wireless charging buck
- Schottky diodes in parallel, or other fast recovery diodes, for the transmitter peak detector

## Build and run

1. Read the technical report PDF in the report folder first; a shortened PDF version is there too. The README is in Chinese.
2. Open the boards in KiCad 8.0, or preview them in a browser through the KiCanvas links in the README.
3. Build the controller from `PowerControl_PCM_V0.1_Control/` (upper board) and `PowerControl_PCM_V0.1_Power/` (lower board).
4. For wireless charging, also build `WirelessCharger_V0.1/` and `PowerControlBoard_RXCoil_V0.1/`, wind the transmitter inductor, and make both diode changes listed in the README.
5. Look in `PowerControlBoard_Software_FieldVersion/` for the firmware. The README gives no build, flash or calibration steps.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/hkustenterprize/RM2025-PowerControlBoard-WirelessCharging/blob/main/README.md) | Overview, board preview links, known problems, references (Chinese) |
| [`PowerControl_PCM_V0.1_Control/`](https://github.com/hkustenterprize/RM2025-PowerControlBoard-WirelessCharging/tree/main/PowerControl_PCM_V0.1_Control) | KiCad project for the controller's upper board |
| [`PowerControl_PCM_V0.1_Power/`](https://github.com/hkustenterprize/RM2025-PowerControlBoard-WirelessCharging/tree/main/PowerControl_PCM_V0.1_Power) | KiCad project for the lower board, including the digitally controlled buck for wireless charging |
| [`WirelessCharger_V0.1/`](https://github.com/hkustenterprize/RM2025-PowerControlBoard-WirelessCharging/tree/main/WirelessCharger_V0.1) | KiCad project for the wireless charging transmitter |
| [`PowerControlBoard_RXCoil_V0.1/`](https://github.com/hkustenterprize/RM2025-PowerControlBoard-WirelessCharging/tree/main/PowerControlBoard_RXCoil_V0.1) | KiCad project for the wireless charging receiver coil |
| [`PowerControlBoard_Software_FieldVersion/`](https://github.com/hkustenterprize/RM2025-PowerControlBoard-WirelessCharging/tree/main/PowerControlBoard_Software_FieldVersion) | Controller firmware, labeled as the field version |
| [`efficiency.png`](https://github.com/hkustenterprize/RM2025-PowerControlBoard-WirelessCharging/blob/main/efficiency.png) | Image, an efficiency plot judging by its name |
| Report folder (Chinese name) | Full technical report PDF and a shortened PDF |
| Calibration spreadsheet (.xlsx, Chinese name) | Calibration workbook; the README does not explain it |
| Enclosure archive (.zip, Chinese name) | Protective case for the controller board |

## Good to know

- The team recommends starting from its 2024 or 2023 supercapacitor designs, because peak-current control is complex to debug. It says the 2024 board basically works once built and flashed.
- Main changes from the previous version: peak-current inner loop, STM32G474 MCU, moved current sense resistors, a new way to hold the high-side switch on, and an added buck converter for wireless charging.
- The team reports stable operation in matches and fast capacitor response. Wireless power transfer and back communication worked well in its use, but wireless charging was never used during a match.
- Known hardware fixes: add a high-power Schottky diode in parallel with the wireless charging buck's high-side switch, and replace the transmitter's peak detector diodes with faster ones.
- Code status is unclear: the README still lists controller and transmitter code as pending, yet a field version firmware folder exists. No separate transmitter code folder appears at the top level.
- The README text gives no voltage, current, power or efficiency figures, no parts list and no wiring guide. It says the user manual is unfinished. Check the report PDFs and `efficiency.png` for these.
- The capacitor bank (1980 J) and the charging station mechanical design are separate posts on the RoboMaster forum, not part of this repository.
- License is GPL-3.0. The team also asks users to credit the project in their own open-source releases.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
