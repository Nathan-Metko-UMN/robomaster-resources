# HUST Langya (Wolf Fang) Team: RM2022 Technical Report, All Robots

<!-- source: https://bbs.robomaster.com/article/9136 -->
<!-- section: teams/china-central -->
<!-- about: Full 2022 technical report from HUST's Langya team on seven robot types, with design reasons, chip lists, aiming math and problem logs. -->

136-page 2022 season technical report from the Langya team of Huazhong University of Science and Technology. It covers infantry, sentry, hero, engineer, drone, dart and radar: mechanics, circuits, firmware, vision and problem logs. It relies on 2022 rules (rail sentry, old ore exchange), which later changed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202210/08/112544juaxnw6uurdui2gj.attach/华中科技大学%2B狼牙战队%2B技术报告.pdf) · [Forum post](https://bbs.robomaster.com/article/9136) · 136 pages · Langya (Wolf Fang) Team, Huazhong University of Science and Technology · 2022

## Key points

- Infantry chassis: they chose mecanum because 2022 rules counted swerve steering power in the chassis limit and four steering motors add weight. They still built a swerve test robot, and an omni chassis with homemade carbon fiber wheels after the regional.
- Balancing infantry: a wheel-legged design with a three-bar leg linkage, plus a simple two-wheel backup. LQR control and rough-ground driving were tested in Webots first. It has no supercapacitor; a relay cuts battery power to the joint motors when the referee system's chassis output is off.
- Gimbal gravity compensation uses a zero-free-length spring, with stiffness k = mgL/(h1*h2). Worked example: 1 kg load, L 88.94 mm, h1 37.17 mm, h2 67.62 mm gives about 0.347 N/mm; they used a 0.8 mm wire, 9 mm OD, 25-turn spring at about 0.319 N/mm.
- Infantry problem log: about 10 of 100 shots at 25 m/s strayed because the friction wheel motors came from different batches. Ramp jumps failed when the airborne front wheels sped up and pitched the robot forward; stopping their rotation in the air fixed it.
- Infantry veered more than 30 degrees when starting at 60 W or more, because the power limiter cut speed and then motor current, so the wheels missed their target speeds. Smoothly scaling down target speed over several passes, plus a small output correction, restored straight driving.
- Supercapacitor board: BQ24640 charger, LTC1473 switching between two supplies through back-to-back NMOS, INA260 power sensing and BW6101 cell protection at 2.65 V for 2.7 V cells. Stored energy is listed as 1968 J on infantry and 1999 J on hero.
- Auto-aim uses light-bar filtering, an SVM digit classifier, PnP and a Kalman filter, at about 130 fps on a Jetson TX2. A 'current statistical' model tracks agile targets better but is hard to tune. They admit exposure must be reset for each venue.
- Power rune: fits a 3D circle to the target path and a sine speed curve with Ceres, at about 150 fps. Admitted weaknesses: around 2 s to converge and strong sensitivity to gyro drift.
- Hero shooter: spread was large and changed after each reassembly because bolts alone located the friction wheel plates. They added bosses that fit slots in the plates, sized with a test plate whose slots grow in 0.05 mm steps.
- Rail sentry (14.5 kg, two gimbals, 2.2 m/s at 30 W) reverses with spring bumpers. Upper gimbal jams were cut by shortening the ammo feed and removing two bends; a thinner friction wheel covering on the lower gimbal reduced sideways spread.
- Radar station used a ZED stereo camera, a GTX 1060 laptop and YOLOv5-l to save money over LiDAR, accepting weaker long-range depth. The ZED SDK and PyTorch clashed over CUDA, which they worked around with a separate camera thread.
- Engineer (31 kg) moves ore with a gear-driven four-bar linkage, air cylinders and a gripper. During rescues its front armor plate registered false projectile hits and the robot killed itself, since both shared one aluminum tube; remounting the plate on the ore storage frame solved it.

## Where to look

| Pages | Topic |
|---|---|
| 7-22 | Infantry: chassis choices, mechanics, gravity compensation math |
| 22-26 | Infantry circuits and chip choices |
| 26-38 | Infantry firmware, power limiting, simulation |
| 38-52 | Auto-aim, trajectory and power rune algorithms |
| 52-55 | Infantry versions and problem log |
| 58-66 | Sentry: mechanics, circuits, firmware |
| 67-71 | Sentry vision and problem log |
| 74-79 | Hero: comparison of other teams, mechanics, shooter |
| 80-91 | Hero circuits, firmware, vision, problem log |
| 93-105 | Engineer: mechanics, sensors, problem log |
| 107-115 | Drone: frame, shooter, electronics |
| 117-123 | Dart and four-friction-wheel dart launcher |
| 125-134 | Radar station: hardware, detection, warnings, problem log |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
