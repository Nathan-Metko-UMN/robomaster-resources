# DJI RoboMaster VT03 and VT13 Video Transmission Module User Guide (v1.0, April 2025)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811832 -->
<!-- section: rules/referee-system -->
<!-- about: Official bilingual DJI manual for the VT03 and VT13 video link: mounting, linking, UART remote control frame, sync mode, LED codes and specs. -->

DJI's official manual for the referee system camera video link: the robot-side transmitter and the handheld receiver, which also works as a remote controller. It is bilingual, with a full English version on PDF pages 2-12, so no translation is needed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/02d72d7a99744eb29acc62b0225601611758943517302/RoboMaster%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E7%9B%B8%E6%9C%BA%E5%9B%BE%E4%BC%A0%E6%A8%A1%E5%9D%97VT03&VT13%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E%E4%B9%A6-CN&EN.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811832) · 22 pages · DJI RoboMaster · 2025

## Key points

- Remote control data leaves the transmitter's UART port as a 21-byte frame every 14 ms, at 921600 baud, 8 data bits, 1 stop bit, no parity and no flow control.
- Frames start with 0xA9 0x53. Stick and dial channels are 11 bits wide, from 364 to 1684 with center at 1024. The mode switch reads C=0, N=1, S=2.
- The frame also carries mouse speed on three axes, three mouse buttons and 16 keyboard keys. These need the receiver connected to a computer with RoboMaster Client logged in to the robot.
- The checksum is CRC-16/CCITT-FALSE: polynomial 0x1021, initial value 0xFFFF, no inversion and no final XOR. DJI offers sample code on its referee system download page.
- Linking outside Japan: start it from Module Setup on the main controller, then hold the receiver's power button about 2 s, release briefly, and hold about 2 s again. A green flash once per second means linked; it is needed only once.
- Japan units work differently: set the robot ID on the main controller, then log in through RoboMaster Client. The link must be redone after each receiver restart, and sync mode is not available.
- At most eight modules can run in one area. With several in use, DJI recommends sync mode, which needs one transmitter set up as a sync anchor in RoboMaster Tool 2. Keep other 5 GHz devices away.
- Mounting: use M3 screws, leave the air inlet and outlets open, and keep metal out of the marked spherical zone around the transmitter antennas (SR70 in the drawing, in mm).
- Transmitter: about 121 g, 12 V, 665 mA, about 139° field of view, f/2.8, focus from 0.6 m. Video runs up to 60 Hz with under 90 ms latency in the lab and 100 m unobstructed range.
- Updates use two programs: DJI Assistant 2 for the transmitter core version and receiver firmware, and RoboMaster Tool 2 for the transmitter firmware.
- The two language versions disagree on maximum resolution: the English table says 1920×1200, the Chinese one 1920×1080. Check before relying on either.

## Where to look

| Pages | Topic |
|---|---|
| 4 | Transmitter and receiver parts, UART and USB-C ports |
| 5 | Software list, transmitter mounting dimensions |
| 6-7 | Receiver size and linking steps, Japan and elsewhere |
| 7-9 | UART settings and remote control data frame |
| 10 | Sync mode and firmware updates |
| 11 | Interference limits and transmitter LED codes |
| 12 | Receiver LEDs and specifications |
| 13-21 | Chinese version of the same content |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
