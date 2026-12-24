# DJI RoboMaster Referee System User Manual V1.2 (2018)

<!-- source: https://bbs.robomaster.com/wiki/20204847/804679 -->
<!-- section: rules/referee-system -->
<!-- about: DJI's 2018 manual for installing, configuring, testing, updating and networking the RoboMaster referee system, now dated. -->

DJI's official user manual, dated March 2018, for setting up the referee system on robots, client PCs and a local match server. It is old: later seasons changed hardware, software and rules, so check menus, limits and links against the current manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/f01e0dd63965402eb960a06c6f62546d1756990133868/2018%20RM%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E7%94%A8%E6%88%B7%E6%89%8B%E5%86%8C%20v1.2%20%E5%8F%91%E5%B8%83%E7%89%88.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/804679) · 24 pages · DJI RoboMaster (organizer) · 2018

## Key points

- The robot side has a main control module, small and large armor plates, 17 mm and 42 mm speed modules, a field interaction (RFID) module, a video link and a positioning module. One robot supports 1 to 15 armor plates and at most one of each other optional module.
- Rated input is 12 V. The main module takes about 20 s to start. A yellow light bar means the self-check failed; it turns red or blue once all is well, and only then do the chassis and gimbal power outputs switch on.
- Armor plates need unique IDs before use. Choose Armor ID Reset, then tap the plates in order; numbering starts at 0. Duplicate or missing IDs count as an offline plate and keep robot power off. Confirm by counting the plates in the version menu.
- For bench testing, the Debug Option menu can ignore all modules or only the currently offline ones, so the chassis and gimbal get power without a full set of modules.
- The on-screen setup menu changes maximum HP, power limit, muzzle speed limits and barrel heat limits. The power example steps through 80, 120 and unlimited.
- The video link pairs automatically by robot ID (receiver ID set in RoboMaster Tools) or manually with pairing buttons at under 2 m. Output is HDMI at 1920x1080, 60 Hz; showing it in the client needs a user-supplied capture card.
- Only 7 video channels are open for practice, so more than 7 links at once will interfere. For scrimmages the manual suggests using IDs Red 1-3 and Blue 1-3.
- A UART user port on the main module outputs time left, HP and live chassis current and voltage, and can send custom data to the operator's screen. The protocol itself is not here; it is in the separate rules documents.
- Local network: a 2.4 GHz router at 192.168.1.1 with WPA2, password 12345678 and DHCP on. The server PC uses 192.168.1.2 and 192.168.0.8 with its firewall off; clients use static 192.168.0.100 to 200.
- Page 22 prints the server's second address as 192.198.0.8, while page 21 gives 192.168.0.8. The page 22 version looks like a typo, since clients sit on 192.168.0.x.
- Firmware updates go through RoboMaster Assistant and a serial adapter on the display's UART port at 921600 baud, with internet access. An adapter that is unstable at that speed can make updates slow or fail.
- Without a network, robots can still fight, but HP shows only on the light bars and the winner is not decided automatically. Sample module lists are given for 1v1 and 3v3 practice matches.

## Where to look

| Pages | Topic |
|---|---|
| 4-6 | Modules and how they mount and connect on a robot |
| 7 | Client and server hardware and software |
| 7-8 | Module counts and configurable robot attributes |
| 8-10 | Example 1v1 and 3v3 setups with module lists |
| 10-12 | Display, buttons and live data pages |
| 12-13 | Debug options and limit settings |
| 14 | Robot ID, type and WiFi connection |
| 15 | Self-check and armor plate ID setup |
| 15-18 | Video link pairing and channel limits |
| 18 | User UART port wiring |
| 19-20 | Firmware updates |
| 20-21 | Server and client software setup |
| 21-22 | Robot function check after installation |
| 22-23 | Building the local network |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
