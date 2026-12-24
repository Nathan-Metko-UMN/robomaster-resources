# DJI RoboMaster Referee System User Manual V1.4 (February 2025)

<!-- source: https://bbs.robomaster.com/wiki/20204847/804679 -->
<!-- section: rules/referee-system -->
<!-- about: Official DJI manual for setting up, calibrating, testing and updating the RoboMaster referee system, including local matches and video link channels. -->

DJI's official user manual for the RoboMaster referee system: the modules on the robot, the server and client software, and setup, calibration and firmware updates. V1.4 matches the firmware of early 2025; channel tables and module lists may change, so check current notices.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/f34261c0ebe04ed98d43e36bae1fa9261770390037796/RoboMaster%20%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E7%94%A8%E6%88%B7%E6%89%8B%E5%86%8CV1.4.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/804679) · 33 pages · DJI RoboMaster (official) · 2025

## Key points

- Local matches: a team can run its own 1v1 or 3v3. With a LAN and RoboMaster Server, health is shared and the winner is judged automatically. Without a server you read health from the light bars. Only the RMUC version of the server supports a base.
- Network: the server PC must use IP 192.168.1.2 with the firewall off. Client PCs sit on the same LAN with automatic IP. The client supports only the DT7 and DR16 remote control set.
- Armor plate IDs: choose the ID reset in the module menu, then hit the plates one by one; IDs count up from 0 in hit order. Duplicate or unset IDs show up as offline plates in the self-check.
- Speed module IDs: after a reset, push an opaque object into each muzzle in turn. 17 mm modules get even IDs from 0, 42 mm modules get odd IDs from 1.
- Speed module compass: turn 360 degrees about yaw with the muzzle level, then 360 degrees about roll with it pointing straight up or down, each within 10 degrees. The positioning module needs only the level yaw turn; a fast green blink (2 Hz) means success, slow (1 Hz) means failure.
- Bench testing: offline mode makes the power management module feed its chassis, gimbal and ammo-booster outputs without a server, and it survives a power cycle. While offline you can also set health, power limit (including unlimited), muzzle speed and barrel heat limits.
- Video link activation: the VT02 transmitter and VT12 receiver must each be activated once in RoboMaster Tool 2 with internet access. Check the region first, since it cannot be redone: mode 1 is China and other regions, mode 2 is Japan.
- Video link channels: outside Japan there are only 6 practice channels, tied to robot ID, and red and blue IDs share them. Run all red, all blue, or red 1-3 against blue 1-3, and bring links up one at a time to avoid interference.
- No picture after the video link connects: check that the receiver's network adapter on the PC has IP 192.168.42.105, and set it by hand if not.
- First power-up: input must not exceed 24 V, and startup takes about 20 s. A yellow light is normal until armor IDs are set; it should then turn red or blue. Next, hit each plate, fire projectiles and test the field interaction card.
- User data: a UART port on the power management module outputs remaining match time, health, chassis power and more, and lets you send custom data to the operator's screen. The protocol is in a separate document.
- Firmware updates: connect a PC to the main control module by Micro-USB, open the serial port in RoboMaster Tool 2, download the firmware, then update. A checkbox updates every connected module that needs it.

## Where to look

| Pages | Topic |
|---|---|
| 5-8 | Modules on the robot, model numbers, placement and connection diagrams |
| 9-10 | Server and client software, PC setup, drivers |
| 11-13 | Module counts per robot, configurable attributes, 1v1 and 3v3 kit lists |
| 14-16 | Screen, buttons, live data pages, robot ID and type |
| 17-19 | Armor and speed module IDs, compass calibration, rule limits |
| 20-21 | WiFi setup, offline mode and other debug settings |
| 22-23 | Version check, writing field interaction cards, language, help menu |
| 24-26 | Video link activation for transmitter and receiver |
| 26-29 | Video link channel tables, pairing, troubleshooting, interference |
| 29 | UART user port location and pins |
| 30 | First power-up checklist |
| 30-32 | Firmware updates with RoboMaster Tool 2 |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
