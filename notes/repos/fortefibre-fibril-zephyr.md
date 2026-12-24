# fibril_zephyr: Zephyr firmware for STM32G4 RoboMaster motor boards

<!-- source: https://github.com/ForteFibre/fibril_zephyr -->
<!-- section: embedded/frameworks -->
<!-- about: Known problems and fixes from the issue threads of ForteFibre/fibril_zephyr. -->

Zephyr v4.4.1 workspace for ForteFibre's own boards: RoboMaster Mini V1/V3/V4 (STM32G474) and two others. CAN drivers for C610/C620, ODrive and RobStride. Setup with west update needs two private repos, fibril_can and fibril_common. README in Japanese.

[Repository](https://github.com/ForteFibre/fibril_zephyr) · C · ForteFibre · license: Apache-2.0 · last change 2026-12-22

## Known problems and fixes

- **Which units do the generic motor class commands and feedback use for RoboMaster, RobStride and ODrive?** None defined as of commit a4012b2. RoboMaster takes raw C620/C610 codes, CURRENT mode only, 8192 counts per rotor turn. RobStride and ODrive return -ENOTSUP for set_output and leave current and velocity empty; use the float APIs in robstride.h and odrive.h. SI units are planned. ([issue 52](https://github.com/ForteFibre/fibril_zephyr/issues/52))
- **Is the RobStride motor driver on the RC26 MainAir V01 board proven on hardware?** Not as of this open issue, a list of hardware checks still to do. One risk: if stopped motors do not answer GET_PARAM, none are enabled. Building with CONFIG_MOTOR_ROBSTRIDE_VERIFY=n is a fallback under consideration. The rc26-main snippet has only been build-tested. ([issue 63](https://github.com/ForteFibre/fibril_zephyr/issues/63))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
