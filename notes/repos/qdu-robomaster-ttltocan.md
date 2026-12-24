# TTLtoCANforTOF: UART-to-CAN adapter board for ToF sensors (Future, Qingdao University)

<!-- source: https://github.com/QDU-Robomaster/TTLtoCAN -->
<!-- section: electrical/communication -->
<!-- about: KiCad 10 design for a 36 x 20 mm STM32G0B1 board that powers a ToF sensor from 24 V and links its UART to CAN; firmware is not included. -->

A 36.00 x 20.05 mm board that powers a time-of-flight (ToF) distance sensor from 24 V and is meant to pass its UART data to a CAN bus through an STM32G0B1. By the Qingdao University team; no specific robot is named. Hardware files are included, firmware is not.

[Repository](https://github.com/QDU-Robomaster/TTLtoCAN) · WEILAI (Qingdao University) · license: not stated · last change 2026-11-17

## What you need

- KiCad 10.0.x to open the project
- 24 V nominal supply through an AMASS XT30U-F connector (J4)
- ToF sensor with a TTL UART interface and 5 V supply
- JST GH 1.25 mm cables: 4-pin for the sensor (J3), 2-pin for CAN (J2)
- SWD debug probe with a cable for Molex CLIK-Mate 502386-0470, 4-pin (J6)
- Your own firmware for the STM32G0B1CBTx (LQFP-48)

## Build and run

1. Open `TTLtoCANforTOF.kicad_pro` in KiCad 10.0.x, then open the schematic and PCB editors from there. `sym-lib-table` sets the project symbol library paths.
2. Order the board from the files in `Production_documents/` (2 layers, 1.6 mm thick) and the parts from the list in `BOM/`.
3. Wire power to J4: pin 1 GND, pin 2 the 24 V input.
4. Wire the sensor to J3: pin 1 board TX to sensor RX, pin 2 board RX to sensor TX, pin 3 GND, pin 4 5 V output.
5. Wire the bus to J2: pin 1 CAN_L, pin 2 CAN_H.
6. Write firmware that reads the sensor on USART1 and sends CAN messages, then flash it through J6: pin 1 SWDIO, pin 2 SWCLK, pin 3 GND, pin 4 3.3 V reference.

## Where things are

| Path | What is there |
|---|---|
| [`TTLtoCANforTOF.kicad_pro`](https://github.com/QDU-Robomaster/TTLtoCAN/blob/main/TTLtoCANforTOF.kicad_pro) | KiCad project file, open this first |
| [`TTLtoCANforTOF.kicad_sch`](https://github.com/QDU-Robomaster/TTLtoCAN/blob/main/TTLtoCANforTOF.kicad_sch) | Current schematic |
| [`TTLtoCANforTOF.kicad_pcb`](https://github.com/QDU-Robomaster/TTLtoCAN/blob/main/TTLtoCANforTOF.kicad_pcb) | Current PCB layout |
| [`BOM/`](https://github.com/QDU-Robomaster/TTLtoCAN/tree/main/BOM) | Bill of materials |
| [`Production_documents/`](https://github.com/QDU-Robomaster/TTLtoCAN/tree/main/Production_documents) | Manufacturing and assembly output files |
| `3Dmodel/TTLtoCANforTOF.step` | STEP model of the whole board |
| [`Documents/`](https://github.com/QDU-Robomaster/TTLtoCAN/tree/main/Documents) | Engineering guide (wiring, production files, debugging plan), preview images and check reports |
| [`sym-lib-table`](https://github.com/QDU-Robomaster/TTLtoCAN/blob/main/sym-lib-table) | Symbol library path configuration |

## Good to know

- No firmware and no message protocol are provided. The board does not convert anything until you write both, including the CAN IDs and data layout.
- Power path: a TPS54202 buck converter with a 15 uH inductor makes 5 V, then an ME6211C33M5 linear regulator makes 3.3 V for the logic.
- The input side has a Si2309CDS P-channel MOSFET and a BZT52-C12 Zener diode in the protection circuit.
- The CAN transceiver is listed as TCAN3413DR, marked as the current schematic value. Check it against the BOM before ordering.
- 24 V in and 5 V out are given as design targets. The README reports no measured voltage, current limit, UART baud rate or CAN bit rate.
- Some parts have no 3D model, so the previews and probably the STEP file are incomplete. The README says to rely on footprints and the BOM for assembly.
- The README links a `History/` folder of old snapshots, not meant for production, but that folder is not in the repository's top-level listing.
- No license is stated. Ask the team before reusing or publishing the design.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
