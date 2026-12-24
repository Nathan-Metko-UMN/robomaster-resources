# Drone and dart control

[Home](../README.md) › [Guides](README.md)

**In short:** Get steady drone flight and repeatable launcher aiming first, and leave in-flight dart steering for last. For a first drone, hold height with a laser sensor, then add optical flow (a downward camera that senses motion over the floor)<sup>[1](https://bbs.robomaster.com/wiki/81046149/2134925) [2](../translations/mechanical/drone/zhongkai-qidian-drone-2026/zhongkai-qidian-drone-2026.pdf)</sup>. For darts, point the launcher at the base's green guide light with a camera, then calibrate distance with test shots<sup>[3](https://bbs.robomaster.com/wiki/21498773/832401) [4](https://bbs.robomaster.com/wiki/78919082/1980389)</sup>. Rules change by season, so check the current manual.

## Drone: pick a position sensor

| Option | Choose it when | Reported numbers | Watch out for |
|---|---|---|---|
| Optical flow + laser height | First hover, small budget | QiDian (Zhongkai University): 1,229 yuan with flight controller; hovered well in 2025<sup>[2](../translations/mechanical/drone/zhongkai-qidian-drone-2026/zhongkai-qidian-drone-2026.pdf)</sup> | Another team crashed over reflective floors and in poor light<sup>[5](https://bbs.robomaster.com/article/9684)</sup> |
| Mid-360 LiDAR (laser scanner) | Larger drone, strong programmers | 2,700 to 4,500 yuan; TCN claims error under 5 cm<sup>[6](https://bbs.robomaster.com/wiki/28979283/1297452) [7](https://bbs.robomaster.com/wiki/21488369/859815)</sup> | Vibration may disconnect it<sup>[6](https://bbs.robomaster.com/wiki/28979283/1297452)</sup> |
| Camera + motion sensor (VIO) | 2027 micro drone too light for LiDAR<sup>[8](https://bbs.robomaster.com/wiki/78919082/1980387)</sup> | One module is listed at 1% trajectory error<sup>[9](https://bbs.robomaster.com/wiki/79252748/2003168)</sup> | One team reports only one short real flight test<sup>[10](https://bbs.robomaster.com/wiki/103325896/2017390)</sup> |
| DJI A3/N3 controller | You already own one | Held height better than Pixhawk in 2024 tests<sup>[11](https://bbs.robomaster.com/article/54104)</sup> | Its developer kit is no longer updated<sup>[11](https://bbs.robomaster.com/article/54104)</sup> |

Practice manual flight in altitude hold as a backup. A Wuhan team flew its 2024 matches that way after optical flow failed<sup>[5](https://bbs.robomaster.com/article/9684)</sup>.

Skip dense mapping at first. TARS Go (Jilin University) plans to store only walls, no-fly boxes and waypoints in 2027, because the field is known<sup>[8](https://bbs.robomaster.com/wiki/78919082/1980387)</sup>.

## Drone: test and tune in this order

1. Bench test with propellers removed, then make slow, short flights<sup>[12](https://github.com/HDU-PHOENIX/Quadrotor_aim)</sup>.
2. Check that all four motors start before every takeoff. Pass 10 arming (motor start) tests in a row<sup>[13](https://bbs.robomaster.com/wiki/104157318/2166004)</sup>.
3. Tune angular rate, then angle, velocity and position. Aim for 0.1-0.3 s rise time and under 10% overshoot<sup>[14](../translations/embedded/dart-drone-control/tup-flight-controller-tuning/tup-flight-controller-tuning.pdf)</sup>.
4. Save a backup, then change one parameter at a time, within ±30%<sup>[14](../translations/embedded/dart-drone-control/tup-flight-controller-tuning/tup-flight-controller-tuning.pdf)</sup>.
5. Get altitude hold steady, away from the ground, before adding positioning<sup>[15](https://bbs.robomaster.com/wiki/697214/6870)</sup>.
6. Hover for 30 s with drift under 0.5 m and height within ±0.3 m. Then try a 4 m autonomous flight<sup>[13](https://bbs.robomaster.com/wiki/104157318/2166004)</sup>.
7. Rehearse position loss: abort the task, let the failsafe run, and keep the remote's emergency stop on top<sup>[16](https://bbs.robomaster.com/wiki/79476243/2198823)</sup>.

## Dart: calibrate the launcher in this order

1. **Level it.** A launcher that tilts left lands darts left<sup>[17](../translations/vision/dart-drone-vision/sdut-dart-stereo-ranging-2026/sdut-dart-stereo-ranging-2026.pdf)</sup>.
2. **Center yaw (left-right aim).** Let it settle, average several camera frames, correct, then recheck<sup>[18](https://bbs.robomaster.com/wiki/78920236/1982369)</sup>. QiQi (Shandong University of Technology) accepts errors under 3 pixels<sup>[17](../translations/vision/dart-drone-vision/sdut-dart-stereo-ranging-2026/sdut-dart-stereo-ranging-2026.pdf)</sup>.
3. **Correct the distance reading.** QiQi's two-camera ranging was off by over 2 m at 25 m. Log measured against true distance at every meter, then fit a curve<sup>[17](../translations/vision/dart-drone-vision/sdut-dart-stereo-ranging-2026/sdut-dart-stereo-ranging-2026.pdf)</sup>.
4. **Set the force.** Fire, record the hit, and fit spring strength against distance<sup>[4](https://bbs.robomaster.com/wiki/78919082/1980389)</sup>.
5. **Save offsets for each dart.** Printing and assembly differences shift the landing point<sup>[17](../translations/vision/dart-drone-vision/sdut-dart-stereo-ranging-2026/sdut-dart-stereo-ranging-2026.pdf)</sup>.
6. **Add firing checks.** Fire only when the gate is fully open and aim has settled<sup>[18](https://bbs.robomaster.com/wiki/78920236/1982369)</sup>. Never let vision trigger a launch, and let the operator override it<sup>[19](https://github.com/VINCENT-WHO/GUIDED-DART)</sup>.

## Dart: add steering only after these checks

- **Unguided flight works.** The dart rolls at most one turn, stays stable, and covers at least 70% of the distance<sup>[20](https://bbs.robomaster.com/article/7108)</sup>.
- **Launcher error is small.** Ling BUG (Dalian University of Technology) found in-flight correction practical only to about ±30 cm<sup>[21](https://bbs.robomaster.com/article/54237)</sup>.
- **Vision sees far enough.** HERO (HIT Weihai) reports reliable detection at 15 m, running at 83 FPS<sup>[22](https://github.com/Ruakker/dart_vision_26)</sup>.
- **Delay is low.** One 2026 dart with 330 ms loop delay was still nearly unstable after 39 flights<sup>[23](https://github.com/Panorama-me/rm-dart-flight-control)</sup>.
- **The dart stays still at power-up.** Movement spoils its gyro zero<sup>[23](https://github.com/Panorama-me/rm-dart-flight-control)</sup>.
- **You planned for a moving target.** In RMUC 2026, it starts moving 1.2 s after launch detection<sup>[24](https://bbs.robomaster.com/wiki/22675807/972654)</sup>.

## Fix common faults

PX4 is open-source flight controller software. EKF2 is the part that estimates position.

| Problem | Fix |
|---|---|
| Vision upsets hover | Start EKF2 with horizontal position and yaw, then add channels one by one<sup>[10](https://bbs.robomaster.com/wiki/103325896/2017390)</sup> |
| Position diverges in fast moves | Set EKF2_EV_DELAY from logged time offsets<sup>[10](https://bbs.robomaster.com/wiki/103325896/2017390)</sup> |
| PX4 ignores vision | Confirm EKF2 is using it; check timestamps<sup>[25](https://github.com/PingTIKES/origin_drone_27) [26](https://github.com/Fudan-RobotEGA/RM2026_UAV_AIDFLY_UC)</sup> |
| PX4 leaves Offboard (computer control) | Send its heartbeat signal above 2 Hz; one project uses 10 Hz<sup>[27](https://github.com/PingTIKES/rm27-uav-swarm)</sup> |
| Dart camera locks onto exit signs | Check green color and aspect ratio<sup>[22](https://github.com/Ruakker/dart_vision_26)</sup> |
| Referee data triggers launch logic wrongly | Check packet order; rehearse with a serial simulator<sup>[28](https://bbs.robomaster.com/article/1970800) [29](https://bbs.robomaster.com/article/716299)</sup> |

## Read next

- **[Shandong University of Technology QiQi Dart Stereo Ranging and Pre-Launch Guidance (RM2026)](../translations/vision/dart-drone-vision/sdut-dart-stereo-ranging-2026/sdut-dart-stereo-ranging-2026.pdf)** `EN`: English step-by-step calibration of stereo distance, yaw, roll and pull force for a dart launcher.
- **[Autonomous drone and hangar design for RMUC 2027](https://bbs.robomaster.com/wiki/104157318/2166004)**: Staged drone tests with clear pass limits, from motor checks to full missions.
- **[RM2027 drone autonomy and four-drone swarm workspace (PX4, ROS 2)](https://github.com/PingTIKES/origin_drone_27)**: PX4 and ROS 2 drone code with checks that vision data is really being fused.
- **[Referee system serial simulator for testing dart launcher firmware](https://bbs.robomaster.com/article/716299)**: Open-source referee serial simulator for testing dart launch logic without a launching station.
- **[HIT Weihai onboard dart vision for LicheeRV Nano: code and demo](https://github.com/Ruakker/dart_vision_26)**: Complete onboard dart vision code with setup, tuning, recording and measured detection range.
- **[Vision-guided dart flight controller (STM32F103 + OpenMV)](https://github.com/Panorama-me/rm-dart-flight-control)**: Guided dart firmware with control gains, flight results and an honest list of remaining problems.

<details><summary>Sources (29)</summary>

1. [SRM 2027 small-drone system design with hangar docking](https://bbs.robomaster.com/wiki/81046149/2134925), SRM (Shanghai University), 2027
2. [RMUC 2026 Qiongsun Drone Technical Design V1.1 (Zhongkai University, QiDian)](../translations/mechanical/drone/zhongkai-qidian-drone-2026/zhongkai-qidian-drone-2026.pdf), QiDian, 2026
3. [Dart system design options: three guided dart layouts compared](https://bbs.robomaster.com/wiki/21498773/832401), TRoMaC (Taiyuan University of Technology), 2026
4. [RM2027 dart system design: precise launcher aiming plus terminal guidance](https://bbs.robomaster.com/wiki/78919082/1980389), TARS Go (Jilin University), 2027
5. [Wuhan Institute of Technology Nautilus: 2024 Aerial Robot Mechanical Design](https://bbs.robomaster.com/article/9684), 2024
6. [TARS Go 2026 drone design options: compact X8 without folding arms](https://bbs.robomaster.com/wiki/28979283/1297452), TARS Go (Jilin University), 2026
7. [TCN 2026 drone plan: side ammo feed, parts and crash tests](https://bbs.robomaster.com/wiki/21488369/859815), TCN (Liaoning Petrochemical University), 2026
8. [RM2027 autonomous impact micro-drone design with stereo VIO](https://bbs.robomaster.com/wiki/78919082/1980387), TARS Go (Jilin University), 2027
9. [RCS 2027 aerial system design: four small autonomous drones and a hangar](https://bbs.robomaster.com/wiki/79252748/2003168), RCS (Xiamen University), 2027
10. [RMUC 2027 four-drone system with battery-swap station](https://bbs.robomaster.com/wiki/103325896/2017390), Combat (Nanjing University of Science and Technology, Jiangyin Campus), 2027
11. [Aerial Robot Technical Document, Shenzhen University RobotPilots, RM2024](https://bbs.robomaster.com/article/54104), 2024
12. [Drone that finds a green guide light and rams an armor plate (PX4, LicheeRV Nano)](https://github.com/HDU-PHOENIX/Quadrotor_aim), PHOENIX (Hangzhou Dianzi University), 2026
13. [Autonomous drone and hangar design for RMUC 2027](https://bbs.robomaster.com/wiki/104157318/2166004), Chengfeng (Jiangxi University of Science and Technology), 2027
14. [TUP Flight Controller Tuning Notes, Shenyang Aerospace University](../translations/embedded/dart-drone-control/tup-flight-controller-tuning/tup-flight-controller-tuning.pdf), TUP, 2025
15. [RM2020 roundtable: indoor visual positioning for drones](https://bbs.robomaster.com/wiki/697214/6870), 2020
16. [RM2027 aerial system design: small autonomous drones and hangar](https://bbs.robomaster.com/wiki/79476243/2198823), SuperPower (Tongji University), 2027
17. [Shandong University of Technology QiQi Dart Stereo Ranging and Pre-Launch Guidance (RM2026)](../translations/vision/dart-drone-vision/sdut-dart-stereo-ranging-2026/sdut-dart-stereo-ranging-2026.pdf), qiqi, 2026
18. [Rubber-band dart launcher design for RMUC 2027](https://bbs.robomaster.com/wiki/78920236/1982369), Artisans (Anhui Institute of Information Technology), 2027
19. [Dart stereo vision: green target ranging and yaw aiming over USB](https://github.com/VINCENT-WHO/GUIDED-DART), Combat, 2026
20. [Dart simulation walkthrough: Ansys impact and Simulink flight path](https://bbs.robomaster.com/article/7108), 2020
21. [RM2024 guided dart with ducted fan, onboard vision and launcher aiming](https://bbs.robomaster.com/article/54237), Ling BUG (Dalian University of Technology), 2024
22. [HIT Weihai onboard dart vision for LicheeRV Nano: code and demo](https://github.com/Ruakker/dart_vision_26), HERO (Harbin Institute of Technology, Weihai), 2026
23. [Vision-guided dart flight controller (STM32F103 + OpenMV)](https://github.com/Panorama-me/rm-dart-flight-control), 2026
24. [WDR reading of the RMUC 2026 rule changes](https://bbs.robomaster.com/wiki/22675807/972654), WDR (Hefei University of Technology, Xuancheng), 2026
25. [RM2027 drone autonomy and four-drone swarm workspace (PX4, ROS 2)](https://github.com/PingTIKES/origin_drone_27), 2027
26. [RM2026 drone SLAM and PX4 deployment stack](https://github.com/Fudan-RobotEGA/RM2026_UAV_AIDFLY_UC), RobotEGA (Fudan University), 2026
27. [Four-drone swarm simulation for RMUC 2027 on PX4 and Gazebo](https://github.com/PingTIKES/rm27-uav-swarm), 2027
28. [RMUC 2026 regionals: organizer replies to team survey feedback](https://bbs.robomaster.com/article/1970800), 2026
29. [Referee system serial simulator for testing dart launcher firmware](https://bbs.robomaster.com/article/716299), 3SE (Southeast University), 2025

</details>

<sub>Written from 475 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
