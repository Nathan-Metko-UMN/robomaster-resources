# Gimbal and shooter control

[Home](../README.md) › [Guides](README.md)

**In short:** Start the gimbal (the two-axis turret) with cascaded PID, meaning an angle loop that feeds a speed loop. Add pitch gravity compensation and feedforward, a command computed in advance so the gimbal does not wait for error to build up<sup>[1](https://bbs.robomaster.com/wiki/29877349/1358175) [2](https://github.com/TongjiSuperPower/sp_vision_25)</sup>. For the shooter, calculate barrel heat on the robot, because referee data can lag, and slow the fire rate near the limit instead of stopping<sup>[3](https://bbs.robomaster.com/wiki/23894663/858098) [4](https://bbs.robomaster.com/article/814559) [5](https://bbs.robomaster.com/wiki/79252748/1990235)</sup>.

## Set up the gimbal in this order

1. With motor output off, support the gimbal level, record the zero angles and check feedback directions<sup>[6](https://github.com/HKUAstar/control-training-template)</sup>.
2. Send no command until feedback arrives, then start from the current position. Otherwise yaw can lunge up to 180°<sup>[7](https://github.com/XiaoHao-Engineering/XXU-RoboMaster-Sentry)</sup>.
3. Run the loop at 500 or 1000 Hz<sup>[8](https://bbs.robomaster.com/wiki/697214/6909)</sup>. Take angle and speed from the IMU (motion sensor), not speed from the motor<sup>[9](https://github.com/QDU-Robomaster/Gimbal) [10](https://bbs.robomaster.com/wiki/4574/18267)</sup>.
4. Keep yaw error within ±180° and clamp pitch targets<sup>[11](https://bbs.robomaster.com/wiki/8552994/564553)</sup>.
5. With PID off, add gravity torque: mass x 9.8 x lever arm x cos(pitch - center-of-mass offset angle)<sup>[12](https://bbs.robomaster.com/article/1894463)</sup>. Raise it if the gimbal sinks and lower it if it rises, until it stays where you release it<sup>[12](https://bbs.robomaster.com/article/1894463) [13](https://github.com/RoboGrinder-at-Virginia-Tech/RG-embed-readme/blob/main/RG-embedded-robot-manual.md)</sup>.
6. Tune PID, then add feedforward from target speed and acceleration<sup>[9](https://github.com/QDU-Robomaster/Gimbal)</sup>. If mouse or auto-aim jumps cause noise, limit and low-pass filter the feedforward<sup>[14](https://bbs.robomaster.com/article/43412)</sup>.

## Slow down before the heat limit

Each shot adds barrel heat, which cools over time. In the 2027 RMUC and RMUL rules, a 17 mm round adds 10 and a 42 mm round adds 100<sup>[15](https://bbs.robomaster.com/article/1969149) [16](https://bbs.robomaster.com/article/1969150)</sup>. Going over the limit locks the launcher until heat reaches 0, and going over by more than 100 (17 mm) or 200 (42 mm) locks it for the round<sup>[15](https://bbs.robomaster.com/article/1969149) [16](https://bbs.robomaster.com/article/1969150)</sup>. Check the current manual.

- **Estimate:** Count heat on the robot, then use the larger of local and referee heat<sup>[17](https://github.com/SCNU-Vanguard/HalfHelmBase) [18](https://github.com/QDU-Robomaster/InfantryLauncher)</sup>.
- **Taper:** QDU (Qingdao University) fires 17 mm at 15 Hz. From 60 remaining heat, it slows linearly to the cooling value divided by 10<sup>[18](https://github.com/QDU-Robomaster/InfantryLauncher)</sup>.
- **Reserve:** COD (USTL) keeps 3 shots in hand on its 2026 sentry<sup>[19](https://bbs.robomaster.com/article/1882897)</sup>.
- **No data:** Block firing while the referee heat limit reads 0<sup>[18](https://github.com/QDU-Robomaster/InfantryLauncher)</sup>.

## Get one shot per command

A feeder pushes balls into two spinning friction wheels.

- **Ready check:** Feed only when both wheels are no more than 200 rpm below target, as QDU does<sup>[18](https://github.com/QDU-Robomaster/InfantryLauncher)</sup>.
- **Slow 17 mm feed:** Raise the feeder's angle-loop gain and speed limit. One robot cut a 40° step from 275-320 ms to 85-130 ms<sup>[20](https://github.com/BuyMyCheatPlz/Real_Robot_Gimbal)</sup>.
- **Double 42 mm shots:** Limit the angle-loop output. RPS (China University of Petroleum) had no doubles in ten rounds of 50 balls, at 90 ± 15 ms latency without jams<sup>[21](https://bbs.robomaster.com/wiki/49406239/1942858)</sup>.
- **Uneven muzzle speed:** Add wheel acceleration and left-right speed difference as feedforward. Most of Born of Fire's (NUAA Jincheng) 2026 shots stayed within ±0.3 m/s<sup>[22](https://bbs.robomaster.com/article/1883510)</sup>.
- **Jams:** Detect high torque or current, back off and retry. Lock the feeder after a set number of tries<sup>[17](https://github.com/SCNU-Vanguard/HalfHelmBase)</sup>.

## Test before a match

- **Gimbal speed:** Command 1 to 20 Hz sine waves. AIM (Nottingham Ningbo) wants bandwidth, the fastest motion the gimbal still follows, above 15 Hz at -3 dB<sup>[23](https://bbs.robomaster.com/wiki/24232688/862209)</sup>.
- **Spinning fire:** Fire 50 rounds with the chassis above 3 rad/s. AIM targets under 0.5° pointing error and under 15 cm spread radius at 5 m<sup>[23](https://bbs.robomaster.com/wiki/24232688/862209)</sup>.
- **Latency:** Time from fire command to wheel speed drop<sup>[24](https://bbs.robomaster.com/article/1937989)</sup>.
- **Feeding:** No speed drop in a feed cycle means an empty feed; two mean a double shot<sup>[24](https://bbs.robomaster.com/article/1937989)</sup>.
- **Yaw wrap:** Rotate through the encoder zero. A mishandled jump drives the motor at full output<sup>[25](https://bbs.robomaster.com/wiki/46351571/1894510)</sup>.
- **Robot death:** Check that PID integral terms clear, or the wheels can overspeed<sup>[26](https://bbs.robomaster.com/article/715171)</sup>.

## Upgrade only when PID limits you

Keep the tuned PID as a fallback<sup>[27](https://bbs.robomaster.com/wiki/104016864/2153137)</sup>.

| Controller | Choose it when | Reported result | Watch out for |
|---|---|---|---|
| PID + dynamics model | Auto-aim sends speed and acceleration | SuperPower (Tongji) 2025: under 0.01 rad steady error<sup>[2](https://github.com/TongjiSuperPower/sp_vision_25)</sup> | Planner needs gimbal inertia<sup>[28](https://github.com/ywaaag/sp_vision)</sup> |
| LQR (model-based gains) + ESO (disturbance estimator) | You can measure inertia and damping | Reborn (USTB): about 0.04 rad on a near-2 Hz yaw sine<sup>[29](https://bbs.robomaster.com/article/2262661)</sup> | Plain LQR left about 3° pitch error; add an integral term<sup>[30](https://bbs.robomaster.com/article/9464)</sup> |
| Sliding mode | You want few parameters | Nebula EGA (Fudan) 2025: claims under 0.1° steady error<sup>[31](https://bbs.robomaster.com/article/714439)</sup> | Sensitive to feed-chain vibration<sup>[32](https://bbs.robomaster.com/wiki/36418838/1670911)</sup> |

## Read next

- **[RoboGrinder embedded manual in English, with a glossary](https://github.com/RoboGrinder-at-Virginia-Tech/RG-embed-readme/blob/main/RG-embedded-robot-manual.md)** `EN`: Start here: English manual with a worked pitch gravity compensation example and a clear pass test.
- **[InfantryLauncher: 17 mm shooter control with heat limiting and jam recovery](https://github.com/QDU-Robomaster/InfantryLauncher)**: Working 17 mm launcher code: heat taper, jam recovery, shot detection and wheel speed correction.
- **[Feedforward Fire-Rate Control for Barrel Heat (Tongji University SuperPower, RM2024)](https://bbs.robomaster.com/article/630409)**: Tongji's feedforward fire-rate method for barrel heat, written for RM2024 rules.
- **[On-board system identification for gimbal inertia and damping](https://bbs.robomaster.com/article/2262661)**: Shows how to identify gimbal inertia and damping on the robot, then use them in LQR + ESO.
- **[HIT Weihai 2026 sentry: RT-Thread firmware and dual-yaw LQR control](https://bbs.robomaster.com/wiki/36827278/1647282)**: Sentry firmware with dual-yaw LQR control, for teams that move past PID.
- **[SCUT South China Tiger Anti-Drone Detection and Gimbal Control Report (RM2026)](../translations/vision/dart-drone-vision/scut-anti-drone-algorithm-2026/scut-anti-drone-algorithm-2026.pdf)** `EN`: English translation of a 2026 report on gimbal control for precise anti-drone aiming.

<details><summary>Sources (32)</summary>

1. [Swerve infantry design and test results, RMUC 2026 mid-season](https://bbs.robomaster.com/wiki/29877349/1358175), Cangqiong (Hefei University of Technology), 2026
2. [Tongji SuperPower 2025 auto-aim: full C++ framework with MPC trajectory planner](https://github.com/TongjiSuperPower/sp_vision_25), SuperPower (Tongji University), 2025
3. [Shared technology plan with custom 13.8:1 M3508 hub gearbox](https://bbs.robomaster.com/wiki/23894663/858098), Cangqiong (Hefei University of Technology), 2026
4. [RMUC 2025 finals: organizer answers on referee system, field and parts faults](https://bbs.robomaster.com/article/814559), 2025
5. [RCS 2027 sentry design: gimbal and chassis options for tunnel passage](https://bbs.robomaster.com/wiki/79252748/1990235), RCS (Xiamen University), 2027
6. [HKU gimbal control training assignment in Rust (DM-MC02 board)](https://github.com/HKUAstar/control-training-template), Herkules (University of Hong Kong), 2027
7. [Xinxiang University sentry chassis and gimbal-yaw firmware (STM32F427 A board)](https://github.com/XiaoHao-Engineering/XXU-RoboMaster-Sentry), Xinxiang University, 2026
8. [DJI engineer Q&A on the official infantry code (RM2020 roundtable 2)](https://bbs.robomaster.com/wiki/697214/6909), 2020
9. [Gimbal: two-axis gimbal control module for LibXR](https://github.com/QDU-Robomaster/Gimbal), QDU RoboMaster (Qingdao University), 2026
10. [STM32 control course: motors, chassis power, gimbal, shooter and referee link](https://bbs.robomaster.com/wiki/4574/18267), RoboWalker (University of Science and Technology of China), 2027
11. [C++ firmware framework for an omni-wheel infantry (NEUQ, RM2025)](https://bbs.robomaster.com/wiki/8552994/564553), Zhenglong Lingcang (Northeastern University at Qinhuangdao), 2025
12. [Simple gravity compensation formula for gimbal pitch](https://bbs.robomaster.com/article/1894463), YIHENG (Beijing Institute of Technology, Zhuhai), 2026
13. [RoboGrinder embedded manual in English, with a glossary](https://github.com/RoboGrinder-at-Virginia-Tech/RG-embed-readme/blob/main/RG-embedded-robot-manual.md), RoboGrinder (Virginia Tech)
14. [Central South University FYT Infantry Technical Report (RM2024)](https://bbs.robomaster.com/article/43412), 2024
15. [RMUC 2027 Competition Rules Manual V1.0.0 (October 2026)](https://bbs.robomaster.com/article/1969149), 2026
16. [RMUL 2027 Competition Rules Manual V1.0.0 (October 2026)](https://bbs.robomaster.com/article/1969150), 2026
17. [SCNU 2026 lower-board controller for a 2-steer, 2-omni infantry](https://github.com/SCNU-Vanguard/HalfHelmBase), Vanguard (South China Normal University), 2026
18. [InfantryLauncher: 17 mm shooter control with heat limiting and jam recovery](https://github.com/QDU-Robomaster/InfantryLauncher), QDU-Robomaster (Qingdao University), 2026
19. [Complete sentry code for RMUL 2026: navigation, decisions, auto-aim and firmware](https://bbs.robomaster.com/article/1882897), COD (University of Science and Technology Liaoning), 2026
20. [Two-axis gimbal and shooter firmware with pitch tuning notes (STM32F405)](https://github.com/BuyMyCheatPlz/Real_Robot_Gimbal), 2026
21. [RM2026 hero test log: feeder, chassis strength and gas springs](https://bbs.robomaster.com/wiki/49406239/1942858), RPS (China University of Petroleum, East China), 2026
22. [RM2026 offset parallel wheel-legged robot firmware (hero and sentry)](https://bbs.robomaster.com/article/1883510), Born of Fire (Nanjing University of Aeronautics and Astronautics Jincheng College), 2026
23. [Infantry reliability test plan with EtherCAT and slip ring checks](https://bbs.robomaster.com/wiki/24232688/862209), AIM (University of Nottingham Ningbo China), 2026
24. [Zhejiang University Hello World: Universal Gooseneck Infantry Gimbal Report (RM2026)](https://bbs.robomaster.com/article/1937989), Hello World, 2026
25. [TCN 2026 hero: match failures and testing blind spots](https://bbs.robomaster.com/wiki/46351571/1894510), TCN (Liaoning Petrochemical University), 2026
26. [Sliding mode controllers for yaw, pitch, feeder and friction wheels](https://bbs.robomaster.com/article/715171), Huoguo (Sichuan University), 2025
27. [Heavy robot (merged hero and engineer) design for RMUC 2027 (Cangqiong)](https://bbs.robomaster.com/wiki/104016864/2153137), Cangqiong (Hefei University of Technology), 2027
28. [Tongji SuperPower 2025 auto-aim with trajectory planner (re-uploaded copy)](https://github.com/ywaaag/sp_vision), SuperPower (Tongji University), 2025
29. [On-board system identification for gimbal inertia and damping](https://bbs.robomaster.com/article/2262661), Reborn (University of Science and Technology Beijing), 2027
30. [Northeast Forestry University Ares: Technical Report (2023)](https://bbs.robomaster.com/article/9464), 2023
31. [Sliding mode controller for the gimbal yaw axis](https://bbs.robomaster.com/article/714439), Nebula EGA (Fudan University), 2025
32. [Storm RM2026 sentry: design trade-offs for a tunnel-capable folding robot](https://bbs.robomaster.com/wiki/36418838/1670911), Storm (University of Emergency Management), 2026

</details>

<sub>Written from 531 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
