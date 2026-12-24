# Triton Robotics firmware on Mbed OS for STM32 Nucleo

<!-- source: https://github.com/Triton-Robotics/TR-mbed -->
<!-- section: embedded/robot-code -->
<!-- about: Known problems and fixes from the issue threads of Triton-Robotics/TR-mbed. -->

C++ firmware for hero, infantry, sentry and engineer robots, with drivers, referee UI and a Jetson link. A Doxygen site has setup guides and API docs. The team's site says it now uses Zephyr RTOS.

[Repository](https://github.com/Triton-Robotics/TR-mbed) · C++ · Triton Robotics (University of California San Diego) · 2026 · license: not stated · last change 2026-07-10 · **[Code tour](../code-tours/triton-robotics-tr-mbed.md)**

## Known problems and fixes

- **How to tell in code whether one particular motor is still online** Compare the time since its last CAN feedback with a limit: us_ticker_read() / 1000 - lastCalled[bus][r][c] > TIMEOUT_MS means the connection is lost. The old check covered all motors at once; commit 75d873e is linked as the per-motor change. ([issue 15](https://github.com/Triton-Robotics/TR-mbed/issues/15))
- **Chassis power limiting holds the robot at only about 26 W** Known weakness: the team wanted to be near 60 W all the time. No fix in the thread. A reply points to ElectricVehiclePowerControl.pdf in MaxwellDemonLin/Motor-modeling-and-power-control, which relates M3508 power to current. Suggested, not confirmed. ([issue 5](https://github.com/Triton-Robotics/TR-mbed/issues/5))
- **How can a custom controller send data to the robot over the video link (VTM)?** The data arrives through the referee serial protocol. A reply points to the Referee System Serial Port Protocol Appendix V1.6.1, pages 5-6 and 39-42, plus the VT02 and VT12 user guide. Page numbers are for that version only. No working code in the thread. ([issue 53](https://github.com/Triton-Robotics/TR-mbed/issues/53))
- **GM6020 driven by PWM turns slowly and cannot move past the tick boundary** The team notes these as limits of PWM control. CAN control needs very careful tuning to reach good accuracy. An idea to combine CAN and PWM was closed as not needed. ([issue 29](https://github.com/Triton-Robotics/TR-mbed/issues/29))
- **Which gearbox ratio should be used for the M3508, and where is it set?** The M3508 ratio is a fraction equal to about 19.2. The exact M3508 and M2006 values are in their datasheets. The constants were added to the code in commit 4a1b9ee. ([issue 22](https://github.com/Triton-Robotics/TR-mbed/issues/22))
- **Where are known faults of individual motors recorded?** The plan is to label each motor with an ID and describe its known errors in a file. The file is linked in the thread: core/util/motor/motors.md in the repository. ([issue 1](https://github.com/Triton-Robotics/TR-mbed/issues/1))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
