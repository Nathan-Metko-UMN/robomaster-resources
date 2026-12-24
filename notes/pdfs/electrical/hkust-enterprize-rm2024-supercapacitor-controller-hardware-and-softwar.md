# HKUST ENTERPRIZE RM2024 supercapacitor controller: hardware and software report (V1.1)

<!-- source: https://bbs.robomaster.com/wiki/4580/54127 -->
<!-- section: electrical/supercapacitors -->
<!-- about: HKUST ENTERPRIZE's RM2024 report on a compact bidirectional buck-boost supercapacitor controller, covering circuit design, parts, firmware, control loops and fault protection. -->

Open-source design report from HKUST team ENTERPRIZE for the digital bidirectional supercapacitor controller on its RM2024 infantry and hero robots. It doubles as a tutorial for new members and builds on the team's RM2023 release. Check power and supercapacitor rules against the current season.

[Chinese PDF](https://bbs-web-static.robomaster.com/bbs-prod/f694ab72149a4f6fa2279accd2b49044/RM2024-SuperCap-%E5%BC%80%E6%BA%90%E6%8A%A5%E5%91%8A-V1.1.pdf) · [Forum post](https://bbs.robomaster.com/wiki/4580/54127) · 48 pages · ENTERPRIZE, Hong Kong University of Science and Technology · 2024

## Key points

- Topology: the chassis motors stay wired to the supply, and a four-switch buck-boost converter links that bus to the capacitors. If the module fails or its fuses blow, the chassis still drives. The cost is harder firmware, and over-power is still possible if the chassis code sets no limit.
- Size and rating: 66 x 50 x 24 mm with case, up to 24 V x 15 A continuous, peak efficiency about 97.5%. An aluminum-core power board glued to a half aluminum shell carries the heat; a 4-layer FR4 control board sits on top, joined by copper posts and thread-locked screws.
- Main parts: STM32F334R8, BSC066N06 MOSFETs (about 2 yuan), UCC27201ADR gate drivers (about 2.5 yuan), INA240A1 current amplifiers (under 2 yuan), and a 10 uH PQ2918 flat-wire ferrite inductor (about 10 yuan or less, rated 40 A). Firmware limits current to 25 A.
- Costly mistake: cheap UCC27211 drivers, suspected fake, made the high side misfire and the current loop oscillate at certain voltages and duty cycles. The author chased software bugs first. Gate resistors of 15 ohm or more mostly hid it; UCC27201ADR ran cleanly at 3.3 ohm.
- Current sensing: INA240 replaced the INA186 used in 2023 because it rejects PWM noise far better and had become cheaper. With 2 mohm shunts the range is +/-40 A. Three currents are measured: referee system input, converter chassis side and converter capacitor side.
- Timing: 288 kHz PWM, with the control loop at about 34 kHz (every 8 cycles). ADC sampling is triggered at the middle of the high-side pulse to avoid switching noise, and 8 samples are summed as an averaging filter.
- Control: cascaded incremental PID runs from referee buffer energy to power, then to current and voltage loops that compete, with the lower duty winning. One duty variable selects buck below 0.8, boost above 1.25 and buck-boost between, with hysteresis.
- Protection covers low and over voltage, shorts (trips after about 150 us), converter faults, capacitor bank faults, over-temperature and a watchdog. Output stops if chassis voltage falls below 15 V. If CAN messages stop, it falls back to 37 W.
- Match results: with a 40 W chassis limit, infantry and hero made stable ramp jumps, and capacitor energy raised motor power to 80 W. The team reports no supercapacitor failures in matches.
- Admitted weak points: AWG16 leads soldered to the board become fragile after repeated bending, the case has too few mounting holes, and the layout could be better. An STM32G474 version was developed but not fielded because testing time ran out.

## Where to look

| Pages | Topic |
|---|---|
| 6-8 | Circuit options and DC-DC topology comparison |
| 9 | Functions and match performance |
| 10-12 | Size, case and two-board layout |
| 13-18 | Power board: schematic, MOSFET drive, inductor, capacitors |
| 16-17 | Gate driver fault story |
| 19-23 | Control board: supply, current sensing, filters |
| 23 | Key parts and prices |
| 24-25 | Measured waveforms |
| 26-28 | Toolchain and PWM timing |
| 29-33 | HRTIM and ADC setup |
| 34-35 | Sampling, filtering and calibration |
| 36-38 | Buck-boost modes and control loops |
| 39-40 | Fault protection |
| 41 | CAN communication with the main controller |
| 42-45 | Speed optimization, including CCMRAM on STM32G474 |
| 46-47 | Wiring, build steps and planned improvements |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
