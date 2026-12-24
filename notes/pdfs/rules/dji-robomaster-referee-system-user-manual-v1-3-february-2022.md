# DJI RoboMaster Referee System User Manual V1.3 (February 2022)

<!-- source: https://bbs.robomaster.com/wiki/20204847/804679 -->
<!-- section: rules/referee-system -->
<!-- about: Official DJI manual (V1.3, 2022) for setting up, calibrating, updating and networking the referee system modules, video link, server and client. -->

DJI's official setup manual for the robot-side referee system modules plus the Server and Client software, V1.3 from February 2022. It is old: check menus, limits, module models and channels against current season documents.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/d23fe934767346c585451b2198a2beca1756990776340/RoboMaster%20%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E7%94%A8%E6%88%B7%E6%89%8B%E5%86%8CV1.3.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/804679) · 34 pages · DJI RoboMaster (official) · 2022

## Key points

- Hardware covered: main controller MC02, power management module PM02, light bar LI01, armor AM02 (small) and AM12 (large), speed monitors SM01 (17 mm) and SM11 (42 mm), field interaction module FI02, video link VT02/VT12, positioning module UW01.
- Armor IDs: long-press confirm, open module settings, choose the armor ID reset, then hit each plate in order. The first hit becomes ID 0 and the rest count up. Duplicate or unset IDs show up as offline armor.
- Speed monitor IDs: after the reset, block the front infrared sensor of each unit with an opaque object. 17 mm units get even IDs (0, 2, 4), 42 mm units get odd IDs (1, 3, 5).
- Speed monitor compass calibration takes two full turns: 360 degrees about yaw with the barrel level, then 360 degrees about roll with the barrel vertical. Keep the angle error under 10 degrees in both.
- For bench work without a server, enable offline mode in the debug menu. It keeps the Chassis, Gimbal and Ammo-Booster outputs powered and survives a power cycle. Health, power, muzzle speed and barrel heat limits can also be set offline.
- Private match network: 2.4 GHz router only, at 192.168.1.1, WPA2, password 12345678, DHCP on. The server PC needs static IP 192.168.1.2 with its firewall off; client PCs use automatic addressing.
- Each video link unit must be activated once for its region in RoboMaster Tool 2, with internet access. China and other regions use mode 1, Japan uses mode 2, and the choice cannot be redone.
- Outside Japan only 6 video link channels are open for team testing, and red and blue IDs share them. To avoid interference run all red, all blue, or red 1-3 against blue 1-3, and bring up one link at a time.
- If the video link pairs but the client shows no picture, check that the receiver's network adapter on the PC has the IP address 192.168.42.105, and set it by hand if not.
- First power-up: input must not exceed 24 V, and boot takes about 20 s. A yellow light bar is normal until armor IDs are set; it should then turn red or blue. If it stays yellow, read the screen for the faulty module.
- The user UART (Rx, Tx, GND) sits on the power management module. It outputs match time, health and chassis power, and accepts custom data for the operator's screen. The protocol itself is in a separate document.
- Firmware updates go through RoboMaster Tool 2 with a Micro-USB cable to the main controller: open the serial port, download the firmware, then press upgrade. Modules with an update available show their version in red.

## Where to look

| Pages | Topic |
|---|---|
| 5-8 | Module list, mounting and wiring diagrams |
| 9 | Client and server software, hardware needs, download links |
| 10-12 | Configurable robot attributes; module counts for 1v1 and 3v3 |
| 13-15 | Screen icons, buttons, live data pages, robot ID and type |
| 16-17 | Armor and speed monitor IDs, compass calibration |
| 18-20 | Offline rule limits, WiFi, debug settings |
| 21-22 | Module versions, writing field IC cards, language and help |
| 23-25 | Video link activation by region |
| 25-28 | Video link channel table, pairing, interference advice |
| 28 | User serial port location and pinout |
| 29 | First power-up checklist |
| 29-31 | Firmware updates with RoboMaster Tool 2 |
| 32-33 | Server and client setup, local network |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
