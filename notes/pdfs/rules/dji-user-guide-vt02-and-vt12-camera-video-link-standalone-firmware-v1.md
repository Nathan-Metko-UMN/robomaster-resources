# DJI user guide: VT02 and VT12 camera video link, standalone firmware (V1.0, Nov 2025)

<!-- source: https://bbs.robomaster.com/wiki/20204847/817329 -->
<!-- section: rules/referee-system -->
<!-- about: DJI guide to running the VT02/VT12 video link without the referee system: firmware switch, serial channel commands and client setup. -->

Official DJI guide, V1.0 from November 2025, to the standalone firmware for the VT02/VT12 video link. With it the transmitter gives video without the rest of the referee system, which helps when testing a robot on the bench. The steps themselves name only the VT02.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/65a1ac326d1741e6bc79bbd173fba7ce1764577885074/RoboMaster%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E7%9B%B8%E6%9C%BA%E5%9B%BE%E4%BC%A0%E6%A8%A1%E5%9D%97VT02&VT12%EF%BC%88%E5%8D%95%E6%9C%BA%E7%89%88%EF%BC%89%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/817329) · 8 pages · DJI RoboMaster (official) · 2026

## Key points

- Two transmitter firmware versions exist. V12.0.0.1 is standalone and needs only power plus a channel set over serial. V12.0.0.2 is the regular one and must be connected to the referee system.
- Regular to standalone: use the normal referee system firmware upgrade steps in RMTool.
- Standalone back to regular: pick the firmware version in RMTool, leave the transmitter unconnected from the referee system, click the transmitter upgrade button, then connect the transmitter at once and wait for it to finish.
- Serial settings for the transmitter's video link port: 115200 baud, 8 data bits, 1 stop bit, no parity, no hardware flow control. Messages use the referee system serial protocol framing.
- Command 0x0F01 sets the channel. Send 1 byte, value 1 to 6, at most once per second. Reply 0 means set, 1 means the link is still starting up, 2 means the channel setting was wrong.
- Command 0x0F02 reads the current channel. Send no data, at most twice per second. Reply 0 means no channel is set, 1 to 6 is the active channel.
- Wait about 10 seconds after power-on, until the status light shows startup is done, before setting a channel. Example frame for channel 1: A5 01 00 00 68 01 0F 01 8B BD.
- The receiver needs only power and a connection to the PC. In RoboMasterClient (11.0.1.128 in the example), switch to the old video link and log in as Red 1, then check that the channel is 1.
- The standalone version does not support the Japanese video channels. The table matching robot IDs to channels is not here; the guide points to section 6 of the RoboMaster referee system FAQ.

## Where to look

| Pages | Topic |
|---|---|
| 4 | Firmware versions and switching between them in RMTool |
| 5 | Serial settings and channel commands 0x0F01 and 0x0F02 |
| 6 | Example frames, receiver setup and client setup |
| 7 | Pointer to the robot ID and channel table; Japan channel limit |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
