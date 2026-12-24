# DJI RoboMaster Referee System User Manual V1.5 (January 2026)

<!-- source: https://bbs.robomaster.com/wiki/20204847/804679 -->
<!-- section: rules/referee-system -->
<!-- about: Official DJI manual for setting up the referee system: modules, server and client, armor IDs, calibration, video link channels and first power-up checks. -->

DJI's official user manual for the RoboMaster referee system: the modules mounted on the robot, the server and client software, and setup through the main controller menu. V1.5 is dated 2026.1 in its change log; it drops the VT02/VT12 video link and adds VT03/VT13.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/6c0a36c501f04e2993974c1921fae0181770390320781/RoboMaster%20%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E7%94%A8%E6%88%B7%E6%89%8B%E5%86%8CV1.5.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/804679) · 29 pages · DJI RoboMaster (organizer) · 2026

## Key points

- Modules covered: main controller MC02, power management PM02, light bar LI01, armor AM02/AM03 (small) and AM12/AM13 (large), speed monitors SM01 (17 mm) and SM11 (42 mm), field interaction FI02, video link VT03/VT13, positioning UW01.
- Server PC: set its IP to 192.168.1.2 and turn off the firewall before starting RoboMaster Engine. Client PCs join the same LAN with automatic IP. Without a LAN you still get first-person video, but no health display in the client and no automatic win decision.
- Bench testing: enable offline mode in the debug menu so the Chassis, Gimbal and Ammo-Booster outputs of the power management module are powered without a server. The setting survives a power cycle.
- Armor IDs: choose the armor ID reset, then hit the plates in the order you want. The first becomes 0 and the rest count up. Duplicate or unset IDs show up as offline armor modules, so compare the plate count on the version page.
- Speed monitor IDs: after the reset, poke an opaque object into the front of each barrel to trip the infrared sensor. 17 mm units get even IDs from 0, 42 mm units get odd IDs from 1.
- Speed monitor compass: turn 360 degrees about yaw with the barrel level, then 360 degrees about roll with it pointing straight up or down, each within 10 degrees. The positioning module needs only the level yaw turn; its SYS light blinks green at 2 Hz on success, 1 Hz on failure.
- Video link: automatic channel is the recommended default. If several units interfere, give each its own fixed channel (the menu example shows 18 to 21). Sync mode, used with a sync post, also reduces interference. Channel selection is not supported in Japan.
- First power-up: input must not exceed 24 V, and the main controller takes about 20 s to boot. A yellow light bar is normal until armor IDs are set; it should then turn red or blue. If it stays yellow, read the fault on the OLED screen and check that module's wiring.
- User serial port: a UART on the power management module (Rx, Tx, GND) outputs data such as time left and robot health, and accepts custom data to draw on the operator's screen. The protocol itself is in a separate document.
- Remote control driver: the client supports only the DT7/DR16 set as a separate remote, and its driver installs only if the PC date is set to 1 January 2019 or earlier.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Warnings and version history |
| 5-7 | Modules and what each one does |
| 8 | Module wiring diagram |
| 8-9 | Server and client software |
| 10-11 | Server, client and driver setup; robot attributes |
| 12-13 | Module counts for 1v1 and 3v3 practice matches |
| 14-16 | Main controller screen, buttons, robot ID and type |
| 17-19 | Armor and speed monitor IDs, compass calibration, video pairing |
| 19-21 | Offline rule limits and WiFi |
| 21-22 | Debug menu, offline mode, writing IC cards |
| 23-24 | Version check, language, help, self-check |
| 24-26 | Video link automatic and fixed channels |
| 27 | User UART pinout and first power-up checklist |
| 28 | RoboMaster Tool 2: firmware and VT13 calibration |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
