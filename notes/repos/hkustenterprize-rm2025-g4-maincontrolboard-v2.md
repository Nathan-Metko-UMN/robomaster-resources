# RM2025 G4 Main Control Board V2: STM32G473 two-board stack, HKUST ENTERPRIZE, 2025

<!-- source: https://github.com/hkustenterprize/RM2025-G4-MainControlBoard-V2 -->
<!-- section: electrical/main-boards -->
<!-- about: KiCad 8 design files for HKUST ENTERPRIZE's 2025 STM32G473 main controller, a 60x40 mm core and expansion board stack with IMU, 3 FDCAN and RS485. -->

KiCad hardware design for a RoboMaster main controller by ENTERPRIZE (HKUST). A core board holds the MCU, IMU and other main chips; an expansion board on top breaks out connectors. Schematics, PCBs, production files and soldering BOMs are included. No firmware is listed, and no specific robot type is named.

[Repository](https://github.com/hkustenterprize/RM2025-G4-MainControlBoard-V2) · HTML · ENTERPRIZE (Hong Kong University of Science and Technology) · 2025 · license: GPL-3.0 · last change 2025-08-09

## What you need

- KiCad 8.0 (the README says the projects can also be imported into LCEDA/EasyEDA)
- MCU: STM32G473VET6
- IMU: ICM-42688P on SPI2, with heater
- 2x CH343P USB-serial chips
- 3x FDCAN with SIT1042T/3 transceivers
- 1x RS485 with SN75176AD and hardware direction control
- QSPI flash: W25N01GVZEIG
- 80-pin board-to-board connector between core and expansion boards
- 3D-printed base and spacer (STEP files supplied)

## Build and run

1. Open the `.kicad_pro` file in `RM2025_G473_MCB/` (core board) or `RM2025_G473_MCB_StdExtend/` (expansion board) with KiCad 8.0. The README also links KiCanvas online previews.
2. To order boards, take the zip from the `production` folder of each project and drop it into the JLC (JLCPCB) ordering assistant.
3. For hand soldering, use the interactive BOM in each project's `ibom` folder.
4. Print the base and the spacer from the two STEP files in the top level. The spacer's file name says it must be fitted.
5. Stack the boards through the 80-pin connector: core board at the bottom, expansion board on top.
6. Write or port your own firmware from the README pin tables. TX/RX: CAN1 PD1/PD0, CAN2 PB6/PB5, CAN3 PB4/PB3. IMU on SPI2: SCLK PB13, MISO PB14, MOSI PB15, CS PB12, DRDY PB10.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/hkustenterprize/RM2025-G4-MainControlBoard-V2/blob/main/README.md) | Main parts, changes from the 2024 board, and full pin and UART tables |
| [`RM2025_G473_MCB/`](https://github.com/hkustenterprize/RM2025-G4-MainControlBoard-V2/tree/main/RM2025_G473_MCB) | Core board (lower) KiCad project, with production files and interactive BOM |
| [`RM2025_G473_MCB_StdExtend/`](https://github.com/hkustenterprize/RM2025-G4-MainControlBoard-V2/tree/main/RM2025_G473_MCB_StdExtend) | Standard expansion board (upper) KiCad project, with production files and interactive BOM |
| [`image/`](https://github.com/hkustenterprize/RM2025-G4-MainControlBoard-V2/tree/main/image) | Image folder |
| [`LICENSE`](https://github.com/hkustenterprize/RM2025-G4-MainControlBoard-V2/blob/main/LICENSE) | GPL-3.0 license text |

## Good to know

- Size is 60x40 mm, which the README gives as matching the C board (DJI's RoboMaster development board).
- Changes from the 2024 board: length-matched QSPI flash traces, MCU supply moved from buck to LDO, magnetometer removed, CH343P flow-control pins disconnected, two GPIO connectors added to the core board.
- The expansion board gained a 7-pin connector for a swerve power distribution board and four WS2812 status LEDs. The buzzer moved to the core board.
- Receiver input (DR16 or i10B) is wired to both PA10 (UART1) and PB11 (UART3). Use either one and leave the other pin floating.
- UART4 (PC10/PC11) works as a plain UART if RS485 is unused: set DE pin PA15 high and leave the RS485 connector unplugged.
- UART1, UART2 and UART3 each appear on several pin sets (A/B/C) with different jobs, so check the UART table before assigning devices. UART1A and UART5 are meant for the referee system or video link.
- IMU heating is switched by PA4, using TIM3_CH2 or plain GPIO. PA8 reads the 24 V input and PA9 the 5 V rail by ADC.
- The power network section of the README is empty. It gives no input voltage range, current limits, test results, firmware or example code.
- Licensed GPL-3.0. The repository was created and last changed on 2025-08-09. The 2024 predecessor is `hkustenterprize/RM2024-MainControlBoard`.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
