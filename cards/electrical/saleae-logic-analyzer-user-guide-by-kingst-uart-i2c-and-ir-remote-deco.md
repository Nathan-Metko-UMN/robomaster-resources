# Saleae logic analyzer user guide by Kingst: UART, I2C and IR remote decoding (shared 2018)

<!-- source: https://bbs.robomaster.com/article/4898 -->
<!-- section: electrical/debug-tools -->
<!-- about: Beginner guide to a Saleae-type USB logic analyzer: wiring, voltage limits, triggers, UART and I2C decoding, and sample rate limits. -->

A 12-page beginner guide from the Chinese tool seller Kingst to an 8-channel, 24 MHz USB logic analyzer used with Saleae's Logic software. It was shared in a RoboMaster post dated October 2018 and is not about any robot. It describes an old software version, so menus may differ today.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201810/12/183302ac59c2n5n45c9010.attach/Saleae%E9%80%BB%E8%BE%91%E5%88%86%E6%9E%90%E4%BB%AA%E5%BA%94%E7%94%A8%E6%89%8B%E5%86%8C--%E5%88%86%E6%9E%90%E5%8D%95%E7%89%87%E6%9C%BA%E3%80%81ARM%E3%80%81FPGA%E5%88%A9%E5%99%A8.pdf) · [Forum post](https://bbs.robomaster.com/article/4898) · 12 pages

## Key points

- Input limits: signals should stay below 5.5 V, and 7.5 V is the absolute maximum. Below 1.5 V reads as low, 1.5 to 5.5 V reads as high. Check the voltage before you clip on, since robot battery rails are far above this.
- Connect the analyzer's GND to the board's GND first, or the readings cannot be trusted. The 8 data channels can then go to any signals you want.
- Capture time is sample depth divided by sample rate: 5M samples at 2 MHz gives 2.5 s, and 1G samples at 1 MHz gives about 17 minutes. Data streams to the PC over USB, so PC memory sets the depth limit.
- Set a trigger (rising edge, falling edge, high or low level) on one channel to skip useless data before the signal starts. With no trigger set, capture begins as soon as you press Start.
- To decode UART, add Async Serial under Analyzers, then set channel, baud rate, data bits, stop bits and parity. Values can show as binary, decimal, hex or ASCII. UART sends the lowest bit first.
- In the I2C example a green dot marks start and a red dot marks stop. The trace shows device address 0x90 (write), register 0x40, the address again for reading, then the data byte, with ACK or NAK visible.
- For protocols without a decoder, measure pulses with the T1 and T2 markers. The example is an NEC infrared remote: 9 ms and 4.5 ms lead-in, then 1680 + 560 us for a 1 and 560 + 560 us for a 0, lowest bit first.
- 24 MHz is a best case, not a sustained rate. The device has only four 512-byte buffers and reports an error if the PC does not empty them in time; on a busy USB bus the maximum may drop to 16 or 12 MHz.
- To hold a high sample rate, plug straight into the PC instead of a hub, unplug other USB devices, close heavy programs and keep enough RAM free.

## Where to look

| Pages | Topic |
|---|---|
| 2 | What a logic analyzer does, with UART and I2C examples |
| 3-5 | Software install, simulation mode, hardware connection |
| 6 | Sample depth and rate, triggers, voltage limits, wiring |
| 7-8 | Reading pulse width, period, duty cycle; time markers |
| 8-11 | Setting up UART and I2C decoding |
| 11-12 | Worked example: decoding an NEC infrared remote |
| 12 | 24 MHz sampling limits and USB advice |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
