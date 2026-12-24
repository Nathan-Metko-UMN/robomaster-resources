# RM2019 Referee System FAQ v1.6: module faults, causes and fixes

<!-- source: https://bbs.robomaster.com/article/6065 -->
<!-- section: rules/referee-system -->
<!-- about: 2019 referee system troubleshooting guide: light codes, error codes and fixes for armor, power, speed sensor, video link, RFID and network faults. -->

Troubleshooting guide for the 2019 season referee system, version 1.6, dated 2019-05-09. It lists symptoms, causes and fixes for each module, the local network, server and client. It is old: check later seasons' manuals for hardware, firmware and rules before relying on it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201907/19/205444xrr8oro4rsi8orcr.attach/2019%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9FFAQ_v1.6.pdf) · [Forum post](https://bbs.robomaster.com/article/6065) · 20 pages · 2019

## Key points

- Armor plates: alternating red and blue lights mean a damaged sensor, or pressure on the plate at power-up. Remove the load and power-cycle before replacing it. The sensor is rated for a golf ball hit at 16.5 m/s, so add bumpers.
- Give each armor plate its own ID (0 to 4 for a five-plate infantry). Updating firmware while plates share an ID can corrupt them. To recover, connect one plate at a time and update again.
- Error codes on the main controller: 80-83 armor, 96-98 overload on the chassis, gimbal and ammo-booster outputs, 99-101 self-check faults on the same outputs, 112 speed sensor, 160-163 video link not connected.
- Power readings should be within 5%: about 4 W at an 80 W load, or 1 W at 20 W. Below 10 W, errors are normal. Check with a power meter before inspection, because a bad reading is not grounds for a match appeal.
- Power the chassis and gimbal from separate outputs to avoid tripping overload protection. Sharing ground between the chassis and other outputs to dodge power measurement is treated as cheating. Drone propulsion may bypass the module.
- Wrong muzzle speed readings usually come from projectile dust on the sensors or a loose mount. Power off, wipe with alcohol and tighten. Shots that give no speed reading were too close together. Keep parts that attract a magnet 70 mm away.
- Video link VT02/VT12: activate both ends, set the same robot role on each, and use main controller firmware above v5.0.1.11. If there is a data rate but no picture, set the virtual network adapter to 192.168.42.105 and turn off the firewall.
- RFID range that drops from over 10 cm to under 5 cm once mounted points to interference from motors, high-current wires or CAN lines. Reroute the wiring. Under 5 cm before mounting means a bad antenna, so replace the module.
- Practice network: 2.4 GHz access point, DHCP on, password 12345678, server at 192.168.1.2. The FAQ lists client addresses as 192.168.0.100-200, a different subnet, so check the user manual. A home access point held only about 6 robots steadily in informal tests.
- For testing with modules missing, edit RobotModuleConfig.csv in the server's config/Standard folder and restart the server. This stops the constant health loss for offline modules.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Armor plate faults |
| 2-3 | Error codes and main controller |
| 3-5 | Power management module |
| 5-6 | Speed sensor module |
| 6-8 | Video link VT01/VT11 |
| 8-11 | Video link VT02/VT12 |
| 11-12 | RFID and positioning modules |
| 12-15 | Local network setup and connection faults |
| 15 | Server config and missing modules |
| 15-16 | Client, remote control and user data port |
| 16-18 | Light effects and their priority |
| 19-20 | Module fault light codes |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
