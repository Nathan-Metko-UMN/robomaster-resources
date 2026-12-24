# DJI RoboMaster Referee System FAQ V2.3 (15 July 2025): faults, fixes and light codes

<!-- source: https://bbs.robomaster.com/wiki/20204847/804681 -->
<!-- section: rules/referee-system -->
<!-- about: Official DJI FAQ (V2.3, July 2025) for diagnosing referee system faults by module, with light codes, firmware recovery steps and video link fixes. -->

DJI's official troubleshooting guide for referee system modules, 2025 season. It lists symptoms, causes and fixes for each module, plus a light-code appendix. It only supplements the rules, build specs and module manuals, so check for a newer version in later seasons.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/cdcdbf17b19547d28c046648b8af458c1757059801104/RoboMaster%20%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%20FAQ%20V2.3%EF%BC%8820250715%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/804681) · 21 pages · DJI RoboMaster (organizer) · 2025

## Key points

- Armor plate lights: alternating red/blue means it was pressed during power-up or a sensor is broken; no bar light plus a 5 Hz red indicator means bad firmware; slow purple (1 Hz) means no link to the main controller; fast purple (5 Hz) means a CAN short.
- Never upgrade several armor plates or speed modules that share an ID: the firmware breaks and they go offline. To recover, unplug all of them, click upgrade in RMTool, plug one in at once, wait, repeat for the next, then reset the IDs. In normal use, clashing armor plate IDs now renumber themselves.
- Slow 42 mm hits can register as 17 mm. Near the minimum valid speed, detection is above 99% for small projectiles and above 95% for large ones, so aim for the middle or upper part of the valid speed range.
- Armor plates have 4 sensors and speed modules have 2. If one fails mid-match, the module keeps working with slightly lower accuracy and only flashes red/blue after the match ends.
- Erratic muzzle speed readings from a steady shooter: clean dust off the sensors, tighten the module, and check for a fallen sensor filter with an endoscope (factory repair). If the module fails to count some projectiles, they are passing through too close together.
- VT03/VT13 video link: no activation needed. The serial baud rate is now 921600, and referee protocol and remote control data share one port, so parsers written for VT02/VT12 must change.
- VT03/VT13 picks its own frequency outside Japan; run no more than 8 pairs at once. Pull the receiver's top bracket fully out, because the antennas are in its black ends.
- VT03 mounting: the front and rear hole spacing differ, and the V1.0 module manual and V2.0.0 build spec drawings omit the rear hole positions. Use the FAQ drawing or the STEP file.
- VT03/VT13 serial data stutters if the receiver's USB is plugged in without the operator client or DA2 open. Open one of them or unplug USB. If the light flashes purple at 5 Hz after power-up, power-cycle the module.
- VT02/VT12 has 6 shared channels (9 in Japan), so match robot IDs to the channel table. For stutter, check cooling and 5372-5842 MHz interference. For no picture, check that the receiver's network adapter is at 192.168.42.105.
- Power management module: if measured power is off by more than ±5% near the limit, calibration may be lost; verify with a power meter or electronic load, then return it or swap it at inspection. A 5 Hz red sys light means reflashing through a USB-to-TTL adapter.
- Bench testing: if armor hits cause no damage, the system is in online mode without a server; switch to offline mode. Steady health loss in a match means an important module is missing or has a wrong ID.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Change log |
| 4 | Main controller alerts |
| 4-5 | Power management module |
| 5-7 | Armor plates |
| 7-10 | Speed modules |
| 10-13 | Video link VT02/VT12, channel table |
| 13-15 | Video link VT03/VT13, mounting hole drawing |
| 16 | Field interaction module, supercapacitor management module |
| 16-17 | Positioning module calibration and faults |
| 17-18 | Server login, offline mode, unexplained health loss |
| 19-20 | Appendix: light codes by state |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
