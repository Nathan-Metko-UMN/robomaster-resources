# RoboMaster remote control protocol V1.4: DT7 transmitter and DR16 receiver DBUS frame (2016)

<!-- source: https://bbs.robomaster.com/article/2309 -->
<!-- section: embedded/drivers -->
<!-- about: Protocol sheet for the DT7 remote and DR16 receiver: DBUS settings, 18-byte frame layout and STM32F4 decoding code. -->

A 9-page protocol sheet for the DJI DT7 transmitter and DR16 receiver, with STM32F4 sample code; the copy is dated March 2016. It covers the DBUS frame that carries stick, switch, mouse and keyboard data. It is old, so check current rules for which remotes and links are allowed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201603/12/200903bjp124r57plsuu7a.attach/%E9%81%A5%E6%8E%A7%E5%99%A8%E6%8E%A7%E5%88%B6%E5%8D%8F%E8%AE%AEV1.4.pdf) · [Forum post](https://bbs.robomaster.com/article/2309) · 9 pages · 2016

## Key points

- Link settings: 100 kbps, 8 data bits, even parity, 1 stop bit, no flow control. The receiver sends one 18-byte frame every 7 ms once it is paired with the transmitter.
- The signal is TTL level but inverted compared with normal UART, so the board needs a transistor inverter before the MCU receive pin.
- Receiver pins: 4 is ground, 5 is supply (4 to 8.4 V), 6 is DBUS data out.
- Four stick channels of 11 bits each are packed from bit 0. Range is 364 to 1684 with center at 1024, so subtract 1024 to get a signed value of +/-660.
- Switches S1 and S2 take 2 bits each: 1 is up, 2 is down, 3 is middle.
- Mouse X, Y and Z speeds are signed 16-bit values in bytes 6-11. Left and right buttons are bytes 12 and 13, with 1 meaning pressed.
- Keyboard state is a bit field in bytes 14-15: bits 0 to 7 are W, S, A, D, Q, E, Shift, Ctrl. Bytes 16-17 are reserved in this version.
- Our check: the bit offsets printed for the mouse buttons and keys (86, 94, 102) do not fit the field lengths. The struct and code imply 96, 104 and 112, so follow the byte numbers.
- Our check: the table puts S1 at bit 44 and S2 at bit 46, but the sample decoder reads them the other way round. Test both switches on real hardware.
- The sample code targets the STM32F405 with the old Standard Peripheral Library: USART2 receive on PA3, DMA1 Stream 5 Channel 4 in circular mode, decoding in the transfer-complete interrupt.
- Our check: a comment in the sample says 8-N-1 while the code sets even parity. The code also has no frame alignment or lost-signal check, so add both before using it on a robot.
- Setup warning: install only the DT7 driver, not the tuning software, and do not upgrade the transmitter firmware. The RoboMaster units are custom and an upgrade can make them unusable.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Product links and firmware warning |
| 2 | Control link, receiver pins, frame timing |
| 3 | DBUS settings, stick and switch fields |
| 3-4 | Mouse and keyboard fields |
| 4-5 | Frame layout as a C struct |
| 6-7 | Sample code: constants and data types |
| 7-8 | Sample code: USART, interrupt and DMA setup |
| 8-9 | Sample code: decoding the 18 bytes |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
