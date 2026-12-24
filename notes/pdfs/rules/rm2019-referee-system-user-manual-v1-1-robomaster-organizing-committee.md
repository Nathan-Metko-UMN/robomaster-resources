# RM2019 Referee System User Manual v1.1 (RoboMaster Organizing Committee, March 2019)

<!-- source: https://bbs.robomaster.com/wiki/20204847/804679 -->
<!-- section: rules/referee-system -->
<!-- about: Official 2019 manual for setting up referee system modules, video links, firmware updates and a private match server; outdated for current seasons. -->

Official DJI user manual for the 2019 referee system: on-robot modules, main controller menus, video link pairing, and the PC client and server for private matches. It is old: later seasons changed modules, software and rules, so use it only for 2018-2019 era hardware.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/8530159c4070451da1a1521449dc74361756990269213/RM2019%20%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E7%94%A8%E6%88%B7%E6%89%8B%E5%86%8C%20%28%E4%B8%AD%29%20%E5%8F%91%E5%B8%83%E7%89%88%20v1.1.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/804679) · 36 pages · RoboMaster Organizing Committee (DJI) · 2019

## Key points

- Covers these modules: main controller MC02, power management PM01, light bar LI01, armor AM02 (small) and AM12 (large), speed monitors SM01 (17 mm) and SM11 (42 mm), field interaction FI02, positioning UW01, and video links VT01/VT11 (2018) and VT02/VT12 (recommended for 2019).
- Armor IDs: long-press confirm, open System Setup, Armor ID Setup, Armor ID Reset, then hit the plates in order. The first plate becomes ID 0 and the rest count up. Duplicate or missing IDs show up as an offline armor module.
- Bench testing: Debug Option > Ignore Cur Offline skips the self-check for modules that are not connected, so chassis and gimbal still get power. Offline settings also cover HP, barrel heat, muzzle speed and power limit (80, 120 or Unlimited).
- Private LAN: 2.4 GHz access point at 192.168.1.1, WPA2, password 12345678, DHCP on. The server PC needs both 192.168.1.2 and 192.168.0.8 with its firewall off; client PCs use 192.168.0.100-200; robots get 192.168.1.20-230.
- VT02/VT12 video links need a one-time region activation of transmitter and receiver in RoboMaster Tool 2, with internet access. Mode 1 is China and other regions, mode 2 is Japan. It cannot be redone, so check the region first.
- Video channels follow robot ID. For VT02/VT12 outside Japan there are only 6 channels and red and blue IDs share them (Red 1 and Blue Aerial both use 1). Test with one color only, or with Red 1-3 against Blue 1-3.
- If VT12 pairs but the client shows no picture, check that the receiver's network adapter on the PC is set to 192.168.42.105. With several links, bring up one fully before powering the next.
- First power-up: input must not exceed 24 V, and boot takes about 20 s. A yellow light bar is normal until armor IDs are set. Red or blue means all modules are connected and the chassis, gimbal and shooter ports have output.
- The power management module has a user UART (Rx, Tx, GND) that outputs match time left, robot HP and live chassis power, and can send custom data to the operator's screen. The protocol itself is in a separate document.
- Without a LAN and server you can still play using light bars to judge HP, but the client shows no HP and no winner is declared. The manual lists module counts for sample 1v1 and 3v3 matches, with an optional base robot.

## Where to look

| Pages | Topic |
|---|---|
| 5-8 | Module list, model numbers, installation and wiring diagrams |
| 9 | Client and server: required hardware and software |
| 10-12 | Configurable robot attributes; 1v1 and 3v3 module lists |
| 13-14 | Main controller screen, buttons and live data page |
| 15-18 | Robot ID and type, armor ID, compass calibration, WiFi |
| 19-22 | Module versions, offline limits, debug options, fault codes |
| 22-25 | VT01/VT11 video link: automatic and manual pairing |
| 25-27 | VT02/VT12 activation and channel tables |
| 28-30 | VT02/VT12 pairing steps, channel conflicts, Japan limits |
| 30 | User UART location and pin order |
| 31 | Ten-step check after installation |
| 31-33 | Firmware updates with RoboMaster Tool 2 |
| 34-35 | Server and client setup, LAN and IP addresses |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
