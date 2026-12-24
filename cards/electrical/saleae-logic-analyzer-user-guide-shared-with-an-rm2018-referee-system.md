# Saleae Logic Analyzer User Guide (shared with an RM2018 referee system data-parsing post)

<!-- source: https://bbs.robomaster.com/article/4493 -->
<!-- section: electrical/debug-tools -->
<!-- about: Beginner guide to a Saleae USB logic analyzer: wiring, voltage limits, sampling, triggers, UART and I2C decoding, and USB speed problems. -->

A 14-page illustrated beginner guide to an 8-channel Saleae USB logic analyzer, attached to an RM2018 post on parsing referee system data. It is a general tool manual with no RoboMaster content, and it shows an old version of the Logic software, so menus may differ today.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201804/17/151021wmtsmmbmlczbvmlb.attach/Saleae%E9%80%BB%E8%BE%91%E5%88%86%E6%9E%90%E4%BB%AA%E5%BA%94%E7%94%A8%E6%89%8B%E5%86%8C--%E7%9D%80%E8%BF%B7.pdf) · [Forum post](https://bbs.robomaster.com/article/4493) · 14 pages · 2018

## Key points

- Input limits: signals should stay below 5.5 V, and 7.5 V is the absolute maximum. Below 1.5 V reads as low; 1.5 to 5.5 V reads as high.
- Connect the analyzer GND to the board GND before measuring, or the data cannot be trusted. The 8 data channels can then go to any signals.
- Capture time is sample depth divided by sample rate: 5M samples at 2 MHz lasts 2.5 s, and 1G at 1 MHz lasts about 17 minutes. Data streams to the PC over USB, so PC memory limits the depth.
- Set a trigger (rising edge, falling edge, high or low level) on one channel to skip idle signal. With no trigger, capture begins as soon as you press Start.
- To decode UART, add the Async Serial analyzer, then set channel, baud rate, data bits, stop bits and parity. Values can be shown in binary, decimal, hex or ASCII; UART bits appear lowest bit first.
- In the I2C example a green dot marks the start and a red dot the stop. The trace shows a write to device address 0x90, register 0x40, then the read-back byte and its acknowledge bits.
- Worked example for an unknown protocol: an NEC infrared remote captured from an HS0038 receiver with a falling-edge trigger. Pulse widths are read with the T1/T2 markers and decoded by hand to 0x00, 0xFF, 0x45, 0xBA.
- The 24 MHz maximum rate is not guaranteed because the device shares USB 2.0 bandwidth and has only four 512-byte buffers. If all four fill up, capture stops with an error; expect 16 or 12 MHz on a busy bus.
- For the highest rate, plug directly into the computer instead of a hub, unplug other USB devices, close CPU-heavy programs and keep enough RAM free.

## Where to look

| Pages | Topic |
|---|---|
| 2 | What a logic analyzer does, with UART and I2C examples |
| 3-5 | Software and driver installation, simulation mode |
| 6 | Sample depth, sample rate, triggers, voltage limits and wiring |
| 7-8 | Reading captures: pulse width, period, duty cycle, time markers |
| 9-11 | Protocol decoding setup for UART and I2C |
| 11-13 | Worked example: decoding an infrared TV remote |
| 14 | Why 24 MHz sampling can fail and how to improve it |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
