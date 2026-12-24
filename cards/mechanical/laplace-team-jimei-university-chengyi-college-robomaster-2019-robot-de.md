# Laplace Team (Jimei University Chengyi College) RoboMaster 2019 Robot Design Report

<!-- source: https://bbs.robomaster.com/article/5588 -->
<!-- section: mechanical/infantry -->
<!-- about: 2019 design report covering targets for five robot types, an infantry gimbal and shooter, a tangential feed test, PID control and armor detection. -->

Design report V1.0 (January 2019) by the Laplace team of Jimei University Chengyi College for the 2019 season. It sets targets for five robot types, then uses the infantry gimbal and shooter as its main example. It is old: later seasons changed the rules it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201903/03/140137m4fpee0ijsf2k5ke.attach/%E9%9B%86%E7%BE%8E%E5%A4%A7%E5%AD%A6%E8%AF%9A%E6%AF%85%E5%AD%A6%E9%99%A2%E6%8B%89%E6%99%AE%E6%8B%89%E6%96%AF%E6%88%98%E9%98%9F%E8%AE%BE%E8%AE%A1%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/5588) · 45 pages · Laplace Team, Jimei University Chengyi College · 2019

## Key points

- Feed test: straight-down feed and tangential feed were compared with the same friction wheels, Snail motors, 2006 feeder motor, code and parameters, at 50 to 200 rounds. Tangential feed emptied faster and jammed less, so all 17 mm shooters moved to it.
- Tangential feed alone did not cut firing delay enough. The team's fix was a limit switch in the barrel that holds one projectile pre-loaded; the report gives no test data for this change.
- Infantry shooter figures: 45 mm friction wheels, 105 mm barrel, 26 m/s muzzle speed, 8 rounds/s maximum, 280-round magazine. Friction wheels use DJI Snail 2305 motors with 4302 ESCs; the feeder uses an RM 2006 with a C610.
- Infantry gimbal figures: yaw of plus or minus 60 degrees, pitch from +30 to -10 degrees, up to 2 r/s on both axes, 4.5 kg maximum load, RM 6623 motors.
- Barrel lesson: 3D-printed PLA barrels scorched during fast firing, which the analysis had not predicted, and jams rose sharply. The team switched to barrels made in-house from aluminum tube.
- Gimbal changes for 2019: a magazine assembled from joined pieces (build time cut by over 50%), a revised feeder wheel to stop its fingers breaking, and a four-bar pitch drive with the motor inside the gimbal to bring the mass inward.
- Infantry targets: climb at least 20 degrees within the power limit, move at 1.4-1.5 m/s, hit at least 75% within 5 m, and take 100-120 rounds from the supply station in 7-8 s. These are goals, not measured results.
- Targets for other robots: hero 42 mm hit rate of at least 50% within 3 m; engineer under 30 s per step and 20 s per ammo box; sentry hit rate of at least 40%. The sentry here is the old rail-mounted type, with hinged quick-release mounts.
- Control uses a team-designed STM32F405RGT6 board with two CAN buses. Gimbal motors run cascade PID and the other motors single-loop PID. Keeping the gimbal steady while the chassis twists was the hardest part, mainly when the motor reverses.
- The team chose a 6-axis IMU over a 9-axis one because interference from the infantry's many motors upsets the magnetometer. The parts list on page 20 still names a 9-axis sensor, so the report is inconsistent here.
- Armor detection is classic image processing: threshold, erode and dilate, find contours, fit rotated rectangles, then pair parallel light bars. The team admits that finding the light bars reliably across cameras, angles and lighting is still hard.

## Where to look

| Pages | Topic |
|---|---|
| 6-13 | Priorities and targets for each robot type |
| 14-15 | Electronics block diagram and controller choice |
| 16-18 | Gimbal, chassis and vision logic flowcharts |
| 19-21 | Infantry gimbal and shooter specs, bracket drawing |
| 22-24 | Materials, barrel lesson, FEA of video link clamp |
| 25-28 | PID design and tuning plots |
| 29-30 | Sentry quick-release, OLED debugging, key layout |
| 31-35 | Armor detection steps and video simulation |
| 36-38 | Vertical versus tangential feed test |
| 39-40 | IMU and camera selection |
| 41-42 | Infantry gimbal design changes |
| 43-45 | Exterior design and robot renders |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
