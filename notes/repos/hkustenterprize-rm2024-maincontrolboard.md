# STM32G473 main controller board set, HKUST ENTERPRIZE, RoboMaster 2024

<!-- source: https://github.com/hkustenterprize/RM2024-MainControlBoard -->
<!-- section: electrical/main-boards -->
<!-- about: KiCad 8 design files for HKUST ENTERPRIZE's 2024 STM32G473 main controller, with core, extension and debug boards, production files and a CubeMX template. -->

KiCad hardware files for a two-board main controller (core board plus extension board) and a debug board by HKUST's ENTERPRIZE team. It was used on all robots the team newly developed for 2024, including a single-board engineer. Schematics, PCBs and production files are included; firmware is not.

[Repository](https://github.com/hkustenterprize/RM2024-MainControlBoard) · HTML · ENTERPRIZE (Hong Kong University of Science and Technology) · 2024 · license: GPL-3.0 · last change 2024-09-20

## What you need

- KiCad 8.0 (recommended); the files can also be imported into LCEDA (EasyEDA)
- STM32CubeMX for the `.ioc` pin template
- MCU: STM32G473VET6
- IMU: ICM-42688P; magnetometer: LIS3MDLTR
- 2x CH343P USB-TTL; W25N01GVZEIG QSPI flash
- 3x SIT1042T/3 CAN transceivers; SN75176AD RS485 transceiver (both replaceable with other chips)
- 80-pin board-to-board connector between core and extension boards
- 3D-printed one-piece shim between the boards
- 24 V supply, or USB power from the onboard computer, when flashing

## Build and run

1. Read the schematics in `PDF Schematic/` first. They open without KiCad.
2. Choose an extension board: `RM2024_G473_MCB_StdExtend` for general use, or `RM2024_G473_MCB_EngExtend` for an engineer run from a single board.
3. Double-click the `.kicad_pro` file in a board folder to open that project in KiCad 8.0.
4. Order boards with the files in each `production/` folder. They are formatted for the manufacturer JLCPCB; regenerate them for another one.
5. Use `bom/ibom.html` in each board folder as an interactive placement guide when soldering. Do not ultrasonically clean the board once the IMU is soldered.
6. Print `RM2024_G473_MCB_Shim.STEP` and fit it between the boards before mating them, because the board-to-board connector is fragile.
7. Short the three ID pads on the extension board as needed to set the board ID and master/slave role.
8. Open `RM2024-Template-G473.ioc` in STM32CubeMX as the starting point for firmware. Flash with 24 V or onboard computer USB power connected, not from the programmer alone.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/hkustenterprize/RM2024-MainControlBoard/blob/main/README.md) | Chinese design notes: UART, CAN, RS485 and flash pin tables, power design, test results |
| [`PDF Schematic/`](https://github.com/hkustenterprize/RM2024-MainControlBoard/tree/main/PDF%20Schematic) | PDF schematics for all four boards |
| [`RM2024_G473_MCB/`](https://github.com/hkustenterprize/RM2024-MainControlBoard/tree/main/RM2024_G473_MCB) | Core (lower) board KiCad project with the main chips |
| [`RM2024_G473_MCB_StdExtend/`](https://github.com/hkustenterprize/RM2024-MainControlBoard/tree/main/RM2024_G473_MCB_StdExtend) | Standard extension (upper) board that brings out the connectors |
| [`RM2024_G473_MCB_EngExtend/`](https://github.com/hkustenterprize/RM2024-MainControlBoard/tree/main/RM2024_G473_MCB_EngExtend) | Engineer extension board for the single-board design, with power and pressure measurement sheets |
| [`RM2024_G473_MCB_Debugger/`](https://github.com/hkustenterprize/RM2024-MainControlBoard/tree/main/RM2024_G473_MCB_Debugger) | Small debug board KiCad project |
| [`RM2024_G473_MCB/production/`](https://github.com/hkustenterprize/RM2024-MainControlBoard/tree/main/RM2024_G473_MCB/production) | Core board manufacturing zip, BOM, positions and netlist; the other boards have the same folder |
| [`RM2024_G473_MCB/bom/ibom.html`](https://github.com/hkustenterprize/RM2024-MainControlBoard/blob/main/RM2024_G473_MCB/bom/ibom.html) | Interactive BOM for hand soldering; the other boards have one too |
| [`RM2024_G473_MCB_Shim.STEP`](https://github.com/hkustenterprize/RM2024-MainControlBoard/blob/main/RM2024_G473_MCB_Shim.STEP) | 3D-printable shim that protects the board-to-board connector |
| [`RM2024-Template-G473.ioc`](https://github.com/hkustenterprize/RM2024-MainControlBoard/blob/main/RM2024-Template-G473.ioc) | STM32CubeMX pin and peripheral template |

## Good to know

- No firmware source is listed, only a CubeMX template, so you must write or port drivers. A Word test report sits at the top level; its contents were not reviewed for this note.
- The G473 was chosen for its 3 FDCAN ports (more motors), RS485 hardware flow control, and development effort close to the F4 series. The stack is 60 x 40 x 21 mm, similar to DJI's C board.
- Only 5 UARTs are available, so pins are multiplexed in software. For example, the receiver can use UART1 (PA10) or UART3 (PB11). Plan the UART assignment for each robot; the README has examples for infantry, hero, sentry and engineer.
- Reported link tests: RS485 between boards reaches 4.8 M with under 0.09% packet loss; USB-TTL holds 2 M each way in full duplex with about 0.006% loss; IMU SPI is stable at 20 M with 82 ohm series resistors.
- A 36 ohm 1206 resistor heats the IMU to a constant 50 C. The team reports under 1 degree of drift in 5 minutes using the IMU alone.
- Known flaw: the SWD supply is isolated by a diode, so flashing can fail from voltage drop when the programmer is the only power source. The isolation was added after a failed programmer put 5 V on an MCU.
- Check the board ID in firmware. The team uses it to stop code for the wrong board from burning out the RS485 transceiver.
- The README's flash table lists PD3 for both NCS and IO2, which looks like a typo. Confirm these pins in the schematic or the `.ioc` file.
- GPL-3.0 license. The repository is archived, with its last change on 2024-09-20. The team reports no hardware instability in its matches.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
