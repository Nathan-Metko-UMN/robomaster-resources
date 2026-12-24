# NUAA Changkong Yufeng RMUC 2022 Technical Report: Infantry, Sentry, Hero, Engineer, Dart, Radar

<!-- source: https://bbs.robomaster.com/article/9155 -->
<!-- section: teams/china-east -->
<!-- about: NUAA's 186-page RMUC 2022 report on infantry, sentry, hero, engineer, dart and radar station, strongest on dart design and problem logs. -->

Full 186-page RMUC 2022 technical report by the RoboMaster team of Nanjing University of Aeronautics and Astronautics, covering six robot systems with design, iteration logs and problem tables. It follows 2022 rules (rail sentry, old ore exchange and dart limits), so check current rules before copying.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202210/13/205014kbub1u39b4k49u5k.attach/%E5%8D%97%E4%BA%AC%E8%88%AA%E7%A9%BA%E8%88%AA%E5%A4%A9%E5%A4%A7%E5%AD%A6%20%E9%95%BF%E7%A9%BA%E5%BE%A1%E9%A3%8E%20%E8%B6%85%E7%BA%A7%E5%AF%B9%E6%8A%97%E8%B5%9B%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/9155) · 186 pages · Changkong Yufeng, Nanjing University of Aeronautics and Astronautics (NUAA) · 2022

## Key points

- Dart launcher: extension springs act through a four-stage moving-pulley set, with tension sensors for repeatability. Pitch is fixed at 35 degrees, yaw covers +/-15 degrees, and range is set only by launch speed. It weighs 15 kg and fires 2 darts in 15 s.
- Dart lessons: canard fins hit the ground first and broke, so control surfaces moved to the tail. Sideways loading with a drop was unreliable; lengthwise loading with a parallelogram lift was stable. Four unguided darts with carbon fiber wings lasted a month of tests.
- Guided dart: 180 g, STM32F401 flight control, STM32H750 running OpenMV vision, and 333 Hz micro servos because 50 Hz ones were too slow. Simulated angle of attack from -10 to +10 degrees moved the landing point by about 6 m.
- Infantry supercapacitor: 14 cells in series (8 of 30 F, 6 of 50 F) give 37.8 V, 2.59 F, about 1968 J. A synchronous buck stage back-fed after power-off, so they moved to a four-switch buck-boost. Running control in a top-priority timer interrupt fixed instability.
- Infantry ramp jumps: the guard frame hit first and flipped the robot forward. Tests showed ground contact angles up to about 43 degrees, so the frame was set near 75% of mecanum wheel diameter with about 5 mm radial gap.
- Feeder wheel with baffle plates plus brushes jammed about once in 2,500 shots, and reversing the motor clears a jam. The team reports no jams in matches. A separate screw feed needed redesigns for end jams and for empty feeding above roughly 200 projectiles.
- Hero shooter has no barrel contact: 60 mm polyurethane wheels (Shore 55), 97 mm apart. The team saw about 40% better hit rate at 10 m/s and 20% at 16 m/s, but admits variables were not strictly controlled. Glowing projectiles later required a smaller gap.
- Gravity compensation: film shots at several pitch angles, mark projectile positions with OpenCV, fit quadratics in Excel, then fit the coefficients against pitch. They report hits at armor plate center at 1, 3, 5 and 8 m.
- Engineer went through three versions: 34.57 kg, 36.08 kg, then 24.88 kg with suction cups and 5 degrees of freedom for ore exchange. Fixes include venting the exhaust side first for a faster air gripper, and replacing a carbon fiber backing that blocked the RFID card.
- Radar station: two industrial cameras, a wide-angle RealSense D435i and a Livox Mid-70, with two-stage YOLOv5s on TensorRT. The minimap updates over 10 times per second. Sentry aiming aid is within 1 m; hero range error is up to 1.5 m, too large for lob shots.

## Where to look

| Pages | Topic |
|---|---|
| 5-15 | Infantry: specs, shooter, feeder wheel, suspension, yaw axis |
| 15-21 | Infantry electronics and supercapacitor circuit |
| 21-30 | Infantry firmware tasks and gravity compensation |
| 30-42 | Auto-aim and power rune vision, Kalman filter |
| 43-50 | Infantry version history and problem log |
| 53-68 | Rail sentry: dual gimbals, drive wheel, problem log |
| 69-84 | Hero: 42 mm shooter, ammo feed, suspension, fixes |
| 85-99 | Engineer: three mechanical versions |
| 100-113 | Engineer electronics, code, vision, UI, problem log |
| 115-128 | Dart launcher mechanics, energy storage, loading, base |
| 129-142 | Dart aerodynamics, structure, trajectory simulation |
| 142-156 | Dart electronics, software, problem log |
| 159-167 | Radar station hardware, functions, calibration |
| 168-176 | Radar station projection math, networks, accuracy |
| 176-184 | Radar station UI, pose setup, problem log |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
