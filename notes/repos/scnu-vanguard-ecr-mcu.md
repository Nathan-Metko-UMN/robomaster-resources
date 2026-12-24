# ECR-MCU: Vanguard's in-house layered firmware platform

<!-- source: https://github.com/SCNU-Vanguard/ECR-MCU -->
<!-- section: embedded/frameworks -->
<!-- about: Known problems and fixes from the issue threads of SCNU-Vanguard/ECR-MCU. -->

C codebase split into application, robot, component, driver, OS abstraction, BSP and platform folders, built with a Makefile. The only platform folder so far is STM32H723VGT6. In active development in late 2026; no README or license.

[Repository](https://github.com/SCNU-Vanguard/ECR-MCU) · C · VANGUARD (South China Normal University, Foshan Campus) · license: not stated · last change 2026-12-17

## Known problems and fixes

- **Should the Damiao motor PVT (mixed force and position) mode still be used?** The team agreed to drop it from their firmware: they say Damiao has not maintained it for a long time and MIT mode has replaced it. The PC tool also seems to no longer offer PVT, though the old manual still lists it. ([issue 12](https://github.com/SCNU-Vanguard/ECR-MCU/issues/12))
- **Which interface does the HI05R3 IMU driver support, CAN or UART?** CAN only, and it was still untested when the issue was closed. External IMUs get CAN first because it is easy to attach; other links need peripheral port mapping changes in bsp/board and ports are limited. ([issue 7](https://github.com/SCNU-Vanguard/ECR-MCU/issues/7))
- **How can RS485 communication be tested in ECR-MCU?** Suggested, not confirmed: use two boards, one set as interboard master and the other as slave. ([issue 8](https://github.com/SCNU-Vanguard/ECR-MCU/issues/8))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
