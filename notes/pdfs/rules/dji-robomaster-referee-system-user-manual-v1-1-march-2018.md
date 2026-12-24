# DJI RoboMaster Referee System User Manual V1.1 (March 2018)

<!-- source: https://bbs.robomaster.com/wiki/20204847/804679 -->
<!-- section: rules/referee-system -->
<!-- about: Official 2018 DJI manual for setting up the referee system: modules, menus, armor IDs, video link pairing, updates and local match network. -->

DJI's official user manual for the 2018 referee system: robot-side modules, menus, video link pairing, firmware updates, and the server and client PC setup. It is old; later seasons changed modules, software and rules, so check current manuals before relying on it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/85989c9028f14dd0bc968e5f78e820dd1756990043940/RoboMaster2018%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E8%B5%9B%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E7%94%A8%E6%88%B7%E6%89%8B%E5%86%8Cv1.1.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/804679) · 24 pages · DJI RoboMaster (official) · 2018

## Key points

- Robot side: one main control module plus 1-15 armor modules, and at most one each of 17 mm speed, 42 mm speed, field interaction (RFID), video link and positioning modules. Rated input is 12 V.
- If any module fails the power-on self-check, the light bar stays yellow. Missing or duplicate armor IDs count as an offline module and keep the robot's power output off.
- Armor IDs: choose Armor ID Reset, then tap the plates in the order you want. Numbering starts at 0, and a plate's light goes out and returns when it is set. Confirm by reading the armor versions and counting the plates.
- For bench work, the Debug Option menu can ignore only the currently offline modules or all of them, so the chassis and gimbal get power without a full module set.
- The menu also sets robot type and ID, maximum HP, power limit (80, 120 or unlimited in the example), muzzle speed limits and barrel heat limits. It returns to the main page after 30 s without a key press.
- Video link pairs automatically by robot ID, with the receiver ID set over USB in RoboMaster Tools, or manually with pairing buttons at under 2 m. Allow about 20 s for boot; solid green NETWORK lights mean linked.
- Only 7 video channels are open to users, so more than 7 links at once interfere. For practice matches the manual suggests Red 1-3 against Blue 1-3.
- A user UART on the main module outputs remaining match time, HP and chassis current and voltage, and accepts custom data for the operator UI. The protocol itself is in the season's rule documents, not here.
- Firmware updates use RoboMaster Assistant, an internet connection and a serial adapter on the display's UART. The adapter must be stable at 921600 baud, or updates may be slow or fail.
- Local match network: 2.4 GHz only. Access point at 192.168.1.1 with DHCP, WPA2 and the password 12345678 (any SSID); server PC at 192.168.1.2 plus 192.168.0.8 with the firewall off; client PCs at 192.168.0.100-200.
- Likely typo: page 22 gives the server's second address as 192.198.0.8, while page 21 says 192.168.0.8. The page 21 value matches the client address range.

## Where to look

| Pages | Topic |
|---|---|
| 4-6 | Module overview and mounting positions |
| 7 | Client and server hardware and software; module counts |
| 8-10 | Configurable robot attributes; 1v1 and 3v3 module lists |
| 10-14 | Display menus, buttons, debug options, limits, robot ID, WiFi |
| 15 | Self-check and armor ID setup |
| 15-18 | Video link pairing, automatic and manual |
| 18 | User UART pinout |
| 19-20 | Firmware updates |
| 20-21 | Server and client software setup |
| 21-22 | Robot-side function checklist |
| 22-23 | Building the local network |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
