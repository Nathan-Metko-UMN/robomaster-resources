# DJI RoboMaster 2020 Referee System User Manual V1.2 (February 2020)

<!-- source: https://bbs.robomaster.com/wiki/20204847/804679 -->
<!-- section: rules/referee-system -->
<!-- about: Official 2020 manual for installing, configuring, testing and networking the RoboMaster referee system, including video link setup. -->

Official DJI manual for setting up and testing the 2020 referee system: robot modules, menus, video link, server and client software. It is old: later seasons changed modules, software and rules, so use it mainly for 2020-era hardware (MC02, PM02, VT02/VT12).

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/d65ea3fe25fc474bb69e77afc014bd231756990384576/RM2020%20%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E7%94%A8%E6%88%B7%E6%89%8B%E5%86%8CV1.2.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/804679) · 33 pages · RoboMaster Organizing Committee (DJI) · 2020

## Key points

- Modules covered: MC02 main controller, PM02 power management module, LI01 light bar, AM02 small and AM12 large armor plates, SM01 (17 mm) and SM11 (42 mm) speed monitors, FI02 field interaction module, VT02/VT12 video link, UW01 positioning module.
- Armor IDs: choose Armor ID Reset, then strike the plates in the order you want. The first becomes 0 and the rest count up. Duplicate or unset IDs show up as offline armor in the self-check.
- Speed monitor IDs: after a reset, poke an opaque object into each muzzle to trip the front infrared sensor. 17 mm units get even IDs from 0, 42 mm units get odd IDs from 1.
- Speed monitor compass calibration takes two full turns: 360 degrees in yaw with the muzzle level, then 360 degrees in roll with it pointing straight up or down. Keep tilt error under 10 degrees.
- For bench work without a server, enable Offline Mode in Debug Option so PM02 powers its Chassis, Gimbal and Ammo-Booster outputs. This setting survives power-off; Module Detection, light control and Bullet Test settings do not.
- First power-up: input must not exceed 24 V, and boot takes about 20 s. A yellow light is normal at first because armor IDs are unset and no server is connected; it should turn red or blue once all modules are working.
- Local match network: 2.4 GHz router only, at 192.168.1.1 with WPA2, DHCP and password 12345678. The server PC needs static IP 192.168.1.2 with its firewall off; client PCs use automatic IP.
- The VT02 transmitter and VT12 receiver each need region activation in RoboMaster Tool 2 with internet access. It cannot be redone, so check the region first: Japan is mode 2, everywhere else is mode 1.
- Outside Japan there are only 6 video channels, and red and blue robots share them. Practice with one color only, or Red 1-3 against Blue 1-3. Bring links up one at a time to avoid interference.
- If the video link connects but shows no picture, check that the receiver's network adapter on the PC is set to 192.168.42.105, and set it by hand if not.
- The user UART on the power management module outputs data such as time left, robot HP and chassis power, and accepts custom data for the operator's screen. The protocol itself is in a separate DJI GitHub repository.

## Where to look

| Pages | Topic |
|---|---|
| 5-8 | Module list, mounting positions and wiring diagram |
| 9 | Client and server overview, required software |
| 10-12 | Robot attributes, module counts for 1v1 and 3v3 setups |
| 13-15 | Main controller screen, buttons, robot ID and type |
| 16-17 | Armor and speed monitor IDs, compass calibration |
| 18 | Setting HP, power, speed and heat limits offline |
| 19-20 | WiFi setup and module version check |
| 21 | Debug options and self-check |
| 21-23 | Video link activation |
| 23-27 | Video link channels, pairing and interference limits |
| 27 | User UART port and pin order |
| 27-28 | First power-up checklist |
| 28-30 | Firmware updates with RoboMaster Tool 2 |
| 31-32 | Server, client and local network setup |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
