# SCAU Taurus RMUC 2023 sentry technical report: swerve chassis, lower feed, 2D LiDAR navigation

<!-- source: https://bbs.robomaster.com/article/9453 -->
<!-- section: mechanical/sentry -->
<!-- about: Full 2023 sentry report from SCAU Taurus: swerve suspension, lower feed, shooter wear tests, supercapacitor board, auto-aim and 2D LiDAR navigation. -->

Technical report by Taurus (South China Agricultural University) on its RMUC 2023 autonomous sentry, covering mechanics, boards, firmware, vision and navigation. It relies on 2023 sentry rules (750 projectiles, first free-roaming season), so check current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202309/15/191053i4qqtxmt878kkvss.attach/%E5%8D%8E%E5%8D%97%E5%86%9C%E4%B8%9A%E5%A4%A7%E5%AD%A6%20Taurus%E6%88%98%E9%98%9F%20%E6%8A%80%E6%9C%AF%E6%96%B9%E6%A1%88.pdf) · [Forum post](https://bbs.robomaster.com/article/9453) · 72 pages · Taurus, South China Agricultural University · 2023

## Key points

- Robot: 670 x 670 x 523 mm, 26.55 kg, 2.86 m/s top speed, pitch -17 to 25 deg. Four M3508 drive motors, six GM6020 (four steering, two gimbal), one M2006 feeder, two Langyu friction wheel motors, a CH110 IMU and Slamtec A2 2D LiDAR (the parts table lists one, the text describes two).
- The first swerve suspension, a parallelogram linkage, shook too much for clean LiDAR and IMU data. Version 2 gives each wheel independent suspension on MGN9C linear rails with spring-hydraulic dampers, and an 80x100x10 mm bearing replaces a turntable bearing to cut play.
- Resin-coated wheels (136.75 mm, 85A) sank into soft floor mat and never reached the theoretical 2.8 m/s. The team switched to 120 mm wheels, sized for 2.5 m/s, with a treaded rubber tire on a 108 mm hub, and reports reaching the theoretical top speed.
- The lower feed path has five right-angle turns and a carbon tube (20 mm outer, 18 mm inner) through the slip ring. Jams came from large, widely spaced bearings, so the team fitted 2x5x2.5 mm bearings set closer together. The channel is 17 mm wide, with mostly 20 mm radius bends.
- Projectiles lost so much force in the long path that they could not pass the shooter's hard stop, so the team weakened the stop. Removing it entirely was rejected: projectiles leaked through and spread became very large.
- Shooter tuning: motors went from 980 to 1250 KV, wheel hardness from 50 to 60, wheel gap from 12.6 to 12.75 mm. Wheels then lasted 3000 shots with little wear; the old setup was badly worn at 1000. Continuous fire ran 26.9-29.4 m/s, with 90% on a small armor plate at 7 m.
- The supercapacitor board uses an SC8701 buck-boost charger (up to 10 A), an STM32F103RCT6 and nine 2.7 V 60 F cells. The bank discharges to about 12 V, for a claimed 80% or so utilization. Charging pauses while chassis power limiting is active.
- Localization moved from AMCL, too slow for a fast sentry, to ICP scan-to-map matching fused with wheel odometry and IMU in an EKF. ICP takes about 0.1 s per match; fused output can in theory reach 200 Hz. SAC-IA plus ICP recovers a lost position.
- The TEB planner could not drive while spinning and had too many parameters. The team wrote its own position-PID path follower with artificial potential field avoidance, and low-pass filtered the path to stop jitter.
- On slopes the 2D LiDARs hit the floor or sky, so IMU data is used to estimate point height and filter bad returns. A behavior tree handles patrol, counterattack, evasion and relocalization, using referee system data such as which armor plate was hit.
- Auto-aim fits light bars, solves PnP, then predicts with a second-order Kalman filter in world coordinates. A pruned MobileNet replaced an SVM digit classifier that misread digits when lighting changed, and runs at about 100 fps or more.

## Where to look

| Pages | Topic |
|---|---|
| 7-9 | Goals, reference teams and function targets |
| 10-13 | Robot specifications, sensors, motors, mini PC |
| 14-21 | Swerve wheel module: versions, spring and wheel sizing |
| 21-22 | Lower ammo feed path |
| 23 | Shooter tests: motors, wheel hardness, gap, wear |
| 24-26 | Materials, machining, wiring, sensor mounting, frame FEA |
| 27-31 | Main controller and carrier boards |
| 31-36 | Supercapacitor board and charge logic |
| 36-44 | Firmware: state machines, power and heat control, odometry, IMU |
| 44-48 | Auto-aim, anti-spin and digit recognition |
| 48-55 | Localization: AMCL, ICP + EKF, relocalization |
| 55-58 | Path planning, tracking and obstacle avoidance |
| 59-61 | Behavior tree, Gazebo simulation, tuning tool |
| 62 | Protective shell |
| 63-69 | Version history and problem/cause/fix tables |
| 72 | References |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
