# 26-EngBot: engineer robot CAD, BOM and arm/chassis firmware, SPR, RoboMaster 2026

<!-- source: https://github.com/HoraceCh/26-EngBot -->
<!-- section: mechanical/engineer -->
<!-- about: SPR's RoboMaster 2026 engineer robot: SolidWorks CAD, DXF plate files, BOM, and separate STM32F407 FreeRTOS firmware for arm and chassis, published as development material. -->

Development files for the SPR team's RoboMaster 2026 engineer robot: full-robot SolidWorks models, DXF plate files, a BOM, and two separate STM32F407 firmware projects, one for the arm and one for the chassis. The authors describe it as work in progress, not a competition-ready or safety-checked product.

[Repository](https://github.com/HoraceCh/26-EngBot) · C · 2026 · license: Apache-2.0 (team firmware), CERN-OHL-P-2.0 (team mechanical); third-party parts keep their own terms · last change 2026-11-11

## What you need

- Target MCU: STM32F407I(E-G)Hx (UFBGA176) with a 12 MHz external crystal, for both arm and chassis
- Git and Git LFS (CAD, PDFs, spreadsheets and prebuilt libraries are stored in LFS)
- GNU Arm Embedded Toolchain (`arm-none-eabi-`), version not stated
- GNU Make
- Flashing: OpenOCD with a CMSIS-DAP probe, or SEGGER J-Link/J-Flash
- STM32CubeMX, only to change peripherals or clocks
- SolidWorks for the native models, version not stated
- Optional: VS Code with Cortex-Debug and Makefile Tools
- Firmware base: FreeRTOS and STM32 HAL/CMSIS

## Build and run

1. Run `git lfs install`, clone the repository, then run `git lfs pull` inside it. Without LFS the CAD, spreadsheets and prebuilt libraries are missing.
2. Build the arm firmware: `cd Firmware/Engineer_arm`, then `make -j`.
3. Build the chassis firmware from its own folder: `cd Firmware/Engineer_chassis`, then `make -j`.
4. Find `ENGINEER.elf`, `ENGINEER.hex` and `ENGINEER.bin` in the `build/` folder of the project you compiled.
5. Before flashing, check the board model, SWD wiring, supply voltage and which project folder you are in.
6. Flash from that project folder with `make download_dap` (CMSIS-DAP) or `make download_jlink` (J-Link/J-Flash).
7. For VS Code debugging, create `.vscode/settings.json` in each project and set `armToolchainPath`, `openocdPath`, `JLinkGDBServerPath` and `gdbPath`. The file is git-ignored.

## Where things are

| Path | What is there |
|---|---|
| `Mechanical/CAD` | SolidWorks parts and assemblies: full robot, gimbal, chassis, frame, referee system, some vendor models |
| `Mechanical/Dxf` | Plate cutting files, named by material thickness and quantity |
| `Mechanical/BOM` | Bill of materials spreadsheets, including motors |
| `Firmware/Engineer_arm` | Arm control firmware, a standalone Makefile project |
| `Firmware/Engineer_chassis` | Chassis control firmware, a standalone Makefile project |
| `Firmware/Engineer_arm/application` | Arm tasks, command handling and top-level control; the chassis project has the same layout |
| `Firmware/Engineer_arm/modules` | Motor, IMU, remote control, referee system, message center and algorithm modules |
| `Firmware/Engineer_arm/bsp` | Board interfaces: CAN, UART, USB, SPI, I2C, PWM, Flash |
| `Firmware/Engineer_arm/Engineer.ioc` | STM32CubeMX pin, clock and peripheral configuration |
| [`THIRD_PARTY_COMPONENTS.json`](https://github.com/HoraceCh/26-EngBot/blob/main/THIRD_PARTY_COMPONENTS.json) | License status and open release blockers for each third-party component |
| [`NOTICE`](https://github.com/HoraceCh/26-EngBot/blob/main/NOTICE) | License boundaries, together with LICENSE and LICENSES/ |
| [`docs/`](https://github.com/HoraceCh/26-EngBot/tree/main/docs) | Documentation folder; its contents are not described in the README |

## Good to know

- Both firmware projects output files named `ENGINEER`, so it is easy to flash the arm image to the chassis board or the reverse. Check the folder first.
- The README gives no arm joint count, reach, payload, mass, chassis wheel type, motor models or test results. Look in the CAD, BOM and source code for these.
- No wiring diagram, CAN ID list, calibration procedure or operator controls are described in the README.
- The authors ask for checks of hard stops, emergency stop, insulation, overcurrent protection and personnel safety before flashing, powering on or tuning mechanisms.
- `make clean` uses the Windows `rd` command. On Linux or macOS, delete `build/` by hand or edit the rule.
- When regenerating code with STM32CubeMX, keep edits inside the `USER CODE` regions, commit first and review the diff.
- Team firmware is Apache-2.0 and team mechanical design is CERN-OHL-P-2.0. Vendor models, datasheets, protocol documents, STM32, CMSIS, FreeRTOS, SEGGER and HNU YueLu EC code keep their own terms.
- `python tools/check_license_policy.py --profile repository-public --enforce` checks licensing: exit code 1 means registered blockers remain, 2 means the component list is incomplete or inconsistent. Check it before reusing third-party parts.
- The index entry says the team won a national third prize at RMUC 2026. The README does not mention this result.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
