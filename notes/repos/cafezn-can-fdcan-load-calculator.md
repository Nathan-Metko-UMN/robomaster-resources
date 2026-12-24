# CAN/FDCAN Load Calculator: bus load spreadsheet, Tieren (Southwest Petroleum Univ.), 2025

<!-- source: https://github.com/CaFeZn/CAN-FDCAN-Load-Calculator -->
<!-- section: tools/calculators -->
<!-- about: Excel calculator for minimum, average and maximum CAN and FDCAN bus load from a frame list, with overload examples, a check against XRobot test data, and termination advice. -->

Excel workbook that calculates minimum, average and maximum bus load for classic CAN and FDCAN from a list of frames, so a team can assign motors to buses before wiring any robot. Made by a member of team Tieren. It is a finished single-file tool with an article on CAN wiring, not firmware.

[Repository](https://github.com/CaFeZn/CAN-FDCAN-Load-Calculator) · ironSpirit (Southwest Petroleum University) · 2025 · license: MIT · last change 2025-09-09

## What you need

- Microsoft Excel 2019 or later (older versions may lack functions used in the formulas)
- A list of every frame on the bus: send rate, data length, count and type
- Multimeter, to check bus resistance on the real robot

## Build and run

1. Download the `.xlsx` file from the repository root and open it in Excel 2019 or later.
2. Enter one row per group of identical frames: send rate in Hz, data length in bytes, number of such frames, frame type (CAN standard, CAN extended or FDCAN), and baud rate in bps.
3. Click a column header to show its parameter description.
4. Read the minimum, average and maximum bus load. The author treats a calculated load within 80% as safe.
5. If the load is too high, lower the send rate, move motors to another bus, or add CAN channels, then recalculate.
6. On the robot, switch power off and measure bus resistance with a multimeter. The target is 60 ohms.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/CaFeZn/CAN-FDCAN-Load-Calculator/blob/main/README.md) | Article in Chinese: overload example, wiring advice, comparison with measured data, change log |
| [`LICENSE`](https://github.com/CaFeZn/CAN-FDCAN-Load-Calculator/blob/main/LICENSE) | MIT license text |
| (Excel workbook, Chinese file name, .xlsx) | The calculator, with frame format tables and notes on CAN |
| (web page snapshot, Chinese file name, .mhtml) | Offline copy of the original RoboMaster forum article, which needs a login online |

## Good to know

- Eight motor feedback frames at 1000 Hz plus two command frames at 500 Hz, all 8 bytes at 1 Mbps, give 99.90% minimum, 108.00% average and 116.10% maximum load. The author puts the limit at 6 to 7 DJI-protocol motors per bus at 1 kHz.
- The minimum ignores bit stuffing (extra bits CAN inserts in a frame). Since the 20250416 version, stuffing and the gap between frames are both counted.
- Checked against XRobot tests at full bus: 8917 standard frames/s gives 98.98% minimum load, and 7401 extended frames/s gives 98.80% average, both with 8 bytes at 1 Mbps.
- FDCAN check: 3929 frames/s of 64 bytes, with 1 Mbps arbitration and 2.5 Mbps data rate, gives 98.62% average load.
- Buses worked at 30 to 120 ohms in testing but were unstable below 40 ohms at high load. If CAN fails after an ESC swap, check the ESC termination resistors: the author says only one should be connected, giving 60 ohms. Twisted-pair wire is advised.
- RoboMaster A and C boards have only two CAN channels. The README suggests STM32G4 or STM32H7 chips with three FDCAN channels, or SPI-to-CAN and UART-to-CAN modules.
- Remote frames do not appear to be covered: the README says the author had no use for them and invites users to modify the sheet.
- A web version by lc6464 runs on any platform at https://lc6464.github.io/CANbus-Load-Calculator/ but the README says it lacks the features added in 20250416, which include FDCAN and extended frames.
- The README is in Chinese and mentions no English version. This note is based on the README and file list; the workbook itself was not opened. The latest listed tool update is 20250824.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
