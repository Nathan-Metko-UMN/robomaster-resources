# EnergyMechanism: electronics and debug firmware for a practice power rune

<!-- source: https://github.com/ForeverPig/EnergyMechanism -->
<!-- section: mechanical/field-props -->
<!-- about: Netlists and STM32G474/ESP32 debug firmware for a practice power rune; CAN and UART are tested, but the blade board is unproven and motor drive and light effects are missing. -->

Board netlists and basic STM32 debug firmware for a home-built RoboMaster power rune, the rotating target robots shoot at. It has a blade board, a center board and an ESP32 link. By ForeverPig; team not stated. Work in progress: only CAN and UART links are tested on hardware.

[Repository](https://github.com/ForeverPig/EnergyMechanism) · C · license: not stated · last change 2026-11-07

## What you need

- Blade control board with STM32G474 and pressure sensing
- Center control board with STM32G474 and five CAN buses
- ESP32 board, connected to the center STM32 by UART
- C620 ESC (feedback is read only)
- ESP-IDF 5.4 for the ESP32 project
- STM32CubeG4 firmware library, installed locally
- ST toolchain, installed locally
- Windows for the supplied build and flash scripts
- VS Code for the supplied workspace

## Build and run

1. Install the STM32CubeG4 library and ST toolchain, then set their locations as described in `Code/README_HARDWARE.md`.
2. Open `Code/EnergyMechanism.code-workspace` in VS Code.
3. Run the Build task for the target you want: blade board, center board or ESP32.
4. If you move the repository to another location, regenerate the build directories.
5. Flash with the Windows scripts in `Code/tools`; `Code/README_HARDWARE.md` covers flashing and hardware debugging.
6. Use the serial tool in `Code/tools` or the ESP32 USB console for debugging.

## Where things are

| Path | What is there |
|---|---|
| `Code/README_HARDWARE.md` | Build, flash and hardware debugging instructions; start here |
| `Code/EnergyMechanism.code-workspace` | VS Code workspace with build tasks for all three targets |
| `Code/Fan Blade` | STM32G474 blade board firmware: pressure sampling, hit detection, debug communication |
| `Code/Center Controller` | STM32G474 center board firmware: five CAN buses, blade monitoring, C620 feedback |
| `Code/Common` | Protocol and communication code shared by both boards |
| `Code/ESP32` | ESP-IDF 5.4 project: UART test with the center STM32 and USB console |
| `Code/Test_EnergyMechanism` | Earlier test project, kept as a reference for the detection logic |
| `Code/tools` | Windows build and flash scripts, serial tool |
| `Code/tests` | Regression tests that run on a PC |
| `Code/PROTOCOL_DEBUG_V1.md` | Basic debug protocol, version 1 |
| `Code/PROTOCOL_BLE_DRAFT.md` | Draft Bluetooth and PC protocol (V2 proposal), not implemented |
| [`HardWare/`](https://github.com/ForeverPig/EnergyMechanism/tree/main/HardWare) | Netlists for the blade and center boards |

## Good to know

- Not a working rune yet: the training state machine, light effects and motor drive commands are missing. The motor code only receives feedback.
- The README reports that all five CAN buses on the center board passed an external connection test: 1000 frames succeeded in each of 8 directions.
- The README reports 1000 of 1000 queries answered in the UART test between the ESP32 and the center STM32.
- Debug builds of both STM32 boards and the PC regression tests pass, but the blade board, including its hit sensing, has not been validated on hardware.
- Also not implemented: saving parameters to flash, voltage sampling, remote threshold changes, the ESP32 BLE bridge, the PC program and the WeChat mini program.
- The README lists only netlists for the hardware. Mechanical CAD, LED layout tools, the development outline, CubeMX configuration tables and test records are excluded from GitHub.
- The README warns that the old layout and export files do not represent the final light effect wiring.
- No license is stated. Ask the author before reusing the code or board data.
- The repository was created and last changed on 2026-11-07. The README does not name a season or the rune rules version it targets.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
