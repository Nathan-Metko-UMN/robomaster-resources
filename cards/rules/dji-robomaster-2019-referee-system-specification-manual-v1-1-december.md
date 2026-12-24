# DJI RoboMaster 2019 Referee System Specification Manual V1.1 (December 2018)

<!-- source: https://bbs.robomaster.com/article/4856 -->
<!-- section: rules/referee-system -->
<!-- about: Official 2019 rules for mounting and wiring referee system modules: power limits, armor placement, barrels, positioning and clearances. -->

DJI's official manual on mounting and wiring each referee system module on 2019 season robots, V1.1 dated 2018-12-18. It is old: later seasons changed modules, robot types and limits, so use it for 2019-era hardware or background and check the current manual before building.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201812/20/151551nsehanw5h55eanxw.attach/RM2019%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E8%A7%84%E8%8C%83%E6%89%8B%E5%86%8CV1.1.%EF%BC%882018.12%EF%BC%89pdf.pdf) · [Forum post](https://bbs.robomaster.com/article/4856) · 32 pages · DJI RoboMaster Organizing Committee · 2019

## Key points

- Power management module PM01 takes 22-26 V. Chassis and gimbal outputs are each rated 10 A continuous, 30 A peak for 500 ms; the shooter output is 8 A continuous, 20 A peak for 500 ms. Those three together may not exceed 20 A continuous.
- The Mini PC output is rated 6 A continuous. Outputs sag when the load swings, so DJI advises regulating the supply to voltage-sensitive loads such as the onboard computer.
- A device drawing over 10 A continuous may run straight from the battery through a relay, but the relay must be powered from the matching referee output so the device shuts off when the robot dies. Anything else is treated as cheating.
- The power module case reached about 70 C after 30 minutes at 20 A. Keep it off 3D-printed parts, do not fix it with adhesive, leave it unenclosed for cooling, and shield its connectors from projectiles.
- Side armor lower edge height above ground: infantry 60-150 mm, hero 60-200 mm, engineer 60-400 mm. On hero and engineer, any two plates may differ by at most 100 mm in height.
- Armor must be rigid to the chassis: a 60 N upward force at the middle of the lower edge may change the plate angle by no more than 2.5 degrees. The plate normal sits 75 degrees from vertical, and plate directions must match the robot axes within 5 degrees.
- Infantry and hero side armor needs a clear 145 degree zone. Both also carry a large top plate tilted 15 degrees. Parts above it may cover at most 110 x 63 mm or 3500 mm2 (infantry), 120 x 74 mm or 4500 mm2 (hero). DJI suggests a support rod to cut false large-projectile hits.
- Barrels must be longer than 90 mm, with no transparent or glowing material and nothing blocking the speed sensor. Keep large magnetic parts, such as steel barrels and friction wheel motors, out of a 70 mm diameter sphere around the speed module logo.
- Main controller: no metal within 50 mm above the screen and buttons, no motors or other interference sources within a 100 mm half-sphere around the logo, and a clear view for the infrared receiver.
- Mount the positioning module level, facing robot-forward, ideally at the highest point. Keep it 20 cm (10 cm minimum) from motors, the video link and magnetic parts, with no conductor in the 145 degree zone above.
- A robot that reboots mid-match can rejoin the server within 20 s only if its positioning module is mounted correctly. If it cannot get a position, the server removes all its remaining health.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Change log from V1.0 to V1.1 |
| 4-5 | Module list and count per robot type |
| 5-7 | Main controller mounting and clearances |
| 7-10 | Power management module: ports, current limits, relay rule, heat |
| 10-12 | Light bar module, including sentry mounting |
| 12-15 | Armor supports, side armor and 145 degree clear zone |
| 16-18 | Top armor, armor wiring and height limits |
| 18-19 | Sentry armor and size limits |
| 19-21 | Armor alignment, rigidity test and shape-changing robots |
| 21-24 | 17 mm and 42 mm speed modules and barrel limits |
| 25-26 | Field interaction (RFID) module and card |
| 26-27 | Video link transmitter and receiver |
| 28-29 | Positioning module |
| 30-31 | Geofence and server connection flowchart |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
