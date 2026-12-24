# RoboMotor: open-source FOC driver boards for DJI M3508 and GIM6010-8 motors

<!-- source: https://github.com/baoqi-zhong/RoboMotor -->
<!-- section: electrical/motor-drivers -->
<!-- about: KiCad 8 driver boards and STM32G4 FOC firmware for DJI M3508 (24 V 20 A) and GIM6010-8 (24 V 40 A) motors, with M3508/C620-compatible CAN. -->

KiCad 8 motor driver boards and STM32G4 FOC firmware for the DJI M3508 (24 V, 20 A) and GIM6010-8 (24 V, 40 A). Published by baoqi-zhong; no team is named. The README says the designs were tested in RoboMaster environments but gives no test data itself.

[Repository](https://github.com/baoqi-zhong/RoboMotor) · ENTERPRIZE (Hong Kong University of Science and Technology) · 2026 · license: MIT · last change 2026-03-27

## What you need

- KiCad 8 to open the board designs
- DJI M3508 or GIM6010-8 motor
- 24 V supply
- STSPIN32G4 (core of both current driver boards)
- MA730 magnetic encoder (GIM6010-8 output encoder board)
- STM32G431 and FD6288 (legacy GIM6010 board only)
- CAN bus for commands and feedback

## Where things are

| Path | What is there |
|---|---|
| `Hardware/README.md` | Detailed specifications, schematics and measured performance, according to the main README |
| `Hardware/RoboMotor-DJI-M3508/` | 6-layer 24 V 20 A driver for the DJI M3508, with sin/cos encoder support |
| `Hardware/RoboMotor-GIM6010-V2/` | 24 V 40 A driver for the GIM6010-8, with dual encoder support |
| `Hardware/RoboMotor-GIM6010-V2-Encoder/` | Magnetic encoder board for the GIM6010-8 output side, using the MA730 |
| `Hardware/RoboMotor-GIM6010/` | Older GIM6010-8 design with STM32G431 and FD6288, kept for reference |
| [`RoboMotor-FOC-Algorithm`](https://github.com/baoqi-zhong/RoboMotor/blob/main/RoboMotor-FOC-Algorithm) | Top-level entry whose name matches the FOC firmware; possibly a git submodule |
| [`Mechanical/`](https://github.com/baoqi-zhong/RoboMotor/tree/main/Mechanical) | Mechanical files; the README does not describe them |
| [`README.md`](https://github.com/baoqi-zhong/RoboMotor/blob/main/README.md) | English overview of the boards and firmware features |

## Good to know

- The README gives no build, flashing, wiring or calibration steps, and names no toolchain or programmer.
- The README points to a `Software/` directory for the source, but the top level has none. `RoboMotor-FOC-Algorithm` is the likely location. A `.gitmodules` file exists, so a plain clone or ZIP may lack the firmware.
- Control loops run at 17 kHz (current), 4 kHz (speed) and 1 kHz (position). The current control includes flux/torque decoupling and back-EMF feedforward.
- The FOC is sensor-based, so an encoder is required. SPI magnetic encoders and analog inputs are supported.
- CAN is listed as compatible with the DJI M3508/C620 protocol. A custom protocol adds parameter tuning and telemetry; its message format is not in the README.
- Firmware features include encoder offset calibration, motor parameter identification, and over-current, over/under-voltage and over-temperature protection with auto-recovery modes.
- The 20 A and 40 A figures are stated as continuous current at 24 V. The main README gives no cooling conditions or temperature results; check `Hardware/README.md`.
- For the GIM6010-8, start with the V2 board: the original is marked as a legacy reference design.
- MIT license. The repository was created 2026-03-23 and last changed 2026-03-27. An English README is included.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
