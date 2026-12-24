# SP_Ultra_CAP: supercapacitor controller, Shanhai Mas (Hebei Univ. of Technology), 2023

<!-- source: https://github.com/Sirius-RX/SP_Ultra_CAP -->
<!-- section: electrical/supercapacitors -->
<!-- about: Altium boards, STM32G474 firmware, Simulink models and report for a 76 x 76 mm, 200 kHz supercapacitor controller and ESC hub; each board needs current calibration. -->

A supercapacitor charge and discharge controller for a RoboMaster chassis: one 7.62 x 7.62 x 2.5 cm board with a bidirectional buck-boost converter that also serves as the ESC hub. Includes board files, firmware, MATLAB models and a design report. First and only board revision, by a team that first competed in 2023.

[Repository](https://github.com/Sirius-RX/SP_Ultra_CAP) · C · Mas robot (Hebei University of Technology) · 2023 · license: MIT · last change 2023-06-19

## What you need

- Six-layer controller PCB, STM32G474 microcontroller
- Nine-cell supercapacitor balance board (design included)
- Altium to open the hardware files
- MATLAB/Simulink for the control models
- Current-sense amplifiers: NCS210RMUTAG; voltage followers: NCS20282FCTTAG
- Gate drivers: ADP3110AKCPZ-RL
- MOSFETs: HYG025N06LS1C2 (60 V, 170 A)
- Inductor: TMPC1707HP-100MG-D (10 uH, 16.5 A, 11.8 mOhm)
- Peripherals: IPS screen, EC11 rotary knob, buzzer, RGB LED, ICM42605 IMU, two FDCAN ports

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Sirius-RX/SP_Ultra_CAP/blob/main/README.md) | Overview, change log, part choices with prices, pros and cons, block diagrams |
| [`Doc/`](https://github.com/Sirius-RX/SP_Ultra_CAP/tree/main/Doc) | Design report and the hardware and software block diagrams as draw.io HTML files; has its own readme |
| [`HARDWARE/`](https://github.com/Sirius-RX/SP_Ultra_CAP/tree/main/HARDWARE) | Board design files for the controller and balance board; has its own readme |
| [`SOFTWARE/`](https://github.com/Sirius-RX/SP_Ultra_CAP/tree/main/SOFTWARE) | Firmware source; its readme explains how the 200 kHz control is done |
| [`MATLAB/`](https://github.com/Sirius-RX/SP_Ultra_CAP/tree/main/MATLAB) | Simulink models of the converter |
| [`LICENSE`](https://github.com/Sirius-RX/SP_Ultra_CAP/blob/main/LICENSE) | MIT license text |

## Good to know

- The main README gives no build, flash, wiring or calibration steps. Each folder has its own readme, so check SOFTWARE/ and HARDWARE/ first; they were not read for this note. A top-level .txt file with a Chinese name lists all files.
- Every board needs its own current calibration: the filter on the current-sense circuit adds a linear error to the amplified reading. The authors list this as the design's one drawback.
- PWM control runs at 200 kHz. The converter moves between buck, buck-boost and boost modes, which the authors say is seamless and keeps efficiency high.
- The library index lists a 300 W claim with no test data kept. The README gives no power or efficiency measurements, only a link to a Bilibili demo video, so load-test a board before using it on a robot.
- Firmware since 2023-06-19 can use the chassis buffer energy, locked at 20 J by default. Check this value and the CAN messages against your own chassis code and the current rules.
- Listed protections include input overvoltage, input voltage drop, output overcurrent and output overvoltage.
- Layout puts power and analog parts on the front and digital parts on the back, with two full ground planes joined at one point by a ferrite bead (680 ohm at 100 MHz, 4 A).
- The sense resistor values in the schematic were updated on 2023-05-31, so do not build from older copies. The software block diagram was drawn before the code and may not match it.
- MIT license. Last change was 2023-06-19. The authors claim the lowest cost among similar designs; part prices in the README are single-unit quotes from January and April 2023.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
