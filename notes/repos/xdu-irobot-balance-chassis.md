# Wheel-legged infantry chassis firmware (IRobot, 2025)

<!-- source: https://github.com/XDU-IRobot/balance_chassis -->
<!-- section: embedded/balance-control -->
<!-- about: Known problems and fixes from the issue threads of XDU-IRobot/balance_chassis. -->

STM32H723 firmware for a parallel-leg chassis with Unitree A1 joint motors and Go-8010 wheel motors on RS485. Includes a MATLAB LQR script. Other branches cover serial legs and a legged hero that the authors say barely stands.

[Repository](https://github.com/XDU-IRobot/balance_chassis) · C · IRobot (Xidian University) · 2025 · license: not stated · last change 2025-09-19

## Known problems and fixes

- **DM 8009P joint motors drop out (disable) during jumps, ramp flights or initial stand-up** High current sags the 24 V battery to about 18 V. Below 18 V the motor's supply chip cannot hold 3.3 V, so its MCU restarts. Planned fix: a 100 uF capacitor across the joint motor power input. Suggested, not confirmed. ([issue 13](https://github.com/XDU-IRobot/balance_chassis/issues/13))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
