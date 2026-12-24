# Hongliu Hunter (Lanzhou University of Technology) first design report, RoboMaster 2019

<!-- source: https://bbs.robomaster.com/article/5528 -->
<!-- section: team-admin/season-plans -->
<!-- about: 2019 multi-robot design report with a feeder jam test, drone weight budget, engineer pillar climb calculations and early armor tracking. -->

First design report (V1.0, January 2019) by the Lanzhou University of Technology team, covering infantry, hero, engineer, sentry and drone plans plus control, vision and a feeder test. It is old: it relies on 2019 rules v1.1, and later seasons changed them.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201902/23/093059h33po2cqyedqym3e.attach/%E5%85%B0%E5%B7%9E%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6%E7%BA%A2%E6%9F%B3%E7%8C%8E%E4%BA%BA%E6%88%98%E9%98%9F%E7%AC%AC%E4%B8%80%E6%AC%A1%E8%AE%BE%E8%AE%A1%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/5528) · 28 pages · Hongliu Hunter (pinyin: Hongliu Lieren), Lanzhou University of Technology · 2019

## Key points

- Feeder test: 300 rounds of 17 mm at each of three motor speed settings (units not given). Jam rates were 3.2% at 800 (about 8 rounds/s), 1.6% at 1000 (10/s) and 2.3% at 1500 (15/s), so the middle setting jammed least.
- The team blamed the jams on the rigid deflector plate at the feeder inlet. Adding a flexible part there (rubber bands in the trial) cut jam rates to 1.7%, 0.56% and 1.2% at the same settings.
- Drone feeder: rounds move from the outer ring to the center and exit through the middle, so mass stays centered as ammo is used. The ring is friction-driven from outside by the feeder motor and located by 8 miniature bearings.
- Drone sizing: H-type frame with 800 mm wheelbase, X6215 330KV motors, 30 A ESCs, 2055 carbon propellers and 4 batteries. Estimated weight is 9.954 kg with 1.5 kg of projectiles, against a 12.1 kg design figure; the gimbal target is under 2.5 kg.
- Engineer island climb: it grips the pillar, lifts, then two driven omni wheels roll it 180 degrees around the pillar. A 25 mm bore cylinder was rejected as too long (664 mm), about 1 kg and without stroke control.
- The engineer lift uses two 3508 motors on timing belts, with a calculated 554 N total pull for a 38.5 kg design load. Electric push rods and ball screws were dropped as slow and heavy; belts beat chains on weight.
- Infantry gimbal: the pitch motor moved from outside the side plate to inside, near the center, to cut rotating inertia effects. The barrel axis passes through the pitch axis to limit recoil disturbance.
- Pitch shaft: 6061 aluminum, turned then milled. Analysis showed stress concentrating at the 90 degree plate, so a 3 mm rib was added and the bore was left blind to make room for it.
- Armor detection: HSV color threshold, light bar contour filtering, then a KCF tracker and solvePnP for range. Targets were 40 fps, 4 m and 80% accuracy on a Jetson TX2. Tracking was slightly slower than detection alone but held up better with glare or several targets.
- Power rune detection used YOLOv3 (darknet-53), with targets of 30 fps, 5 m and 60% accuracy. These are requirements; the report gives no measured accuracy.
- Chassis control: GM3508 motors with C620 ESCs, a speed inner loop and a power outer loop fed by current sampling (INA181A3). Vertical gyro rate is used to detect climbing and switch supercapacitor charge and discharge.

## Where to look

| Pages | Topic |
|---|---|
| 4-6 | 2019 rule analysis and needs per robot |
| 6-8 | Drone frame, motor and weight budget |
| 8-10 | Hardware and control block diagrams |
| 11-13 | Pitch shaft design, machining and stress analysis |
| 13-14 | Infantry gimbal layout and motor position |
| 15-17 | Armor and power rune vision, method comparison |
| 18 | Safety, sentry removal, engineer camera view |
| 19-21 | Engineer pillar climb and lift calculations |
| 21-24 | Feeder jam test and fix |
| 24-25 | Sensor selection |
| 26-27 | Drone center-exit feeder |
| 28 | Appearance design |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
