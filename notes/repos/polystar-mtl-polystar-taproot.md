# PolySTAR robot firmware built on Taproot

<!-- source: https://github.com/PolySTAR-mtl/PolySTAR-Taproot -->
<!-- section: embedded/robot-code -->
<!-- about: Known problems and fixes from the issue threads of PolySTAR-mtl/PolySTAR-Taproot. -->

C++ robot code for the RoboMaster Development Board, based on ARUW's Taproot library. The robot type is chosen at compile time. The readme covers setup on Linux, macOS, Windows and Docker, scons builds, and ST-Link or J-Link debugging.

[Repository](https://github.com/PolySTAR-mtl/PolySTAR-Taproot) · C++ · PolySTAR (Polytechnique Montréal) · license: GPL-3.0 · last change 2026-11-25

## Known problems and fixes

- **What serial link and message format connect Board A to the Jetson?** Draft: Board A UART 7 to Jetson UART 2 (pins 8 TX, 10 RX), 230400 8N1, little endian. Frame: SOF 0xFC, cmd_id, data_len (1 byte each), then data. 0x01 to 0x04 go to CV, 0x10 to 0x12 come back. Structs are in cv_protocol.hpp; position and turret sending were implemented. ([issue 14](https://github.com/PolySTAR-mtl/PolySTAR-Taproot/issues/14))
- **How to show robot debug values without a laptop?** Plan: an Arduino Nano reads Board A over UART (pins 0 and 1) and drives a 20x4 I2C LCD (Amazon B07TXBV8MS). A member confirmed the LiquidCrystal I2C library works with this hardware. The issue is still open. ([issue 13](https://github.com/PolySTAR-mtl/PolySTAR-Taproot/issues/13))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
