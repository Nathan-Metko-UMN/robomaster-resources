# RM2025 Tiny JLink: 20 x 12 x 5 mm SWD debug probe, HKUST ENTERPRIZE, 2025

<!-- source: https://github.com/hkustenterprize/RM2025-Tiny-JLink -->
<!-- section: electrical/debug-tools -->
<!-- about: KiCad files for a 20 x 12 x 5 mm USB-C SWD debug probe on an APM32F103CBT6, about 15 RMB each in batches, running ST-Link or J-Link OB firmware. -->

KiCad design for a USB-C SWD debug probe small enough to stay fixed on a robot, by the HKUST ENTERPRIZE team. It runs J-Link OB, ST-Link or DAPLink firmware. The team built a small batch in the 2025 season and reports that fixing it on the robot reduces J-Link disconnects.

[Repository](https://github.com/hkustenterprize/RM2025-Tiny-JLink) · ENTERPRIZE (Hong Kong University of Science and Technology) · 2025 · license: AGPL-3.0 · last change 2025-08-01

## What you need

- MCU: APM32F103CBT6 (about 2.3 RMB each in quantity); the README also names STM32F103CBT6 and GD32F103CBT6 as equivalents
- Regulator: RS3236-3V3 LDO
- Crystal: Murata, 3215 package
- 0402 resistors and capacitors
- USB Type-C receptacle with its plastic locating pegs broken off
- KiCad to open the board files (version not stated)
- A working J-Link and J-Link Commander for the first flash
- Optional for batches: 1.27 mm single-row 4-pin programming clamp

## Build and run

1. Order the PCB from `Hardware/RM2025-Tiny-JLink.kicad_pcb`. No Gerber files or separate parts list are mentioned, so export them from KiCad.
2. Before soldering, break the plastic locating pegs off the Type-C receptacle, because the PCB has no holes for them. Pre-tin the pads under the receptacle for mechanical strength.
3. Connect a programmer to the 1.27 mm 4-pin pads on the front. Left to right: +3.3V, GND, SWCLK, SWDIO.
4. Use J-Link Commander to flash `Firmware/STLINKV21+VCP+MSD.bin`. The board then works as an ST-Link V2.1.
5. To change to J-Link, the README runs `Firmware/STLinkReflash_190812_pached.exe` and enters `a`, `a`, `1`. This is a modified SEGGER tool; read the license note first.
6. The same tool can switch the probe back to ST-Link.

## Where things are

| Path | What is there |
|---|---|
| [`Hardware/RM2025-Tiny-JLink.pdf`](https://github.com/hkustenterprize/RM2025-Tiny-JLink/blob/main/Hardware/RM2025-Tiny-JLink.pdf) | PDF in the hardware folder, probably the schematic; viewable without KiCad |
| [`Hardware/RM2025-Tiny-JLink.kicad_sch`](https://github.com/hkustenterprize/RM2025-Tiny-JLink/blob/main/Hardware/RM2025-Tiny-JLink.kicad_sch) | Schematic source |
| [`Hardware/RM2025-Tiny-JLink.kicad_pcb`](https://github.com/hkustenterprize/RM2025-Tiny-JLink/blob/main/Hardware/RM2025-Tiny-JLink.kicad_pcb) | PCB layout source |
| [`Hardware/RM2025-Tiny-JLink.kicad_pro`](https://github.com/hkustenterprize/RM2025-Tiny-JLink/blob/main/Hardware/RM2025-Tiny-JLink.kicad_pro) | KiCad project file; open this first |
| [`Firmware/`](https://github.com/hkustenterprize/RM2025-Tiny-JLink/tree/main/Firmware) | ST-Link V2.1 image named in the README and the modified reflash tool |
| [`Images/`](https://github.com/hkustenterprize/RM2025-Tiny-JLink/tree/main/Images) | Five image files |
| [`README.md`](https://github.com/hkustenterprize/RM2025-Tiny-JLink/blob/main/README.md) | Part choices, schematic changes, flashing steps (Chinese) |
| [`LICENSE`](https://github.com/hkustenterprize/RM2025-Tiny-JLink/blob/main/LICENSE) | AGPL-3.0 text |

## Good to know

- The CC pull-down resistors were removed to save space, which the authors do not recommend. Add them back if you want to connect to a computer with a C-to-C cable.
- Also cut from the J-Link OB schematic: USB re-enumeration, 3.3 V detection and hardware version resistors. To save space, the RST pull-up is gone and the Type-C shell ties directly to GND; the authors call these space-saving changes aggressive and not recommended.
- The reflash tool is SEGGER's STLinkReflash with jump instructions replaced by NOPs to bypass a chip UID check. Check SEGGER's license terms before using it; the repository's AGPL-3.0 license may not cover it.
- The modified tool is an unofficial Windows executable. No checksum or patch script is mentioned in the README.
- The README credits the ST-Link firmware to the GitHub repository `lyplcr/JSTLINK_SW`.
- DAPLink is listed as supported, but the README names only ST-Link V2.1 and J-Link OB as included firmware and gives no DAPLink steps.
- Cost is about 15 RMB per unit in batches. The authors say a different crystal and LDO could lower it.
- All 50 units in the batch had stable USB communication with the chosen crystal, despite its slightly lower rated accuracy. A D+ pull-up of 1 to 2 kOhm was recognized in their tests.
- The debug port is 4-wire SWD, stated to fit the team's open-source G board and the official C board. The README gives no SWD speed or electrical protection data.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
