# DJI RoboMaster Referee System FAQ V2.2 (April 2025): faults, fixes and light codes

<!-- source: https://bbs.robomaster.com/wiki/20204847/804681 -->
<!-- section: rules/referee-system -->
<!-- about: Official DJI FAQ (V2.2, April 2025) on diagnosing and fixing referee system module faults, with a light code reference. -->

DJI's official troubleshooting FAQ for referee system modules, V2.2 dated 18 April 2025, for the 2025 season. It lists symptoms, causes and fixes per module and adds the VT03/VT13 video link. It supplements the rules and module manuals, so check newer versions for later seasons.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/324cfb74aadc4062a35acce245ab81c51757059758999/RoboMaster%20%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%20FAQ%20V2.2%EF%BC%8820250418%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/804681) · 19 pages · DJI RoboMaster (organizer) · 2025

## Key points

- Armor lights: alternating red/blue means pressure on the plate at power-up or a broken sensor. Slow purple (about 1 Hz) means no link to the main controller module. Fast purple (5 Hz) means a CAN short. Dark strip with a fast red LED inside means corrupt firmware.
- Never upgrade two armor or two speed modules that share an ID; both can stop responding. To recover, unplug all modules of that type, click upgrade in RMTool, plug one in at once, let it finish, repeat for the next, then reset the IDs.
- Slow 42 mm hits can register as 17 mm. Near the lower valid speed limit, recognition is only stated as above 95% for 42 mm and above 99% for 17 mm, so aim for impact speeds in the middle or upper part of the valid range.
- Erratic muzzle speed readings from a steady shooter point to dust on the sensor, a loose speed module or a missing sensor filter (factory repair). Missed shots usually mean two projectiles passed too close together.
- Power management module: if readings near the power limit are off by more than 5% against a power meter or electronic load, calibration data may be lost; return or swap it. A fast red SYS light (5 Hz) with the module offline calls for a firmware reflash by USB-TTL on the Reserve port.
- VT02/VT12 video link: only 6 practice channels exist (9 in Japan) and red and blue share them, so some robot pairs clash. Follow the FAQ's channel table, and turn off nearby 5372-5842 MHz sources such as Wi-Fi channels 149-165 and 5.8 GHz remotes.
- VT02/VT12 with a green or yellow status light but no picture: check that the receiver's virtual network adapter is set to 192.168.42.105, turn off the firewall, then restart the receiver. For mosaic or lag on a weak PC, choose 30 fps.
- Moving to VT03/VT13: the serial baud rate becomes 921600, and referee protocol and remote control data share one serial port, so parsers must change. No activation is needed. Outside Japan it picks its own frequency; run at most 8 pairs at once.
- The VT03/VT13 manual V1.0 and the 2025 build specification V1.2.0 omit the position of the two rear mounting holes, and front and rear spacing differ. Use the drawing in this FAQ or the STEP file.
- The field interaction module should detect beyond 10 cm. If range drops once mounted, keep high-current wires, supercapacitors, power modules and CAN lines away from above and below it, and do not surround it with conductive material.
- The supercapacitor management module only monitors and cannot cut power, so a supply failure is the team's own circuit fault. If the positioning module shows yaw 0, calibrate it: turn it flat through two full turns until the green SYS light goes from 0.5 to 1 Hz. Its red light blinks only near venue base stations.
- If a robot steadily loses health once a match starts, an important module is missing or has a wrong ID. If hits do no damage and the light bar is not fully lit, the system is in online mode without a server; connect one or select offline mode.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Revision history |
| 4-5 | Main controller and power management module faults |
| 5-7 | Armor module lights, 42 mm misdetection, upgrade recovery |
| 7-9 | Speed module faults and heat calculation differences |
| 9-12 | VT02/VT12 video link: channel table, interference, no picture |
| 12-14 | VT03/VT13 video link: baud rate, antenna, mounting holes |
| 14 | Field interaction module range loss |
| 15 | Supercapacitor management module |
| 15-16 | Positioning module calibration and antenna faults |
| 16 | Server login, offline mode, steady health loss |
| 17-18 | Light code reference for all modules |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
