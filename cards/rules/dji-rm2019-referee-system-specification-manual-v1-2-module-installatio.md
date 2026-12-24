# DJI RM2019 Referee System Specification Manual V1.2 (module installation rules)

<!-- source: https://bbs.robomaster.com/article/4856 -->
<!-- section: rules/referee-system -->
<!-- about: Official 2019 manual for installing referee system modules, with power limits, armor mounting rules, barrel limits and positioning module placement. -->

DJI's official manual for mounting and wiring the referee system modules on 2019 season robots, V1.2 of April 2019. It is old: later seasons changed modules, limits and robot types, so check any number against the current manual before designing.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/25/104103wchzx481f0fu744a.attach/RM2019%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E8%A7%84%E8%8C%83%E6%89%8B%E5%86%8CV1.2.pdf) · [Forum post](https://bbs.robomaster.com/article/4856) · 38 pages · DJI RoboMaster Organizing Committee · 2019

## Key points

- Power management module: 22-26 V input. Chassis and gimbal outputs carry 10 A continuous each (30 A peak for 500 ms), the shooter output 8 A (20 A peak for 500 ms), all three together 20 A, and the Mini PC output 6 A.
- Overloading one output trips protection and shuts it off. Output voltage also moves with load swings, so DJI advises regulating the supply to sensitive loads such as a Mini PC.
- At 20 A for 30 minutes the power module case reached about 70 degrees. Do not mount it on 3D-printed parts or fix it with adhesive, and do not fully enclose it.
- Robots without a power limit that draw over 10 A for chassis or gimbal may feed it straight from the battery through a relay. The relay must be powered from the matching referee output so a dead robot loses power; otherwise it counts as cheating.
- Side armor lower edge height above ground: infantry 60-150 mm, hero 60-200 mm, engineer 60-400 mm. On hero and engineer, any two plates may differ by at most 100 mm.
- Side armor must be rigid: a 60 N upward force at the middle of the lower edge may change the plate angle by no more than 2.5 degrees. Plate directions must match the robot's X and Y axes within 5 degrees.
- Infantry and hero side armor needs a clear 105 degrees at the lower edge and 145 degrees at the other edges. DJI suggests bumpers so that the plates do not touch a wall first.
- Infantry and hero also carry a large top plate tilted 15 degrees. DJI suggests an extra support rod to the chassis, because a stiffer mount makes it less likely that a 17 mm hit is read as 42 mm.
- Barrels must be longer than 90 mm, with no transparent or glowing material, and must not block the photoelectric sensors. Keep large magnetic parts, such as steel barrels and friction wheel motors, out of a 70 mm diameter sphere around the speed module logo.
- V1.2 adds two 17 mm speed module mounts besides the long barrel: a team-made adapter block and a short barrel. The short barrel may enter the module by at most 23 mm, with about 21 mm outer diameter suggested; a loose fit increases spread.
- Mount the positioning module level, facing forward, ideally at the highest point, and at least 10 cm (preferably 20 cm) from motors and the video link. If it is mounted wrongly, a robot that reboots mid-match may fail to reconnect and lose all remaining HP.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Changes in V1.1 and V1.2 |
| 5-6 | Module list and number of modules per robot type |
| 6-8 | Main control module mounting and Wi-Fi clearance |
| 8-11 | Power management module: ports, current limits, heat |
| 11-13 | Light bar module |
| 13-19 | Armor plates: supports, clear angles, heights, top armor |
| 19-20 | Sentry armor mounting |
| 20-23 | Armor alignment, rigidity, transforming robots, bumpers |
| 23-26 | 17 mm and 42 mm speed modules and barrel limits |
| 26-29 | Two added 17 mm speed module mounts |
| 29-30 | Field interaction module (RFID) |
| 30-31 | Camera video link transmitter and receiver |
| 32-34 | Positioning module |
| 35-36 | Geofence and server reconnection logic |
| 37-38 | Drawing of the 17 mm adapter block |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
