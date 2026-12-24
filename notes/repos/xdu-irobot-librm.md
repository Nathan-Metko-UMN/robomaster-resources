# librm C++ driver and control library for STM32 and Linux

<!-- source: https://github.com/XDU-IRobot/librm -->
<!-- section: embedded/frameworks -->
<!-- about: Known problems and fixes from the issue threads of XDU-IRobot/librm. -->

C++17 library for CubeMX CMake projects on STM32F407, F427 and H723, not Keil. Drivers for DJI, Damiao, Unitree and LK motors, DR16 and VT03 remotes, IMUs and referee protocols up to RM2027, plus PID, kinematics and M3508 power limiting.

[Repository](https://github.com/XDU-IRobot/librm) · C++ · IRobot (Xidian University) · 2026 · license: MIT · last change 2026-12-09 · **[Code tour](../code-tours/xdu-irobot-librm.md)**

## Known problems and fixes

- **-Wshift-count-overflow warnings in lk_motor.hpp near line 319 (kReadPositionMulti), develop branch** uint8_t bytes are promoted to 32-bit int, so shifts of 32 or more are undefined. Marked fixed, so update librm. The reporter's proposal was to cast each byte to u64 before shifting; it was not tested on hardware. ([issue 57](https://github.com/XDU-IRobot/librm/issues/57))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
