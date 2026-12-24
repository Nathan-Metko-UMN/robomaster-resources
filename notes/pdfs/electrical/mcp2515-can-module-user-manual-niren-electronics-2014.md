# MCP2515_CAN Module User Manual (NiRen Electronics, 2014)

<!-- source: https://bbs.robomaster.com/article/103 -->
<!-- section: electrical/communication -->
<!-- about: Vendor manual for a 5 V SPI-to-CAN module (MCP2515 and TJA1050) with pinout, wiring to an 8051 board, and loopback and two-module tests. -->

Short vendor manual for a small SPI-to-CAN adapter board, written by the NiRen communication module team and dated June 2014. It is a general electronics product, not a RoboMaster part, and its examples target 8051-type STC microcontrollers.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201502/27/184342j0c5izda5biio4mo.attach/MCP2515_CAN%E6%A8%A1%E5%9D%97%E7%94%A8%E6%88%B7%E6%89%8B%E5%86%8C.pdf) · [Forum post](https://bbs.robomaster.com/article/103) · 8 pages · NiRen Electronics (vendor, not a RoboMaster team)

## Key points

- The board pairs an MCP2515 CAN controller with a TJA1050 transceiver, so a microcontroller without built-in CAN can join a bus over SPI. It runs on 5 V DC and measures 4 x 2.8 cm.
- It supports CAN 2.0B at 1 Mb/s, with standard, extended and remote frames and 0 to 8 data bytes per frame.
- Jumper J1 switches the onboard 120 ohm termination resistor in or out. CANH and CANL come out on both a 2-pin screw terminal (J2) and a pin header (J3).
- Control pins are CS (active low), SO, SI, SCLK and INT. The sample code wires them to an STC 8051 board as SCK P2.3, MOSI P2.2, MISO P2.1, CS P2.0 and INT P3.3; these can be changed in code.
- Test one module first in loopback mode: the chip receives its own messages internally and sends nothing on the bus. Text sent from a PC serial tool at 9600 baud should come back (11.0592 MHz crystal).
- The two-way test needs two modules, joined CANH to CANH and CANL to CANL. Both microcontrollers must run the same example, either standard frame or extended frame, not one of each.
- The manual warns that large messages or fast repeated sending can lose data, because the 8051 chip has limited processing capacity.

## Where to look

| Pages | Topic |
|---|---|
| 4 | Module overview, specifications and pin table |
| 5-6 | Wiring to an STC 8051 board and single-module loopback test |
| 7 | Two-module test with standard and extended frames |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
