# Embedded software for RoboMaster: official online training slides (Nov 2018)

<!-- source: https://bbs.robomaster.com/wiki/697214/4999 -->
<!-- section: embedded/tutorials -->
<!-- about: Official 2018 training slides on planning, writing and testing robot firmware, with a gyro reading case study and built-in diagnostics advice. -->

Slides from an official RoboMaster live training talk dated 2018-11-07, for the 2019 season. They cover how a team should plan, write and test robot firmware. Several slides are image-only, so their content is not covered here. The process advice does not depend on that season's rules.

[Chinese PowerPoint file](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201811/26/165905hhr6z95j9jmo9brr.attach/%E8%90%9D%E5%8D%9C%E5%BC%80%E4%BC%9A-%E5%B5%8C%E5%85%A5%E5%BC%8F%E8%BD%AF%E4%BB%B6.pptx) · [Forum post](https://bbs.robomaster.com/wiki/697214/4999) · 29 slides · RoboMaster official training · 2019

## Key points

- Work is split into four stages: fix the requirements, write the code, keep the team informed of software risks, then test for coverage.
- Requirements should list each function's triggers, every possible input including invalid ones, links between functions, and priority. Undecided features need a date, an owner and a description.
- Also specify hardware interfaces (ports, channels, signal handling), software interfaces (inputs, outputs, call rate), timing, precision, behavior under faults, and what the software must not do.
- Onboard gyro case study: I2C tops out at 400 kHz, while SPI is given as 2 MHz for read/write and 20 MHz for read-only access.
- The gyro case shows two ways to read the sensor: a 1 ms timer task that polls over SPI, or the gyro's data-ready signal raising an external interrupt that starts an SPI DMA transfer.
- FreeRTOS is the suggested operating system, because it offers memory and task management and separates main-loop work from interrupt handling.
- Five risks to track: rule versions changing the requirements, members leaving, exams taking time, weak code architecture or upkeep, and missing spare parts when a robot breaks.
- Build diagnostics into the firmware: a task that monitors motors, sensors and modules, a heartbeat on LED or OLED, error codes, and a status struct sent out and saved periodically.
- Example status display: eight LEDs show the DBUS remote receiver, yaw, pitch and feeder wheel motors, and four chassis motors. A green LED blinks at 1 Hz when healthy; the number of red blinks gives the error code.
- Reserve a debug command that takes a variable's address and type and returns its value; addresses come from the Keil map file. Add an echo command to check link stability and delay, and use scripts to feed simulated data.

## Where to look

| Slides | Topic |
|---|---|
| 3 | Competition mindset |
| 4-6 | Basic embedded control functions of a competition robot |
| 7 | Why use FreeRTOS |
| 9 | Four-stage software workflow |
| 10-11 | Requirements checklist |
| 12 | Gyro reading case study: timer polling vs interrupt and DMA |
| 14-16 | Coding style, static and dynamic testing |
| 20 | Project risks |
| 21-22 | Test planning and built-in diagnostics |
| 23 | LED status and error code example |
| 24 | J-Scope example |
| 25-28 | PID tuning (little text) |
| 29 | Closing slide on bugs |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
