# DJI RoboMaster 2019 Referee System Specification Manual V1.0

<!-- source: https://bbs.robomaster.com/article/4856 -->
<!-- section: rules/referee-system -->
<!-- about: Official 2019 rules for mounting and wiring every referee system module, with armor, barrel, power and clearance limits. -->

DJI's official rules for mounting and wiring referee system modules on RoboMaster 2019 robots, dated 30 September 2018. It covers the 2019 season only, so check the current manual before designing to any number here.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201809/30/142141ask09md4qmq84wd2.attach/RM2019%E8%A3%81%E5%88%A4%E7%B3%BB%E7%BB%9F%E8%A7%84%E8%8C%83%E6%89%8B%E5%86%8CV1.0%2820180929%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/article/4856) · 30 pages · DJI RoboMaster Organizing Committee · 2019

## Key points

- Module counts are set per robot. Infantry carry 4 small and 1 large armor plate, hero 5 large, engineer 4 small, sentry 2 large, drone none. Every robot needs a main controller, power management and positioning module.
- Power management module: 22-26 V input. The chassis, gimbal and shooter outputs each give 10 A continuous and 60 A peak, with 20 A continuous across all three. The Mini PC output gives 6 A continuous.
- Loads above 10 A continuous may run straight from the battery through a relay, but the relay must be powered from the matching referee output so the system can cut power on death. Anything else counts as cheating.
- The power module case reached about 70 C after 30 minutes at 20 A. Do not mount it on 3D-printed parts or hold it with adhesive, and shield its ports from projectiles without fully enclosing it.
- Main controller: screen facing up, no metal within 50 mm above it, and no motors or other interference sources within a 100 mm half-sphere around the logo, to protect the WiFi signal.
- Side armor leans back so that a line square to its face is 75 degrees from vertical. The four plates face along the chassis X and Y axes, within 5 degrees. Plate centers may be off the robot's geometric center by up to 50 mm.
- Lower edge of side armor above ground: infantry 60-150 mm, hero 60-200 mm, engineer 60-400 mm. On hero and engineer, any two plates may differ by at most 100 mm in height.
- Armor stiffness test: a 60 N upward force at the middle of the lower edge may change the plate angle by no more than 2.5 degrees. On robots that change shape, plates may not move back and forth continuously or go faster than 0.5 m/s.
- Side armor needs a clear 145 degree view, but one engineer plate only needs it clear out to 150 mm. Infantry and hero top armor is tilted 15 degrees from horizontal, and the blocked area is limited to 110 x 63 mm on infantry and 120 x 74 mm on hero.
- Barrels for both 17 mm and 42 mm must be longer than 90 mm and not transparent or glowing. The speed module has a magnetometer, so keep steel barrels, fans and friction wheel motors out of a 70 mm diameter zone around its logo.
- Positioning module: mount it level, facing forward, with 145 degrees clear above. The highest point on the robot is recommended. Keep it 20 cm from motors, video link and magnetic parts if possible, and never under 10 cm.
- A robot that reboots mid-match can rejoin within 20 s if the positioning module is mounted correctly. If it is not, the server removes all of the robot's remaining health.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Module list and number of modules per robot type |
| 5-7 | Main controller mounting and clearances |
| 7-9 | Power management module: ports, current limits, relay rule, heat |
| 9-11 | Light bar module, including sentry placement |
| 11-16 | Armor supports, plate types, top armor and wiring |
| 17-18 | Armor height limits and sentry armor rules |
| 18-20 | Armor alignment, stiffness test and shape-changing robots |
| 20-23 | Speed modules and 17 mm / 42 mm barrel limits |
| 23-25 | Field interaction module and card |
| 25-26 | Video link transmitter and receiver |
| 26-27 | Positioning module |
| 28-29 | Geofence and server connection logic |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
