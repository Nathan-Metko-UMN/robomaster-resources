# Drone design notes, Beijing Institute of Technology Zhuhai (BITZH), RM2019 open source

<!-- source: https://bbs.robomaster.com/article/6392 -->
<!-- section: mechanical/drone -->
<!-- about: Design choices and lessons for a 2019 X4 drone with DJI E2000 Pro propulsion, a top magazine, a GM6020 gimbal and a barrel-less 17 mm shooter. -->

An 11-page design note, dated 2019-08-25, for the 17 mm drone built by the Beijing Institute of Technology, Zhuhai team for RoboMaster 2019. It explains frame, power, flight control, gimbal and shooter choices. It relies on 2019 weight and ammo rules, so check the current manual before copying any limits.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201908/25/160712xlz0gijbgb0bhr57.attach/RoboMaster%202019%20%E5%8C%97%E4%BA%AC%E7%90%86%E5%B7%A5%E5%A4%A7%E5%AD%A6%E7%8F%A0%E6%B5%B7%E5%AD%A6%E9%99%A2%20%E9%AB%98%E5%B7%A8%E6%AF%85%E6%81%92%E6%88%98%E9%98%9F%20%E7%A9%BA%E4%B8%AD%E6%9C%BA%E5%99%A8%E4%BA%BA%E5%BC%80%E6%BA%90%E8%AF%B4%E6%98%8E%E6%96%87%E6%A1%A3.pdf.pdf) · [Forum post](https://bbs.robomaster.com/article/6392) · 11 pages · Beijing Institute of Technology, Zhuhai (Gaoju Yiheng team) · 2019

## Key points

- Propulsion: X4 (four-arm) frame with DJI E2000 Pro, picked over the Standard version because motor and ESC come as one unit. At the 10.6 kg limit plus 1.5 kg for 500 projectiles, thrust-to-weight is about 1.69, judged enough for takeoff, landing and hover shooting.
- Hover: DJI A3 flight controller with DJI Guidance for indoor position hold. A3 was preferred over N3 for better compass interference resistance and stability.
- Only the downward Guidance sensor is fitted; side nets could defeat obstacle sensing and the other four modules add weight. It still worked with up to 30% of the stereo view blocked, provided the ultrasonic part was clear.
- The magazine sits on top of the frame. This keeps the loaded center of gravity near the propeller plane, makes reloading easier, and shortens the frame-to-muzzle distance, so the muzzle shifts less when the frame sways.
- Batteries (at least four TB47D/TB47S) slide into the frame mid-layer using M600 Pro style bays. These are lighter and hold better than the RoboMaster holder, but their thin leads drop more voltage and cut flight time; the team suggests soldering thicker wire.
- Propellers tilt inward 3 degrees to speed up yaw correction against gimbal reaction torque. Admitted flaws: costly machining, and arm clamps that hold by friction with no locating pins, so assembly needs a level and errors are large.
- The feeder wheel is at the frame center to limit balance shift as ammo is used. The cost is two extra bends in the feed tube, more feed resistance, and a flight controller mounted off center, whose offset must be set during tuning.
- Gimbal: GM6020 motors on yaw and pitch. On pitch, the extra torque over a GM3510 resists recoil shake, but the team says its 468 g weight makes it a less than ideal choice. The structure is mostly interlocking carbon fiber plates with few screws.
- Shooter: no barrel, Snail motors and custom concave friction wheels, with ESCs at 16.8 V because higher voltage gave steadier muzzle speed. Smallest spread was 56 mm in the official test and 38 mm in the team's best case.
- Accuracy lessons: make the shooter stiff, keep each projectile in the same state before it enters the wheels, and note that the rubber profile affects spread. The plastic hard stops for the projectile wear out after roughly 10,000 shots.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Robot photo and 3D model |
| 4-5 | Design goals, propulsion choice, thrust-to-weight, flight controller |
| 5-7 | Frame: battery bays, tilted propellers, arm clamps, central feeder wheel |
| 8-9 | Placement of electronics, Guidance sensor, top magazine benefits |
| 9 | Gimbal motors and structure |
| 10-11 | Barrel-less shooter, spread results, accuracy tips |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
