# XRobot ATOM-IMU hand-soldering failure list and fault lookup (v1.0, August 2026)

<!-- source: https://github.com/xrobot-org/atom-sdk -->
<!-- section: electrical/sensors -->
<!-- about: Community tally of failed hand-soldered XRobot ATOM-IMU boards, with a short guide from BMI088, BMI270 and USB errors to likely causes. -->

A half-joking 4-page tally from the XRobot open-source community of builders whose hand-soldered ATOM-IMU / IMU4 boards (BMI088 + BMI270) failed. It is built from chat exports with known gaps, so treat the counts as anecdotes. It ends with a useful table of error messages and likely causes.

[Chinese PDF](https://raw.githubusercontent.com/xrobot-org/atom-sdk/master/XRobot%20%E5%BC%80%E6%BA%90%20IMU%20%E6%89%8B%E5%8A%A8%E7%84%8A%E6%8E%A5%E7%83%88%E5%A3%AB%E6%A6%9C.pdf) · [Repo](https://github.com/xrobot-org/atom-sdk) · 4 pages · XRobot open-source community (xrobot-org) · 2026

## Key points

- Main lesson: if hand rework of this IMU board keeps looping, stop and order factory SMT assembly. The top-ranked builder went 0 for 4 by hand, then succeeded with SMT boards.
- A stencil did not guarantee success: those 4 failed boards used a stencil, solder paste and manual reflow, and mostly showed BMI088 initialization failure. The board's author hand-soldered a working sample without a stencil.
- Swapping the sensor often did not help. Several builders re-soldered or replaced the BMI270 and kept the same error, so also check the STM32 side: SPI, CS, INT and power.
- Firmware message 'BMI270 Writesingle timeout' or 'bad CHIP ID': check the BMI270 SPI lines, solder joints, supply and the chip itself.
- 'BMI088 Init failed' points to the BMI088 chip ID check, SPI, CS or supply. 'BMI088 wait timeout' means the chip may already communicate but no data interrupt arrives, so check the INT pin first.
- Bootloader flashed but USB does not enumerate: check the USB connector, resistors, STM32 USB pins, the crystal and nearby solder joints.
- Not every fault is solder. One builder's Windows problem was only a wrong serial setting, fixed at 115200 baud; another board with no terminal output worked after an hour's rest and a power cycle.
- Working boards can fail later: one BMI270 went bad after nearly two months of normal use and a new chip fixed it. Another board developed a bad BMI270 joint after it had been running and calibrated.
- Of the 12 ranked builders, most have no confirmed ending in the chat records. The authors say this means missing evidence, not proof that the boards were never fixed.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Ranked list of 12 builders with failures, repairs and outcomes |
| 2 | Details of the top three failure cases |
| 3 | Recovered boards, unresolved cases and a late BMI270 failure |
| 4 | First-try successes and the error message lookup |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
