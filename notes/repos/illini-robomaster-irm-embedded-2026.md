# Illini RoboMaster 2026 robot firmware (CMake, ARM GCC)

<!-- source: https://github.com/illini-robomaster/iRM_Embedded_2026 -->
<!-- section: embedded/robot-code -->
<!-- about: Known problems and fixes from the issue threads of illini-robomaster/iRM_Embedded_2026. -->

STM32 firmware split into boards, shared, vehicles and examples folders. Builds with CMake and arm-none-eabi GCC, flashes with stlink. README covers gdb debugging, Doxygen docs and clang-format. README text still says 2023.

[Repository](https://github.com/illini-robomaster/iRM_Embedded_2026) · C · Illini RoboMaster (University of Illinois Urbana-Champaign) · 2026 · license: GPL-3.0 · last change 2026-12-06

## Known problems and fixes

- **Motor may burn the board if turn commands are already being sent when the motor gets power** The examples now wait for a button press before sending motor commands. Power the motors first, then press. An automatic power check in the motor library was proposed, but the thread does not show it was built. ([issue 2](https://github.com/illini-robomaster/iRM_Embedded_2026/issues/2))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
