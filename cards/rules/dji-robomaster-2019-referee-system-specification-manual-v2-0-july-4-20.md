# DJI RoboMaster 2019 Referee System Specification Manual V2.0 (July 4, 2019)

<!-- source: https://bbs.robomaster.com/article/4856 -->
<!-- section: rules/referee-system -->
<!-- about: Official 2019 manual for mounting and wiring referee system modules, with armor angles, power output limits, barrel rules and clearances. -->

Official DJI manual on how each referee system module had to be mounted and wired on 2019 season robots, and what inspection expected. It is old: modules, robot setups and limits changed in later seasons, so use it as background and check the current manual before designing.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201907/04/223109xc72fffzvx7zx0f6.attach/RM2019%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E8%A7%84%E8%8C%83%E6%89%8B%E5%86%8CV2.0%EF%BC%8820190704%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/article/4856) · 41 pages · DJI RoboMaster Organizing Committee · 2019

## Key points

- Module counts per robot: infantry carried 1 large and 4 small armor plates, hero 5 large, engineer 4 small, sentry 2 large, drone none. The hero had both a 17 mm and a 42 mm speed module; the engineer had neither.
- Power management module: 22-26 V input. Chassis and gimbal outputs allow 10 A continuous each (30 A peak for 500 ms), the shooter output 8 A (20 A peak for 500 ms), and all three together 20 A. The Mini PC output allows 6 A.
- Robots without a power limit could feed chassis or gimbal loads above 10 A straight from the battery, but only through a relay powered from the matching referee output, so the system could still cut power on death. Skipping this counted as cheating.
- The power module case reached about 70 degrees C after 30 minutes at 20 A. Do not mount it on 3D-printed parts or fix it with adhesive, leave airflow, and regulate voltage for sensitive loads such as the Mini PC.
- Side armor sits at 75 degrees, with each plate facing a chassis axis within 5 degrees. A 60 N upward push at the middle of the lower edge may change the plate angle by at most 2.5 degrees.
- Lower edge height of side armor: infantry 60-150 mm, hero 60-200 mm, engineer 60-400 mm (more only while climbing the resource island). Plates may not move faster than 0.5 m/s relative to the robot's center of mass.
- Infantry and hero side plates need 105 degrees of clear view at the lower edge and 145 degrees at the other edges. The manual advises bumpers so that a wall never touches the plates directly.
- Infantry and hero also needed a large top plate tilted 15 degrees. An added support rod is advised, because a loosely held plate can register a 17 mm hit as a 42 mm hit.
- Speed module: with the standard mount, barrels must be longer than 90 mm with walls of at least 1 mm, and not transparent or glowing. Keep steel barrels, fans and friction wheel motors out of a 70 mm diameter sphere around the logo, because the module contains a magnetometer.
- Two extra 17 mm mounts were allowed to improve accuracy: a self-made adapter block, or a short barrel reaching at most 23 mm into the module. For the short barrel, an outer diameter of about 21 mm (+0.05) limits spread.
- The positioning module should sit 200 mm or more from motors, video link and magnetic parts, never under 100 mm. Mounted wrongly, a robot that reboots mid-match may not rejoin within 20 s and loses its remaining HP.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Change log, V1.0 to V2.0 |
| 6-7 | Module list and count per robot type |
| 7-10 | Main control module: mounting and Wi-Fi clearance |
| 10-12 | Power management module: ports, current limits, heat |
| 13-15 | Light bar module |
| 15-19 | Armor plates: supports, mounting steps, top plate |
| 19-23 | Armor visibility angles, top plate cover limits, sentry armor |
| 23-26 | Armor alignment, rigidity test, height limits, bumpers |
| 26-29 | Speed modules: barrel limits and mounting |
| 29-31 | Two alternative 17 mm speed module mounts |
| 31-33 | Field interaction (RFID) module and cards |
| 33-35 | Video link transmitter and receiver |
| 35-37 | Positioning module |
| 38-39 | Geofence and match server connection |
| 40 | Drawing of the 17 mm adapter block |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
