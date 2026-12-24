# Microchip MCP2515 SPI CAN controller datasheet, Chinese edition (DS21801D_CN, 2005)

<!-- source: https://github.com/Bestow-H/robomaster-fly -->
<!-- section: electrical/communication -->
<!-- about: Chinese 2005 edition of Microchip's MCP2515 datasheet, covering the SPI-to-CAN controller's registers, bit timing, SPI commands and electrical limits. -->

Microchip's own datasheet for the MCP2515, a chip that adds a CAN 2.0B port to any microcontroller over SPI. This is the 2005 Chinese translation of revision D, found in a RoboMaster code repository. It holds no team content; Microchip itself advises using the English original.

[Chinese PDF](https://raw.githubusercontent.com/Bestow-H/robomaster-fly/main/MCP2515_CH.pdf) · [Repo](https://github.com/Bestow-H/robomaster-fly) · 84 pages

## Key points

- Open the English datasheet instead: it is document DS21801 from Microchip. The disclaimer on page 83 says the Chinese text is only a reading aid and the English version should be consulted. This copy dates from April 2005, so look for a newer revision.
- What the chip offers: CAN 2.0B up to 1 Mb/s, SPI up to 10 MHz (modes 0,0 and 1,1), 3 transmit buffers, 2 receive buffers, 6 acceptance filters and 2 masks. It is only the controller, so each node also needs a separate CAN transceiver.
- Supply is 2.7 to 5.5 V for the industrial grade, but 4.5 to 5.5 V for the extended temperature grade. Typical current is 5 mA running and 1 uA asleep. The oscillator limit is 40 MHz at 4.5 V and above, and 25 MHz over the full 2.7 to 5.5 V range.
- Always reset after power-up, by the RESET pin (low for at least 2 us) or the SPI reset command. The chip then sits in configuration mode, the only mode where bit timing, filters and masks can be changed. Switch to normal mode and read CANSTAT to confirm.
- Bit timing: one time quantum is 2 x (BRP + 1) / Fosc. The worked example gets 125 kHz from a 20 MHz crystal with BRP = 4, 16 quanta per bit and segments of 1, 2, 7 and 6. Sample at about 60-70% of the bit; a jump width of 1 is usually enough.
- Use a quartz crystal for full CAN speed; ceramic resonators are only advised up to 125 kb/s. Oscillators on different nodes should differ by no more than 1.7%.
- Clear interrupt flags with the SPI bit-modify command, not a plain write, or a flag set in the meantime can be lost. INT stays low until every enabled flag is cleared. A receive buffer takes no new message until its flag is cleared.
- Receive buffer 0 has priority and 2 filters; buffer 1 has 4. Set the BUKT bit so a message that arrives while buffer 0 is full rolls into buffer 1 instead of causing an overflow error.
- Fault finding: the warning flag sets at an error count of 96, error-passive starts at 128, and bus-off follows when the transmit count passes 255. The chip recovers from bus-off by itself after 128 x 11 idle bits. Loopback mode tests code without a bus.
- Likely misprint on page 18: the transmit priority table lists the code 11 twice. The third row, medium-low priority, should logically be 01.

## Where to look

| Pages | Topic |
|---|---|
| 1-4 | Features, block diagram, pinout |
| 7-13 | CAN frame formats |
| 15-21 | Sending messages and transmit registers |
| 23-31 | Receiving messages and receive registers |
| 32-36 | Filters and masks |
| 37-43 | Bit timing, worked example, CNF registers |
| 45-47 | Error states and error flags |
| 49-51 | Interrupts |
| 53-55 | Oscillator, capacitor values, reset circuit |
| 57-59 | Operating modes, CANCTRL and CANSTAT |
| 61 | Register map |
| 63-68 | SPI commands and timing diagrams |
| 69-73 | Electrical limits and AC timing |
| 75-78 | Package markings and dimensions |
| 79-81 | Revision history and ordering codes |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
