# DJI DT7 and DR16 2.4 GHz Remote Controller and Receiver User Manual, V1.0 (2016.09)

<!-- source: https://bbs.robomaster.com/wiki/20204847/814505 -->
<!-- section: embedded/drivers -->
<!-- about: DJI manual for the DT7 remote and DR16 receiver, with specifications, the 18-byte DBUS frame layout and STM32F4 receive code. -->

DJI's manual for the DT7 transmitter and DR16 receiver used to drive RoboMaster robots, with the DBUS frame layout and STM32F4 sample code. It dates from September 2016, so check the current rules and referee system documents for which control links are allowed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/be9e263d6eb94f3c8e493499ece0ca8b1760865062497/4.RoboMaster%20%E6%9C%BA%E5%99%A8%E4%BA%BA%E4%B8%93%E7%94%A8%E9%81%A5%E6%8E%A7%E5%99%A8%EF%BC%88%E6%8E%A5%E6%94%B6%E6%9C%BA%EF%BC%89%E7%94%A8%E6%88%B7%E6%89%8B%E5%86%8C.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/814505) · 12 pages · DJI

## Key points

- Serial settings: 100 kbps, 8 data bits, even parity, 1 stop bit, no flow control. The receiver sends one 18-byte frame every 14 ms while linked to the transmitter.
- DBUS uses TTL levels but is inverted relative to normal UART. Put a transistor inverter ahead of the microcontroller pin, or the UART will not read it correctly.
- Four stick channels take 11 bits each, starting at bits 0, 11, 22 and 33. Values run from 364 to 1684 with center at 1024, so subtract 1024 to get a signed command.
- Switches S1 and S2 take 2 bits each: 1 is up, 2 is down, 3 is middle. The table puts S1 at bit 44 and S2 at bit 46, but the sample code reads S1 from bits 46-47 and S2 from bits 44-45. Test with your own remote to see which is right.
- Mouse and keyboard data come from a PC connected to the DT7 by USB. Mouse X, Y and Z speeds are signed 16-bit values at bits 48, 64 and 80; the left and right buttons are bytes at bits 96 and 104.
- Keys are a 16-bit field at bit 112, one bit per key: W, S, A, D, Q, E, Shift, Ctrl for bits 0 to 7. A reserved 16-bit field follows at bit 128. The sample parser reads only the low key byte.
- The sample code targets the STM32F405RGT6: USART2 receive on PA3, DMA1 Stream 5 Channel 4 with two buffers, and an idle-line interrupt that parses only complete 18-byte frames.
- Check the sample before copying it: a header comment says 8-N-1, but the code and the parameter table use even parity. The code also has no signal-loss timeout, so add your own failsafe.
- DR16 receiver: 4 to 8.4 V supply, 145 mA at 5 V, 41 x 29 x 5 mm, 10 g, sensitivity -97 dBm at 1% packet error. The DT7 transmitter works only with this receiver.
- DT7 transmitter: 7 channels, 2000 mAh 3.7 V lithium battery, up to 12 hours of use and up to 1000 m range in open outdoor space. Charge it switched off; the power light is red while charging and green when full.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Box contents and product overview |
| 3-4 | Transmitter and receiver specifications |
| 4-5 | Power on and off, battery lights, charging |
| 5-6 | Control link and DBUS serial settings |
| 6-7 | 18-byte frame layout: sticks, switches, mouse, keys |
| 8-9 | Sample code: constants and data structure |
| 9-10 | Sample code: USART, interrupt and DMA setup |
| 10-11 | Sample code: frame parser |
| 11-12 | Sample code: idle interrupt and buffer switching |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
