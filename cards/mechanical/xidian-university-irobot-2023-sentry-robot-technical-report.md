# Xidian University IRobot 2023 Sentry Robot Technical Report

<!-- source: https://bbs.robomaster.com/article/9444 -->
<!-- section: mechanical/sentry -->
<!-- about: Xidian University IRobot's 2023 sentry report, covering mechanics, control, auto-aim, LiDAR navigation, decision making, test data and a log of failures and fixes. -->

Technical report by the IRobot team of Xidian University on its fully autonomous RMUC 2023 sentry: mechanics, embedded control, auto-aim, navigation, decision making, tests and a post-season review. It relies on 2023 rules, so check size, shooter and sentry limits against the current manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202309/14/112324l3jh7jjg4u75641j.attach/RM2023%2B西安电子科技大学IRobot战队%2B技术报告.pdf) · [Forum post](https://bbs.robomaster.com/article/9444) · 51 pages · IRobot, Xidian University · 2023

## Key points

- Robot data: 685 x 685 x 600 mm, 25.8 kg, center of gravity at 230 mm, 750-round magazine, four M3508 wheel motors on omni wheels, Livox Mid-360 LiDAR and one Daheng industrial camera. Measured top speed was about 2.38 m/s without a power limit and 2.09 m/s at 150 W.
- The regional version had two parallel barrels. They added weight, slowed the gimbal and gave two spread centers, so the nationals version uses one shooter and an M2006-driven linkage that slides either of two speed-measuring units into place. The linkage self-locks, so the motor does not stall and overheat.
- The round outer guard turns freely on deep-groove ball bearings, so the sentry can keep spinning when an opponent pins the frame. It worked well but is heavy; the team planned to cut material and use fewer bearings.
- Part failures: carbon fiber wheel coupling clamps wore out quickly on slopes and bumpy road, and steel ones lasted much longer. Lower armor mounts of 50 x 40 x 1 mm aluminum tube bent under hits and were changed to 2 mm wall.
- Yaw drive: the GM6020 lacked torque for the heavy twin-barrel gimbal. Its Damiao 4310 replacement loosened at three M2 x 6 stator screws, even with strong threadlocker. The lighter V3.0 gimbal let them return to the GM6020.
- Jams in the bottom feed were reduced by widening the gap between barrel locating bearings and enlarging the barrel inlet. New projectiles stopped jamming, but old deformed ones still did at random. The wider bearing gap did not change spread.
- LiDAR heat caused localization drift in long runs. A phone cooler (Black Shark) under the LiDAR base, with thermal paste and an aluminum plate, held it at roughly 20-30 C and removed the drift. Mini PC reboots, traced to battery voltage sag, were fixed with a buck-boost module holding 19 V.
- Localization moved from visual odometry (T265, ORB-SLAM3) with AMCL, which drifted, to LiDAR-inertial odometry. In loop-closure tests Point-LIO and Faster-LIO had about 1 cm or less error in x and y, against 15-26 cm for Lio-Livox. Planning is A* globally plus the CMU exploration local planner.
- To drive while the gimbal spins, path following runs in the fixed odometry frame. The LiDAR gyro data was too slow and the gimbal board gyro drifted, so the gimbal stops periodically to re-zero the board gyro against the LiDAR.
- Auto-aim is built on ROS 2. A modified YOLOv7 was more robust, but its corner points were less accurate and it ran slower, so matches used classical light-bar detection with a small residual network for digits. An extra error class rejects false armor matches. It ran at 180 fps.
- Auto-fire projects the predicted target into the image and shoots when it is close enough to a pre-measured vertical fire line. The allowed distance shrinks as the target spins faster, so slow targets are barely restricted.
- Admitted weak points: referee data was lost on the serial and CAN links and the decision program sometimes failed to auto-start, so at nationals the main controller ran gimbal decisions. At least once the outpost fell and the operator forgot to send the sentry back to its patrol zone.

## Where to look

| Pages | Topic |
|---|---|
| 5-6 | Goals and review of other teams' sentries |
| 7-9 | Robot specifications, sensors and motors |
| 10-13 | Gimbal, twin-barrel and barrel-switching shooter, pitch linkage |
| 13-14 | Ammo feed, jam fixes and LiDAR cooling |
| 15-18 | Chassis, rotating guard, suspension, frame and yaw drive |
| 18 | Hardware block diagram |
| 19-24 | Embedded tasks, random spinning, braking, slope detection |
| 24-30 | Armor detection, YOLOv7 changes and digit classifier |
| 30-32 | Whole-robot tracking model and auto-fire logic |
| 32-37 | Localization comparison, A* and local planner |
| 37-39 | Behavior tree decision design and its problems |
| 40-42 | Speed, spin, fire rate and accuracy tests |
| 42-43 | Version history, April to July 2023 |
| 44-46 | Problem log with causes and fixes |
| 48 | Reference links |
| 49-50 | Post-season review and next steps |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
