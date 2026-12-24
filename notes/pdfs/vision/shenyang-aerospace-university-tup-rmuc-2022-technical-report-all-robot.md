# Shenyang Aerospace University TUP: RMUC 2022 technical report, all robots

<!-- source: https://bbs.robomaster.com/article/9046 -->
<!-- section: vision/auto-aim -->
<!-- about: TUP's 2022 report on all seven robot types, strongest on neural-network auto-aim, LADRC gimbal control, radar station software and logged failures with fixes. -->

Technical report by team TUP of Shenyang Aerospace University for the 2022 University Championship, covering infantry, sentry, hero, engineer, drone, dart and radar station. Strongest on vision and radar software. Field, engineer, sentry and dart rules have changed since, so check current manuals.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202208/12/110736xs1jkt12zlt90t9j.attach/%E6%B2%88%E9%98%B3%E8%88%AA%E7%A9%BA%E8%88%AA%E5%A4%A9%E5%A4%A7%E5%AD%A6TUP2022%E8%B6%85%E7%BA%A7%E5%AF%B9%E6%8A%97%E8%B5%9B%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/9046) · 113 pages · TUP, Shenyang Aerospace University · 2022

## Key points

- Auto-aim uses a modified YOLOX-Nano: ShuffleNetV2 backbone, a 6x6 convolution instead of the Focus layer, CoordConv, and a head that outputs four armor corner points with Wing Loss for PnP. Color and class are predicted separately to cut the class count. Salt-and-pepper noise augmentation raised accuracy.
- Target motion is predicted with a particle filter (under 1 ms using Eigen) plus curve fitting; the fit error decides which result is used. They preferred this to a Kalman filter because vehicle motion is probably neither linear nor Gaussian.
- Trajectory drop is solved with fourth-order Runge-Kutta and iteration on pitch, including air drag. It replaced the 2021 curve fit, which needed many test shots and could overfit.
- Spinning targets are detected by scoring how new armor trackers appear beside existing ones. The robot then aims at the plate that lags in the spin direction. A plan to solve for the spin center and radius and fire at the nearest point of the circle was not used, because it struggled when the target also moved.
- Gimbal control on infantry, sentry and hero is LADRC with feedforward and a reduced-order observer fed by gyro data. The team says bandwidth tuning is far simpler than PID. Chassis loops stay on PID.
- Radar station: Livox Mid-70 LiDAR, industrial camera and a Dell G15 laptop. A first network finds cars at 1280x1280; car crops are resized to 128x128, joined into one image and sent to a modified YOLOv5s. Frame rate rose from under 1 to about 30-35 fps.
- Hero muzzle speed fell from an expected 15.5 m/s to 9 m/s because firing loads bent the 3508 rotors, held by four screws, so the friction wheels sat at different heights. Fix: retighten screws after daily training or swap the left and right wheels.
- Hero friction wheels sped up projectiles as they warmed, breaking the speed limit. The team logged temperature, muzzle speed and wheel speed, fitted a curve in Matlab, and now lowers wheel speed as temperature rises.
- The hero team admits it misread the rules early on and did not put the 10 m lob shot first, which wasted the robot's high damage. A PLA gimbal mount also broke after two ramp jumps; machined 6061 aluminum solved it.
- Sentry upper gimbal has the magazine directly on the shooter. Claimed accuracy: within one small armor plate at 7 m, and 70% on a small plate at 10 m. The lower gimbal's long feed path jammed; the feeder now reverses half a slot when the current command stays above 7500 for over 250 ms.
- Sentry laser rangefinder readings were unreliable on the glossy painted rail at the venue, so patrol mode switched to distance from the drive wheel encoder.
- Dart launcher (15 kg, pitch 28-38 degrees, yaw 30 degrees each way) counts darts with a microswitch and sets a friction wheel speed for each individual dart to cancel print and assembly differences. An airplane-like shape stopped tumbling, and a front weight makes darts hit the plate almost square.

## Where to look

| Pages | Topic |
|---|---|
| 6-15 | Infantry: requirements, specs, chassis, gimbal, shooter, parts list |
| 16-21 | Infantry embedded control: LADRC gimbal, power limit, operator UI and keys |
| 21-26 | Auto-aim and power rune pipeline, threads, prediction |
| 27-30 | Trajectory compensation and spinning-target logic |
| 30-33 | Detection network changes and data augmentation |
| 33-36 | Infantry problems, versions and references |
| 37-51 | Sentry: rail chassis, two gimbals, control logic, jam fixes |
| 52-61 | Hero: pitch gears, shooter, ammo feed, yaw belt, wheel modules, FEA |
| 62-68 | Hero electronics, muzzle speed control, problem log |
| 69-80 | Engineer: lift, gripper, rescue, operator modes and keys |
| 81-87 | Drone: propeller guards, shooter test stand, feeder, faults |
| 88-100 | Dart and launcher: mechanics, control, problem log |
| 101-103 | Radar station: functions, hardware, sensor mount |
| 104-109 | Radar software: two-stage network, pose, LiDAR fusion, warnings |
| 110-112 | Radar version history, problems and references |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
