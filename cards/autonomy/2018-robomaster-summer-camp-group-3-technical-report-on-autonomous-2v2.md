# 2018 RoboMaster Summer Camp, Group 3: technical report on autonomous 2v2 ground robots

<!-- source: https://bbs.robomaster.com/article/5541 -->
<!-- section: autonomy/ai-challenge -->
<!-- about: Group 3's 2018 summer camp report on autonomous 2v2 robots: ammo box claw, AMCL navigation, armor detection, YOLOv3 and lessons from failures. -->

Report by Group 3 of DJI's 43-day 2018 student summer camp on fully autonomous robots that grab ammo boxes, navigate and shoot in a 2v2 match. It covers mechanics, firmware, navigation and vision. It is old: the hardware (Manifold/TX2, YOLOv3) and the camp rules are from 2018.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201902/25/120614ofqkqry494nn8y4i.attach/2018%E5%A4%A7%E5%AD%A6%E7%94%9F%E5%A4%8F%E4%BB%A4%E8%90%A5-3%E7%BB%84-%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/5541) · 46 pages · RoboMaster 2018 Summer Camp, Group 3 · 2018

## Key points

- The group first built its own car with a 360-degree gimbal. It passed 9 of 10 tests at 4 a.m., then failed on match day: a freshly mopped floor made the mecanum rollers slip and position error built up. Stage 2 went back to a modified official car.
- The ammo box claw needs no lift: a motor flips it and a 125 mm stroke air cylinder grips, so it reaches boxes on the floor and on 400 (likely mm) obstacles. It uses 2 mm carbon plate and 2020 carbon tube, weighs about 600 g with two cylinders, and comes off with four screws.
- Flip torque was estimated at 2.63 Nm for a 738 g box of 50 17 mm projectiles, a 500 g claw and a 271 mm arm. The 3508 motor is listed at 2.8 Nm continuous and 5 Nm peak.
- Boxes on obstacles were grabbed only 90% of the time because they slipped in the claw; sandpaper did not help much. The 10 mm bore helper cylinder also struggled below 0.4 MPa, so they suggest a larger bore.
- A chain-driven lift was rejected: the chain could skip at high speed, needed a tensioner and was heavy enough to shift the center of gravity. It would have saved only one air cylinder.
- Localization used AMCL with LiDAR and wheel odometry, plus A* global and TEB local planning in ROS. AMCL drifted badly when the wheels slipped against an obstacle. UWB correction helped odometry but caused collisions in dynamic navigation, so it was dropped.
- Armor detection used a Daheng USB3 camera at low exposure, RGB color separation, then light bar pairing by angle, area and distance. A first-order Kalman filter on the STM32 covered delay and prediction. Muzzle speed was fixed at 16 m/s.
- Two YOLOv3 networks found ammo boxes: 220 x 220 for final alignment within 2 m, and 800 x 800 for spotting numbered boxes within 5 m. Box width and vertical offset filtered out boxes in the background.
- Admitted aiming limits: the Kalman filter coped poorly with spinning or swaying targets, and the camera node used too much CPU. They suggest running the filter on the onboard computer, USB serial instead of UART, and a model-based observer.
- Process lessons: finish machining early to leave time for testing, meet on the design every 2 days and hold a technical review every 4 days. Plugging in a cable without checking its terminals burned about 20,000 (likely RMB) of hardware.

## Where to look

| Pages | Topic |
|---|---|
| 3-5 | Claw versions, rejected chain design, torque estimate |
| 5-7 | Bumper and armor guards, final assembly, open mechanical issues |
| 7-8 | Overview of the embedded control tasks |
| 9-13 | Chassis modes, gimbal and shooter control, grab sequence, known faults |
| 13-15 | Hardware, ROS setup and overall software structure |
| 15-16 | Localization (AMCL, UWB) and path planning (A*, TEB) |
| 16-20 | Armor detection, tracking and test results |
| 21 | Aiming weaknesses and suggested fixes |
| 21-28 | YOLOv3 choice, sample images and labeling steps |
| 28-36 | Ammo box detection with two networks, results, speed-up ideas |
| 36-43 | Behavior tree node types and decision diagrams |
| 43-45 | Camp retrospective and project lessons |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
