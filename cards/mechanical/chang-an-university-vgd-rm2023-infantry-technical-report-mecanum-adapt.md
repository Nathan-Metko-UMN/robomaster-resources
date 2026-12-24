# Chang'an University VGD: RM2023 Infantry Technical Report (mecanum, adaptive suspension)

<!-- source: https://bbs.robomaster.com/article/9377 -->
<!-- section: mechanical/infantry -->
<!-- about: 2023 infantry report from Chang'an University covering adaptive mecanum chassis, top-feed gimbal, supercapacitor, firmware, auto-aim and an honest list of failures. -->

Full technical report on the 2023 RMUC infantry robot by team VGD of Chang'an University (Xi'an), dated July 2023. Covers mechanics, supercapacitor, firmware, vision and a frank review. Rule values such as the power rune motion and power limits are those of 2023; check current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202307/16/145512cq2n72r8yxaza88y.attach/%E9%95%BF%E5%AE%89%E5%A4%A7%E5%AD%A6VGD%E6%88%98%E9%98%9F%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/9377) · 94 pages · VGD, Chang'an University · 2023

## Key points

- Robot: 16 kg, 560 x 510 x 430 mm, four 3508 chassis motors on mecanum wheels, two GM6020 gimbal motors, top ammo feed and a parallel four-bar pitch drive. Stated top speed is 3.6 m/s, pitch range +/-30 degrees.
- They kept mecanum wheels because 2023 rules counted swerve steering power in the chassis limit. Top feed was chosen for fewer jams and easier service, but the review reports many problems with it and suggests changing the feed layout.
- The adaptive suspension links wheels through gas springs and tension springs. Chosen geometry is b=19, c=30.5, d=50.25 mm with a 55 mm free-length spring; the team reports climbing up to 60 degrees at robot level 3.
- Chassis faults they admit: wheels splayed outward because the rocker arms were under-constrained, gas springs hit the aluminum tubes, and plate holes sat too near edges. Fixes included larger thrust bearings and 4 mm fiberglass plate.
- Shooter: the feeder wheel moves three layers of seven projectiles and releases them tangentially. After nearly 7,000 test shots they settled on a fire rate setting of 17 and 4950 rpm on the 2006 feeder motor.
- Supercapacitor: ten 2.7 V 50 F cells in series, an STM32F103C8T6, an LM5106 buck stage at 50 kHz and INA226 sensing. Charging from 7 to 20 V at 35 W took about 31 s, with 90.32% efficiency claimed.
- The supercapacitor was not fully solved: fast voltage drop tripped the ESCs and in bad cases burned the control board. Output limiting and a boost stage were tried, but the team ran out of time before the match.
- Chassis power limit: no change at buffer energy of 60 or more, current scaled by (buffer/60) squared from 20 to 60, and cubed below 20. Barrel heat: firing stops above 75% and resumes below 55%.
- Vision: PnP plus a Kalman filter for armor plates, with fuzzy PID on the gimbal angle loop. Classical detection mistook bright objects for armor plates, so they moved to a neural network. Rune prediction fits the sine speed curve over 30 frames by Gauss-Newton.
- Match review: the chassis stayed steady on bumpy road, but spread was worse than in testing, the gimbal responded slowly, auto-aim sometimes dropped out and moving targets were hard to hit.
- Power rune shooting was never achieved: the review says only prediction was finished, not detection. Reasons given: little experience tuning vision with embedded control, a slow gimbal, too few people to relabel data after the rune's look changed, and a poor practice rune.
- A side chapter designs a five-bar wheel-legged robot with forward and inverse kinematics. Selected links are 122 and 272 mm for 256 mm of height travel, with Ansys used to rework the leg flange.

## Where to look

| Pages | Topic |
|---|---|
| 4-6 | Goals and review of other teams' swerve and balancing infantry |
| 7-10 | Functions and core parameters |
| 10-12 | Why they chose mecanum, adaptive suspension and top feed |
| 12-16 | Gimbal, shooter, feeder wheel and part processes |
| 17-22 | Chassis frame, shell, wheel modules, FEA |
| 22-28 | Adaptive suspension geometry and vibration analysis |
| 28-41 | Wheel-legged robot kinematics, link sizing, Ansys |
| 41-51 | Supercapacitor: old and new design, tests, part selection |
| 51-66 | Firmware: chassis, UI, gimbal and shooting tasks |
| 67-70 | Power limit, barrel heat limit, fuzzy PID |
| 70-72 | J-Scope PID tuning and troubleshooting |
| 73-80 | Armor plate auto-aim: PnP and Kalman filter |
| 80-84 | Power rune detection, prediction, drop compensation |
| 84-86 | Test records and version history |
| 86-89 | Problem log with causes and fixes |
| 90-92 | References with forum links |
| 92-93 | Match review and lessons |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
