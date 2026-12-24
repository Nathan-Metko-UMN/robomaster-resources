# DJI RoboMaster Referee System User Manual V1.0 (January 2019)

<!-- source: https://bbs.robomaster.com/wiki/20204847/804679 -->
<!-- section: rules/referee-system -->
<!-- about: DJI's 2019 referee system manual: modules, menus, armor IDs, video link pairing, firmware updates and local match server setup. -->

DJI's official user manual for the 2019 referee system: robot-side modules, on-screen menus, video link pairing, firmware updates, and the server and client PC programs. It is the first release, written for the 2019 season, so check any limit or step against the current manuals.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/282d44a454754614ac4f484846c7ae5d1756990187669/2019%20RM%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E7%94%A8%E6%88%B7%E6%89%8B%E5%86%8C%20V1.0%20%E5%8F%91%E5%B8%83%E7%89%88.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/804679) · 31 pages · DJI RoboMaster Organizing Committee · 2019

## Key points

- Robot-side modules covered: main control MC02, power management PM01, light bar LI01, small armor AM02, large armor AM12, speed monitors SM01 (17 mm) and SM11 (42 mm), field interaction FI02, video link VT01 (transmitter) and VT11 (receiver), positioning UW01.
- Armor ID setup: choose Armor ID Reset, then knock each plate in the order you want. The first becomes ID 0 and the rest count up. A missing ID is treated as an offline armor module, so avoid duplicates and confirm the count by reading the armor version list.
- First power-up takes about 20 s and normally shows a yellow light bar because armor IDs are not set. Once all modules connect, it turns red or blue and the chassis, gimbal and shooter ports get power. Input voltage must not exceed 24 V.
- For bench testing, the Debug Option menu can ignore the currently offline modules, or all modules, so that chassis and gimbal still receive power. Offline settings also cover max HP, power limit (80, 120 or unlimited), muzzle speed and barrel heat.
- Video link auto pairing matches robot ID to receiver ID: Red 1-5 use 1-5 and the red drone 6; Blue 1-5 use 7, 6, 5, 4, 3 and the blue drone 2. Manual pairing needs the two units within 2 m and a press of the pairing key on each.
- Only 7 video channels are open to teams for testing, so more than 7 links at once interfere. The manual suggests running all red, all blue, or Red 1-3 against Blue 1-3.
- Local match network: a 2.4 GHz access point at 192.168.1.1 with WPA2, DHCP on and password 12345678. The server PC needs both 192.168.1.2 and 192.168.0.8 with its firewall off; client PCs use 192.168.0.100-200.
- Without a server, robots can still fight, but HP is only visible on the light bars and no winner is decided automatically. Example module lists are given for 1v1 and 3v3 matches.
- A UART user port on the power management module outputs data such as time left, HP and chassis power, and can send custom data to the operator's screen. The protocol itself is in a separate document.
- Firmware is updated with RoboMaster Tool 2 over USB to the main control module. After the new firmware is downloaded, modules that need it show their version in red. An auto-update checkbox covers every connected module that needs updating.

## Where to look

| Pages | Topic |
|---|---|
| 5-8 | Module overview, installation and connection diagrams |
| 9 | What the client and server do, required hardware and software |
| 10 | Configurable robot attributes |
| 11-12 | Example 1v1 and 3v3 module lists |
| 13-14 | Screen, buttons and live data page |
| 15-18 | Robot ID, robot type, armor ID, compass calibration, WiFi |
| 19-22 | Module versions, offline limits, debug options, fault lookup |
| 22-25 | Video link pairing, automatic and manual |
| 25 | UART user port and pin order |
| 25-26 | Step-by-step check after installation |
| 26-28 | Firmware update with RoboMaster Tool 2 |
| 28-29 | Server and client programs |
| 30 | Local network setup and IP addresses |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
