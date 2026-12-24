# Referee System Serial Protocol Appendix V1.4: Supplementary Revision Notes (30 March 2023)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811363 -->
<!-- section: rules/referee-system -->
<!-- about: DJI's March 2023 changes to the V1.4 referee serial protocol: custom controller, sentry position, radar marking and minimap path commands. -->

DJI's 10-page amendment to the V1.4 referee system serial protocol for the 2023 season. It replaces or adds single commands, with separate sections for RMUL and RMUC. It is old: check IDs, lengths and rates against the current season's protocol before coding.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/9e16463d441e49a38be13830d164db501764044352826/RoboMaster%20%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E4%B8%B2%E5%8F%A3%E5%8D%8F%E8%AE%AE%E9%99%84%E5%BD%95%20V1.4%20%E5%A2%9E%E8%A1%A5%E4%BF%AE%E8%AE%A2%E8%AF%B4%E6%98%8E%EF%BC%8820230330%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811363) · 10 pages · DJI RoboMaster Organizing Committee · 2023

## Key points

- Serial settings and frame format stay as in V1.4. Each command listed here fully replaces the old description; everything else still needs the original V1.4 file. The RMUL and RMUC sections are independent.
- Custom controller data (0x0302) is 30 bytes at up to 30 Hz in both leagues, but the receiving port differs: RMUL robots read it from the power management module's User port, RMUC robots from the video link transmitter's serial port.
- RMUC has two data paths. The normal link runs from the server through the referee main control module to the User port; the video link runs from the operator client to the video module's serial port. 0x0302 and 0x0306 use the video link.
- 0x0208 (6 bytes, 10 Hz) gives allowed 17 mm rounds, allowed 42 mm rounds and remaining gold coins, each as uint16. 0x0104 (2 bytes) gives the penalty level (yellow, red, forfeit) and the offending robot ID.
- New 0x020B sends the sentry the x/y positions of its own hero, engineer and infantry 3, 4 and 5 as floats in meters, at 1 Hz (40 bytes). The origin is the field corner near the red supply station, with X toward blue.
- New 0x020C tells the radar station how far each of six enemy robots (hero, engineer, three infantry, sentry) has been marked, on a 0-120 scale, at 1 Hz.
- New 0x0306 lets a custom controller emulate keyboard and mouse on the operator client: two keys at once, plus absolute pixels on a 1920x1080 screen. A click takes three frames: move unpressed, press at that position, release there.
- New 0x0307 (103 bytes, max 1 Hz) lets the sentry draw its path on its own drone operator's minimap: an intent (attack, defend, move), a start point in decimeters and 49 int8 x/y steps, each relative to the previous point.
- Two 0x0303 messages must be at least 3 seconds apart.
- Robot IDs are 1-11 for red and 101-111 for blue, including dart, radar station, outpost and base. Operator client IDs are 0x0101-0x0106 for red and 0x0165-0x016A for blue.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Scope, RMUL change to 0x0302, start of RMUC section |
| 2-3 | Normal link and video link data paths |
| 4 | Table of changed and new RMUC commands; penalty data 0x0104 |
| 5 | Allowed rounds and coins 0x0208 |
| 5-6 | Ground robot positions for the sentry 0x020B |
| 6 | Radar marking progress 0x020C |
| 6-7 | Custom controller data 0x0302 (RMUC); 0x0303 interval |
| 7 | Keyboard and mouse emulation 0x0306 |
| 7-8 | Sentry path on the minimap 0x0307 |
| 8-9 | Robot and operator client ID list |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
