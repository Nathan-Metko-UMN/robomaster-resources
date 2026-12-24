# DJI RoboMaster Referee System FAQ V2.4 (30 January 2026)

<!-- source: https://bbs.robomaster.com/wiki/20204847/804681 -->
<!-- section: rules/referee-system -->
<!-- about: Official DJI fault-finding guide for referee system modules: light codes, causes and fixes for armor, speed, video link, power and positioning modules. -->

DJI's official troubleshooting guide for the referee system, organized by module as symptom, cause and fix. V2.4 is for the 2026 season; it drops the older VT02 video link and adds new fault cases. It supplements the rules, build specs and module manuals.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7deca47509424d1883b8f9128def26c61770016778723/RoboMaster%20%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%20FAQ%20V2.4%EF%BC%8820260130%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/804681) · 16 pages · DJI RoboMaster (organizer) · 2026

## Key points

- Armor plate lights: alternating red/blue means it was squeezed at power-on (unload it, repower) or a sensor is broken (replace it). Slow purple at 1 Hz means no link to the main controller. Fast purple at 5 Hz means CAN_H and CAN_L are shorted together or to ground.
- Never upgrade several armor plates or speed modules that share an ID: the firmware breaks and they go offline. To recover, unplug them all, click upgrade in RMTool, immediately plug in one module, wait, repeat for the next, then reset the IDs.
- A slow 42 mm hit can register as 17 mm. Near the minimum valid speed, detection is above 99% for small projectiles and above 95% for large ones, so aim for the middle or upper part of the valid impact speed range.
- Armor plates have 4 sensors and speed modules have 2. If one fails in a match, the module keeps working slightly less accurately and only shows the red/blue fault light after the match ends, so check modules after every match.
- Erratic muzzle speed from a steady shooter can come from the speed module: dust on the sensors, loose mounting, or a fallen filter (check with an endoscope; needs factory repair). If the module skips a projectile or gives no speed, two projectiles passed too close together: clean them and limit the fire rate.
- Moving from VT02/VT12 to VT03/VT13 video link: set the serial baud rate to 921600. The serial protocol and remote control data now share one port. No activation is needed.
- Video link stutter: run no more than 8 pairs at once, clear other radios from 5732-5829 MHz (regions outside Japan), or assign fixed channels by hand. A slow operator PC also drops frames. Pull the receiver's top bracket fully out, since the antennas are in its ends.
- Receiver USB plugged in without the operator client or DA2 open makes serial data on the robot side stutter. Open one of them or unplug the USB. If the client shows no picture and its link indicators are off, install the video link driver.
- The 2025 drawings (VT03/VT13 manual V1.0 and build specs V2.0.0) omit the position of the two rear mounting holes, and front and rear spacing differ. Use the FAQ drawing or the STEP file.
- If the field interaction module's range drops from over 10 cm once mounted, keep high-current wires, supercapacitors, power boards and CAN lines away from above and below it, and do not surround it with large conductors.
- Power management module readings off by more than ±5% near the limit suggest lost calibration; compare with a power meter or electronic load, then return or swap it. The supercapacitor management module only monitors and cannot cut power.
- Only modules loaned by DJI for the current season are allowed in official matches, judged by serial number. To check, log the robot into a server running the season's latest event engine, run the SN query in the referee client, and look for an SN error in the fault list.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Version history |
| 4 | Main controller faults |
| 4-5 | Power management module |
| 5-7 | Armor plate faults, upgrades and IDs |
| 7-9 | Speed module faults |
| 9-12 | VT03/VT13 video link |
| 12 | Field interaction module |
| 12-13 | Supercapacitor management module |
| 13 | Positioning module calibration and faults |
| 13-14 | Server login, HP loss, serial number check |
| 15 | Light effect table for all states |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
