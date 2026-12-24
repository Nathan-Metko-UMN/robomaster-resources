# CH9329 / CH9329F serial-to-USB keyboard and mouse chip datasheet V1.2 (WCH), from XJTU 2025

<!-- source: https://bbs.robomaster.com/article/769425 -->
<!-- section: electrical/communication -->
<!-- about: WCH datasheet for the CH9329 and CH9329F UART-to-USB keyboard/mouse chips, shared with Xi'an Jiaotong University's RM2025 operator macro keyboard. -->

Chip maker WCH's V1.2 datasheet for a chip that turns UART data into USB keyboard, mouse or custom HID input. Xi'an Jiaotong University's Duxing team included it in its open-source RM2025 operator macro keyboard release. It covers the chip only, not the team's keyboard design.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/14a4b5fd98304443b5a2accf62c23fdb1755142783612/CH9329DS1.PDF) · [Forum post](https://bbs.robomaster.com/article/769425) · 11 pages · Duxing, Xi'an Jiaotong University · 2025

## Key points

- What it does: a microcontroller sends serial data and the PC sees a standard USB keyboard, mouse or custom HID device. Windows, Linux, Android and macOS already include the driver.
- Two versions: CH9329 (SOP16, 12 Mbps USB, no crystal, UART 1200 to 115200 baud) and CH9329F (QFN32 4x4 mm, 480 Mbps USB, UART up to 15 Mbaud, 5 GPIO, RTS/CTS). WCH recommends the F version.
- MODE1/MODE0 pins set the USB identity at power-up. Left floating, the chip is a keyboard + mouse + custom HID composite. Mode 1 is keyboard only, mode 2 is keyboard + mouse (advised for Linux, Android and macOS), mode 3 is custom HID only.
- CFG1/CFG0 pins set the serial format: protocol packets (default), ASCII or transparent. Using keyboard and mouse together requires protocol mode, and badly formatted data is dropped. The packet format is in a separate WCH protocol document, not here.
- In transparent mode with the default USB mode, every 8 serial bytes become one keyboard report. Pressing A is 00 00 04 00 00 00 00 00, and eight zero bytes release it.
- Default baud rate is 9600, 8 data bits, 1 stop bit. The plain CH9329 cannot run 115200 baud on a 3.3 V supply. Receive baud error must stay within 2%.
- CH9329 supply wiring: at 5 V, put about 0.1 uF on V33. At 3.3 V, tie V33 to VCC and add a 4.7 kohm pull-down on the UP pin.
- CH9329F wiring: at 5 V, feed VCC5; at 3.3 V, tie VCC5 to VDD33. Ground the pad under the chip. Use a 24 MHz crystal, or ground XI to run on the internal clock if baud error allows. Power VIO (1.2 to 3.3 V) from the same supply as the main controller.
- Layout: connect D+ and D- directly with no series resistors, route them as a close parallel pair with ground alongside, and keep decoupling capacitors near the power pins. ESD parts on the USB lines should be under 2 pF.
- Settings such as baud rate, VID/PID and USB strings are kept without power and take effect after the next power-up or reset. Pull SET low to force protocol mode for setup. Hold DEF low for over 3 s to restore factory defaults.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Overview and feature list |
| 2-4 | Packages, pinout and pin functions |
| 4-5 | Power supply, clock, flow control and baud rates |
| 5-7 | USB modes, serial modes, recommended combinations, factory reset |
| 7-8 | Absolute maximum ratings and electrical parameters |
| 9 | Package drawings |
| 10-11 | CH9329F reference schematic and PCB layout advice |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
