# Tongji University SuperPower: RM2019 design report (first report, January 2019)

<!-- source: https://bbs.robomaster.com/article/5599 -->
<!-- section: mechanical/design-skills -->
<!-- about: Tongji's 2019 design report with worked examples: hero trailing-arm suspension, feeder wheel tests, Kalman aim prediction, engineer sensors and a sentry quick mount. -->

Early-season design report by Tongji University's SuperPower team for RoboMaster 2019. Each chapter takes one robot as a worked example: hero suspension, infantry feeder, engineer sensors, sentry mount. It is old, and later rules changed robot tasks and limits.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201903/05/141723rxqxcn7vktqtoz7h.attach/%E5%90%8C%E6%B5%8E%E5%A4%A7%E5%AD%A6SuperPower%E7%AC%AC1%E6%AC%A1%E8%AE%BE%E8%AE%A1%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/5599) · 32 pages · SuperPower, Tongji University · 2019

## Key points

- Feeder wheel test: the first infantry design peaked at 17 rounds/s at a speed setting of 7700, short of the 20 rounds/s goal. It never jammed; empty slots in the wheel were what limited the rate.
- Feeder fix: an 8-slot wheel based on other teams' open-source designs reached 26 to 27 rounds/s. Empty slots rise sharply above a setting of 8000, and rare jams are cleared by changing speed or reversing.
- Hero suspension: the team compared transverse, trailing and diagonal arms plus flexible mounts for mecanum wheels. It chose trailing arms for ground contact and acceleration, accepting weaker roll stability.
- Suspension geometry: arm ratios are set from center-of-gravity height and wheelbase so the dampers barely move under acceleration or braking. Front and rear wheel modules share one design to ease maintenance.
- First damper choices: 30 mm travel, a 304 steel spring (1.8 mm wire, 18 mm mean diameter, 50 mm long) and 700 cSt oil. Adams checked travel when driving off a step; SolidWorks checked stress, including a 200 N side hit.
- Auto-aim prediction: a Kalman filter with a 6-value state (3D position and velocity) and a constant-velocity model, fed by SolvePnP. On recorded video, nearly 80% of predictions were within 100 mm, clearly better than a quadratic fit over 5 frames.
- Operator keys follow FPS game habits: hold right mouse for auto-aim, Q/E for fast turns, Shift to force supercapacitor boost, F for chassis twisting. Auto-aim is hold-to-use because it locks the gimbal and must be dropped quickly.
- Engineer sensors: a GY-56 time-of-flight module (VL53L0X chip, 6 degree beam) was picked over the HC-SR04 ultrasonic to find 50 mm gaps between ammo boxes. The rescue camera uses a 2.8 mm lens for about a 110 degree view.
- Sentry quick mount: rubber bands used in 2018 were hard to fit within the 3-minute setup. Two quick-release screws were rejected over thread wear and lost parts; the final design uses locating pins and an eccentric clamp lever.
- Hero firmware runs on FreeRTOS with gimbal, shooter, chassis and background tasks. The first three are state machines that switch to an error state on monitor signals, and normal flow is split into parser, planner and actuator.

## Where to look

| Pages | Topic |
|---|---|
| 5-6 | Requirements for each robot type |
| 7-10 | Hero hardware, peripherals and firmware structure |
| 11-12 | Hero wheel module: suspension comparison, part drawing, machining steps and costs |
| 13-15 | Finite element analysis of the wheel module |
| 16-18 | Auto-aim motion prediction and comparison plots |
| 19 | Infantry operator key layout |
| 20-23 | Trailing-arm suspension calculation and simulation |
| 24-25 | Feeder wheel tests and 8-slot redesign |
| 26-27 | Engineer distance sensor and camera selection |
| 28-30 | Sentry quick-release rail mount |
| 31 | Infantry shell design |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
