# DJI RoboMaster 2018 Referee System Specification Manual V1.4 (April 2018)

<!-- source: https://bbs.robomaster.com/article/3950 -->
<!-- section: rules/referee-system -->
<!-- about: Official 2018 manual for the referee system: module mounting dimensions, armor and barrel limits, power penalties, and the serial protocol with CRC code. -->

DJI's official manual for mounting, configuring and reading data from the referee system in the 2018 season. It is old: later seasons changed the hardware, limits and serial protocol, so use it for history or for decoding 2018-era code, not for a current build.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201804/18/145123va3hne334ezmmwad.attach/RoboMaster%202018%20%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E8%A7%84%E8%8C%83%E6%89%8B%E5%86%8CV1.4%EF%BC%882018.4.17%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/article/3950) · 40 pages · DJI RoboMaster Organizing Committee · 2018

## Key points

- Module sets differ by robot: infantry and engineer carry 4 small armor plates, hero 4 large, sentry 2 large, drone none. The hero has both a 17 mm and a 42 mm speed module; the engineer has none. The drone uses a separate B version of the main controller.
- Armor plates need a clear 145° field, and the struck face must sit at 75° to the horizontal plane. The four plates point along the robot's +X, -X, +Y and -Y axes within 5°, and may sit up to 50 mm off the geometric center.
- Height of the lower armor edge above ground: infantry 60-150 mm, engineer 50-400 mm, hero above 400 mm. Plates on one robot may differ in height by at most 100 mm (engineer) or 50 mm (hero).
- Robots that change shape may not move armor quickly back and forth relative to the center of mass; short moves are capped at 0.5 m/s. Homemade guards may not touch the official armor modules.
- Barrels must be longer than 90 mm, with walls of at least 1 mm and no transparent material. Outer diameter at the speed module is 21 mm for 17 mm barrels and 48.5 mm for 42 mm barrels, both ±0.03 mm. Do not cover the optical sensors.
- Keep the positioning module at least 10 cm, preferably 20 cm, from motors, the video link and magnets, ideally at the robot's highest point. A bad mount can cause power cuts mid-match; if no valid position returns within 15 s, final HP counts as 0.
- Chassis power limits: infantry 80 W, hero 120 W, others unlimited. Power is checked at 10 Hz against a 60 J buffer. Once it is empty, overshoot up to 10%, 10-20% or above 20% costs 10%, 20% or 40% of max HP, scaled by 0.1 per check.
- Worked example: an infantry drawing 140 W empties the 60 J buffer in 1 s, then loses 60 HP every 100 ms (based on 1500 max HP).
- Armor IDs are set by hitting the plates in order after an ID reset in the menu: +X is 0, -Y is 1, -X is 2, +Y is 3. A wrong ID reads as an offline module. Each offline key module costs 7 HP per check, at 2 checks per second.
- Serial output is UART at 115200 baud, 8N1. Frames have a 5-byte header (start byte 0xA5, length, sequence, CRC8), a 2-byte command ID, data and a CRC16. Power and heat data and robot position arrive at 50 Hz.
- Teams can send 3 floats and 1 byte to the operator screen with command 0x0100, at up to 10 Hz. The low 6 bits of the byte appear as six indicator lights.
- Offline mode still tracks hits, chassis power, barrel heat and muzzle speed without a server, so it suits practice. Module checks can be masked for testing, but inspection installs match firmware that cannot be masked.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Change log, V1.0 to V1.4 |
| 4 | Module list for each robot type |
| 4-8 | Main controller mounting, versions A and B |
| 9-15 | Armor plate mounting, heights and angles |
| 16-18 | Speed modules and barrel dimensions |
| 18-19 | Field interaction (RFID) module |
| 20-21 | Video link transmitter and receiver |
| 21-22 | Positioning module mounting |
| 22-23 | Armor ID setup |
| 23-24 | Chassis power limits and HP penalty logic |
| 24-25 | Module self-check and offline penalties |
| 26 | Light bar status table, 20 s pre-match check |
| 27-28 | Match data port and geofence |
| 29 | Offline and online modes |
| 30-35 | Serial protocol: frames, command IDs, structs |
| 35-39 | CRC8 and CRC16 example code, UART settings |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
