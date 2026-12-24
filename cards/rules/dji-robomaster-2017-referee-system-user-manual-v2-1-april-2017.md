# DJI RoboMaster 2017 Referee System User Manual V2.1 (April 2017)

<!-- source: https://bbs.robomaster.com/article/3161 -->
<!-- section: rules/referee-system -->
<!-- about: Official 2017 referee system manual covering module mounting, wiring, setup menus, power penalties, practice server setup and the serial protocol; outdated for current seasons. -->

DJI's official manual for the RM2017 referee system: module mounting, wiring, setup menus, PC server and client software, and the serial protocol. It is old: later seasons changed the hardware, rules and protocol, so use it for history or for running 2017-era modules only.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201704/28/111250vju60wwgv2wejsr2.attach/RoboMasters%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E7%94%A8%E6%88%B7%E6%89%8B%E5%86%8CV2.1.pdf) · [Forum post](https://bbs.robomaster.com/article/3161) · 54 pages · DJI RoboMaster Organizing Committee · 2017

## Key points

- The robot side has a main controller with light bar, armor plates, muzzle speed modules (17 mm and 42 mm), an RFID field interaction module, video link, positioning module and battery rack. It runs without a server, so two robots can spar on their own.
- Wiring: the Mini PC output is limited to 8 A and the battery rack to 20 A. Actuators above 10 A may run straight from the battery through a relay, but the relay must be powered from referee port 8. Everything on ports 7 and 8 must lose power when the robot dies; otherwise it counts as cheating.
- Side armor sits with its normal 75 degrees from vertical, within 5 degrees of the chassis axes, with a 145 degree unobstructed view. Lower edge height: 50-100 mm for infantry and engineer, above 400 mm for hero, 400-550 mm for base.
- Muzzle speed comes from the time a projectile takes to pass two photogates; fire rate comes from the interval between shots. Barrels must not be transparent or block the sensors, and a 17 mm barrel must be longer than 90 mm.
- Chassis power limits are 80 W for infantry and base and 120 W for engineer, checked at 50 Hz with a 60 J buffer. Once the buffer is empty, the penalty rate is 10, 20 or 40% of total HP, multiplied by 0.02 s per check. Example: 140 W on infantry drains it in 1 s, then costs 12 HP per check.
- Self-check runs at 2 Hz. Each offline important module (armor, muzzle speed, main controller, WiFi) costs 7 HP per check. Offline RFID, video link or positioning modules only trigger a yellow warning light.
- Armor IDs are set by entering ID mode and hitting the plates in order: +X, -Y, -X, +Y, then the two top plates on a base robot. A wrong ID reads as an offline plate and costs HP during a match.
- Practice network: 2.4 GHz WPA2 router at 192.168.1.1 with DHCP on, server PC fixed at 192.168.1.2 with its firewall off. The robot scans and joins from its OLED menu. The power, shooter and armor penalties can be switched off for testing, but are forced on in matches.
- Mount the positioning module at the highest point, ideally 20 cm or more (never under 10 cm) from motors, magnets and the video link. Calibrate by turning the robot two full circles, and repeat after layout or wiring changes. x,y position only works where base stations are installed.
- Serial protocol: 115200 baud, 8N1, frames start with 0xA5, CRC8 on the header and CRC16 on the frame. Commands cover match state (50 Hz), HP changes, shots, and three custom floats sent to the operator screen (200 Hz at most). C code for both CRCs is included.

## Where to look

| Pages | Topic |
|---|---|
| 4-6 | Parts list, quantities per robot, system overview |
| 7-10 | Main controller: mounting, ports, light codes |
| 10-16 | Armor plates: dimensions, mounting rules, light codes |
| 16-19 | Muzzle speed modules and barrel dimensions |
| 19-20 | RFID field interaction module |
| 20-22 | Video link transmitter and receiver |
| 22-24 | Positioning module |
| 24-25 | Battery rack |
| 25-30 | OLED menus, debug options, self-check |
| 31-33 | WiFi setup and armor ID setup |
| 34 | Chassis power limit and penalty logic |
| 35-36 | Geofence and 20 s pre-match check |
| 36-39 | Video channels, UART port, firmware upgrade |
| 39-43 | Server and client software |
| 44-45 | Post-install checklist and full network setup |
| 46-53 | Serial protocol and CRC code |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
