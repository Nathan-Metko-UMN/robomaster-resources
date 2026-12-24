# Testing and debugging vision

[Home](../README.md) › [Guides](README.md)

**In short:** SuperPower (Tongji University) and other teams record video, time and aiming angles, then replay them to find faults away from the robot<sup>[1](https://bbs.robomaster.com/article/803315) [2](https://github.com/ZHT-1214/sp_vision_25-main-plus) [3](https://github.com/Zerius486/vernier)</sup>. Start with three things: record and replay, a handheld armor plate (the sensor plate that registers hits), and one movable target robot. Judge auto-aim by kill time as well as hit rate, because rare, safe shots inflate hit rate<sup>[1](https://bbs.robomaster.com/article/803315)</sup>. In matches, make the vision program restart itself.

## Build and test in this order

1. **Record and replay.** Save camera frames, serial data (messages to and from the control board) and timestamps on one clock<sup>[4](https://github.com/Navigator-Vision-Algorithm-Team/RM_Vision_2027)</sup>. Replay with recorded time, not current time<sup>[2](https://github.com/ZHT-1214/sp_vision_25-main-plus)</sup>.
2. **Work without a robot.** Let one setting switch camera and serial inputs between real, fake and replay<sup>[4](https://github.com/Navigator-Vision-Algorithm-Team/RM_Vision_2027)</sup>.
3. **Check distance on a still plate.** One project read 1.00 m as about 1.002 m and 2.50 m as about 2.479 m<sup>[5](https://github.com/zhuge-Tom/RDK)</sup>.
4. **Go live in stages.** The gimbal (aiming turret) follows without firing, the friction wheels that launch balls start, then the robot fires on vision's advice<sup>[6](../translations/vision/auto-aim/zhongkai-auto-aim-guide-2026/zhongkai-auto-aim-guide-2026.pdf)</sup>.
5. **Make the target harder.** Go from still to sliding, slow spin and fast spin, then live fire with single shots or a low rate. Change one parameter group at a time<sup>[2](https://github.com/ZHT-1214/sp_vision_25-main-plus)</sup>.
6. **Trace faults from the start.** Check plate detection, distance and camera calibration, tracking, prediction and ball flight, motion planning, then gimbal control. Never tune a later stage to hide an earlier fault<sup>[2](https://github.com/ZHT-1214/sp_vision_25-main-plus)</sup>.

## Pick a target: handheld plate first, then a robot

| Target | Choose it for | Reported numbers | Watch out for |
|---|---|---|---|
| Handheld plate | First tracking checks | About 15 yuan for boards, reusing old shells<sup>[7](https://bbs.robomaster.com/article/1903430)</sup> | Printed housings survive only a few balls; metal is sturdier<sup>[8](https://bbs.robomaster.com/article/715946) [9](https://bbs.robomaster.com/article/54524)</sup> |
| Movable target robot | Most hit tests | RPS (China University of Petroleum, East China), 2025: budget under 1000 yuan, over 90% of hit tests<sup>[10](https://bbs.robomaster.com/wiki/91166/1884426)</sup> | Name an owner, or it may not get built<sup>[11](https://bbs.robomaster.com/wiki/79252748/1977037)</sup> |
| Rail target | Repeatable sliding and spin | About 4000 yuan; safe at 2 m/s and 4 rev/s<sup>[12](https://github.com/cailikelog/Robomaster-Track-AA-Training-Robot)</sup> | Fit buffers at both rail ends<sup>[12](https://github.com/cailikelog/Robomaster-Track-AA-Training-Robot)</sup> |
| Homemade hit-sensing plate | Counting hits | TCP (Northeast Agricultural University) claims it handles 20-25 Hz fire<sup>[13](https://bbs.robomaster.com/article/1985479)</sup> | Tune each plate; bumps can count as hits<sup>[13](https://bbs.robomaster.com/article/1985479)</sup> |
| Simulator | Checking code changes | One sentry: 42-57% hits in fixed tests, 11.2% in a full simulated match<sup>[14](https://github.com/YJsnz/sp_vision_25_gestalt_system_bridge)</sup> | May omit air drag, spread and motion blur<sup>[15](https://github.com/dengzhihang520/rm_aim_sim)</sup> |

## Measure hits the same way every time

- **Kill time:** Fix target health (HP), distance and motion, then use a stopwatch<sup>[1](https://bbs.robomaster.com/article/803315)</sup>. Tongji took about 8 s for 300 HP at 2 m and 7 rad/s spin, and about 10 s at 14 rad/s<sup>[16](https://github.com/ywaaag/sp_vision)</sup>.
- **Hit rate:** Empty the hopper, load 50 counted balls, and compare target health before and after<sup>[17](https://bbs.robomaster.com/wiki/39678517/1682733)</sup>. Count balls that leave the barrel, not fire commands<sup>[14](https://github.com/YJsnz/sp_vision_25_gestalt_system_bridge)</sup>.
- **2026 review test:** Fire 50 shots in 1 minute from 5 m at a small plate moving over 1 m/s and spinning over 0.4 rev/s<sup>[18](https://bbs.robomaster.com/wiki/36240299/1637654)</sup>. Nautilus (Wuhan Institute of Technology) hit 39<sup>[17](https://bbs.robomaster.com/wiki/39678517/1682733)</sup>.
- **2027 test rig:** Two opaque screens, at least 80 x 80 cm, stand 40 cm in front of the target line at both ends<sup>[19](https://bbs.robomaster.com/wiki/20204847/1971755)</sup>. Check the current manual before building.
- **Expect less in matches:** Tongji's best at the 2025 nationals was 39.6%, with at least 30% when performing normally<sup>[20](https://github.com/1546742976/RM_AutoAim_26.2)</sup>.

## Use viewers to debug, then close them

- **Foxglove** shows live curves, parameters, logs and 3D views<sup>[21](../translations/mechanical/infantry/njust-alliance-active-suspension-2026/njust-alliance-active-suspension-2026.pdf)</sup>. Close it for hit tests, because it uses bandwidth in ROS 2, the robot's messaging system<sup>[22](https://github.com/QHaoooLG/Robomaster_QIQI)</sup>.
- **PlotJuggler** plots gimbal yaw, fire decisions and target spin<sup>[1](https://bbs.robomaster.com/article/803315)</sup>.
- **Do not judge speed by the display.** One pipeline ran at about 70 fps while its windows showed about 48<sup>[23](https://github.com/Shawn061003/transistor_rm2027_algorithm_visual_ws)</sup>.

## Prepare for match day

- Start vision with systemd, the Linux service manager. ARTINX (SUSTech) restarts it 1 s after any exit<sup>[24](https://github.com/faccoco/artinx-hub)</sup>.
- Add a timeout that kills frozen threads, as Peiyang Robot (Tianjin University) does<sup>[25](https://github.com/HHgzs/TJURM-2024)</sup>.
- If you use PolarBear's (Shenzhen MSU-BIT) 2025 code, set `use_respawn` to True and `use_composition` to False. Restart is off by default<sup>[26](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_rm_vision)</sup>.
- Disable automatic suspend, which stops vision and serial together<sup>[27](../translations/vision/tutorials/aurora-ujs-rmcv-vision-textbook-2026/aurora-ujs-rmcv-vision-textbook-2026.pdf)</sup>.
- Turn debug images off and draw overlays from the recording later<sup>[28](https://github.com/PnX-HKUSTGZ/rmvision_dart)</sup>.
- Record every match at lowest priority with a folder size cap; PnX (HKUST Guangzhou) uses 80 GB<sup>[28](https://github.com/PnX-HKUSTGZ/rmvision_dart)</sup>.
- Test on that footage later, because lab lighting does not match the arena<sup>[29](https://github.com/pym96/MA_training) [30](https://bbs.robomaster.com/wiki/46329876/1906874)</sup>.

## Read next

- **[Navigator 2027 auto-aim, a rewrite of Tongji's code](https://github.com/Navigator-Vision-Algorithm-Team/RM_Vision_2027)**: Code for fake, replay and fault-injected camera and serial inputs, so you can test without hardware.
- **[RMCV Tutorial: RoboMaster Computer Vision Textbook, Aurora-UJS (2026)](../translations/vision/tutorials/aurora-ujs-rmcv-vision-textbook-2026/aurora-ujs-rmcv-vision-textbook-2026.pdf)** `EN`: English textbook: Ubuntu setup, SSH, power settings and debugging for onboard vision computers.
- **[autoaim-tasks: summer auto-aim practice project based on sp_vision_25](https://github.com/ranxi0221/autoaim-tasks)**: Beginner practice project on sp_vision_25 with symptom, cause and fix tables.
- **[Track-mounted spinning armor target robot for auto-aim testing](https://github.com/cailikelog/Robomaster-Track-AA-Training-Robot)**: Rail-mounted spinning target with drawings, parts list, cost, safe speeds and design mistakes.
- **[DIY armor plate module: sheet-metal housing, load-cell board and firmware](https://bbs.robomaster.com/article/2290096)**: DIY armor plate module with sheet-metal housing, load-cell board and firmware.
- **[northstar-sim: hardware-in-the-loop auto-aim test harness on the ARC field](https://github.com/Northstar-Advanced-Robotics/northstar-sim)** `EN`: English hardware-in-the-loop harness for testing auto-aim in simulation.

<details><summary>Sources (30)</summary>

1. [sp_vision_25: ROS-free auto-aim with a trajectory planner](https://bbs.robomaster.com/article/803315), SuperPower (Tongji University), 2025
2. [Honglong auto-aim: reworked Tongji sp_vision_25 with TinyMPC planner](https://github.com/ZHT-1214/sp_vision_25-main-plus), Honglong (Southwest Petroleum University), 2027
3. [Vernier: auto-aim without YOLO or ROS for Jetson NX and Intel NUC](https://github.com/Zerius486/vernier), 2026
4. [Navigator 2027 auto-aim, a rewrite of Tongji's code](https://github.com/Navigator-Vision-Algorithm-Team/RM_Vision_2027), Navigator (Beijing Normal-Hong Kong Baptist University), 2027
5. [Red and blue armor tracking on the RDK S100 with a Hikrobot camera](https://github.com/zhuge-Tom/RDK), 2026
6. [Zhongkai University QiDian Auto-Aim Guide for Mechanical, Electrical and Operators (RM2026)](../translations/vision/auto-aim/zhongkai-auto-aim-guide-2026/zhongkai-auto-aim-guide-2026.pdf), QiDian, 2026
7. [Handheld armor plate with lights synced over RS485](https://bbs.robomaster.com/article/1903430), Hyacinth (Chengdu University of Information Technology), 2026
8. [RM2025 handheld and outpost practice armor plate light boards](https://bbs.robomaster.com/article/715946), Helios (Southwest Jiaotong University), 2025
9. [Battery board that turns retired armor plates into handheld targets](https://bbs.robomaster.com/article/54524), 2025
10. [RPS captain's management case study: goals, planning, quality, people, cost (RM AWARD 2025)](https://bbs.robomaster.com/wiki/91166/1884426), RPS / RoboPioneers (China University of Petroleum, East China), 2025
11. [RCS 2026 season review: root causes and fixes for team problems](https://bbs.robomaster.com/wiki/79252748/1977037), RCS (Xiamen University), 2027
12. [Track-mounted spinning armor target robot for auto-aim testing](https://github.com/cailikelog/Robomaster-Track-AA-Training-Robot), 2026
13. [Practice armor plate with strain-gauge hit detection](https://bbs.robomaster.com/article/1985479), TCP (Northeast Agricultural University), 2027
14. [Bridge running Tongji's sp_vision_25 auto-aim inside the Gestalt System simulator](https://github.com/YJsnz/sp_vision_25_gestalt_system_bridge), 2026
15. [RoboMaster Aim Lab: closed-loop auto-aim simulator in Godot](https://github.com/dengzhihang520/rm_aim_sim), 2026
16. [Tongji SuperPower 2025 auto-aim with trajectory planner (re-uploaded copy)](https://github.com/ywaaag/sp_vision), SuperPower (Tongji University), 2025
17. [Nautilus RM2026 infantry review tests (No. 3 and No. 4)](https://bbs.robomaster.com/wiki/39678517/1682733), Nautilus (Wuhan Institute of Technology), 2026
18. [RMUC 2026 infantry assessment tests](https://bbs.robomaster.com/wiki/36240299/1637654), 2026
19. [RMUC 2027 final robot assessment criteria](https://bbs.robomaster.com/wiki/20204847/1971755), RoboMaster Organizing Committee, 2027
20. [Modified sentry build of Tongji SuperPower's 2025 auto-aim](https://github.com/1546742976/RM_AutoAim_26.2), 2026
21. [RM2026 Active Suspension Infantry, Mechanical and Algorithm Report (NJUST, Alliance)](../translations/mechanical/infantry/njust-alliance-active-suspension-2026/njust-alliance-active-suspension-2026.pdf), Alliance, 2026
22. [Vision Pitfalls Handbook: Onboard PC Setup (Qiqi, Shandong Univ. of Technology, 2024)](https://github.com/QHaoooLG/Robomaster_QIQI), 2024
23. [Transistor 2027 infantry auto-aim in plain C++17 with a separate visualizer](https://github.com/Shawn061003/transistor_rm2027_algorithm_visual_ws), Transistor, 2027
24. [ARTINX-HUB: C++17 vision framework for detection, tracking and prediction](https://github.com/faccoco/artinx-hub), ARTINX (Southern University of Science and Technology), 2026
25. [TJURM-2024 auto-aim framework with the OpenRM algorithm library](https://github.com/HHgzs/TJURM-2024), Peiyang Robot (Tianjin University), 2024
26. [PolarBear 2025 ROS 2 auto-aim: armor detection, tracking and ballistics](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_rm_vision), PolarBear (Shenzhen MSU-BIT University), 2025
27. [RMCV Tutorial: RoboMaster Computer Vision Textbook, Aurora-UJS (2026)](../translations/vision/tutorials/aurora-ujs-rmcv-vision-textbook-2026/aurora-ujs-rmcv-vision-textbook-2026.pdf), 2026
28. [PnX dart vision: guide light detection with Livox range fusion (ROS 2)](https://github.com/PnX-HKUSTGZ/rmvision_dart), PnX (HKUST Guangzhou), 2026
29. [Hunan University Yuelu 2022: introduction to computer vision and the RoboMaster vision group](https://github.com/pym96/MA_training), 2024
30. [Why auto-aim missed its hit-rate targets: a 5-why analysis](https://bbs.robomaster.com/wiki/46329876/1906874), Cangxia (Fujian University of Technology), 2026

</details>

<sub>Written from 559 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
