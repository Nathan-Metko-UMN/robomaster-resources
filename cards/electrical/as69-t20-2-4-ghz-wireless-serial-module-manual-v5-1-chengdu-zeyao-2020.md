# AS69-T20 2.4 GHz Wireless Serial Module Manual, V5.1 (Chengdu Zeyao, 2020)

<!-- source: https://github.com/thrzer/WTR-EC-DOC -->
<!-- section: electrical/communication -->
<!-- about: Vendor manual for the AS69-T20 2.4 GHz wireless serial module: wiring, mode pins, configuration commands, registers, current draw and timing. -->

Vendor manual, dated 2020-09-09, for a 100 mW wireless UART module built on the SI24R1 radio chip. Written by Chengdu Zeyao Technology, not by a RoboMaster team; the WTR team (Harbin Institute of Technology, Shenzhen) keeps a copy in its embedded control docs.

[Chinese PDF](https://raw.githubusercontent.com/thrzer/WTR-EC-DOC/main/%E7%94%B5%E6%8E%A7%E7%BB%8F%E9%AA%8C%E6%89%8B%E5%86%8C/doc/as69t20cn.pdf) · [Repo](https://github.com/thrzer/WTR-EC-DOC) · 19 pages

## Key points

- The module replaces a serial cable: bytes sent on one unit come out on every unit with the same address and channel. It offers broadcast, half-duplex and full-duplex transfer with no packet length limit and 1024-byte send and receive buffers.
- Radio: 13 channels, 2405 MHz + 10 MHz x CHAN (0x00 to 0x0C). Air rate is listed as 250 kbps and adapts to the UART rate; claimed sensitivity is -102 dBm and claimed range 2.1 km. The board is 20 x 36 mm with through-hole pins and an SMA-K antenna connector.
- Supply is 2.0 to 5.5 V through an onboard LDO. Transmit current is 206 mA at 20 dBm, 76 mA at 12 dBm, 70 mA at 10 dBm and 47 mA at 5 dBm; receive is about 30 mA. Keep ripple under 100 mV and use a supply that can deliver pulses above 200 mA.
- Output power drops at low supply voltage: the table puts the limit at 3.6 V. Reception is only slightly affected.
- Mode pins: MD0=0, MD1=0 is half-duplex; MD0=1, MD1=0 is full-duplex; both high is the sleep state, the only one that accepts configuration commands. Both pins have only very weak pull-ups.
- Configuration is a 6-byte command: 0xC0 (kept after power-off) or 0xC2 (lost at power-off), then ADDH, ADDL, SPEED, CHAN, OPTION. The module answers OK or ERROR. Sending 0xC1 three times reads the settings back; 0xC4 three times resets the module.
- Factory settings read back as C0 12 34 18 00 40: address 0x1234, 9600 baud 8N1, channel 0 (2405 MHz), 20 dBm. Change the address or channel so your link does not pair with another team's default module.
- UART runs from 1200 to 115200 baud. Baud rate is set in SPEED bits 5 to 3 (011 = 9600, 111 = 115200) and parity in bits 7 to 6. OPTION bits 1 to 0 set transmit power.
- AUX low means busy, resetting or self-testing. Change modes only when AUX is high: allow about 2 ms idle, change the pins, wait about 3 ms for the switch to start, then confirm AUX has been high again for about 2 ms. A 0xC0/0xC2 write takes about 27.5 ms to answer.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | Overview and feature list |
| 5 | Electrical ratings: current, power, sensitivity, temperature |
| 6 | Wiring diagram and pin table |
| 7-9 | Mode pins, AUX behavior, UART format, power vs. voltage curve |
| 10 | Command list and replies |
| 11-13 | Register bits and factory settings |
| 13-14 | Broadcast, half-duplex and full-duplex setup |
| 15-17 | Timing for data, mode switching and commands |
| 17 | Mechanical size and pad layout |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
