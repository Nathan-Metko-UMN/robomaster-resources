# Auto-aim from camera to motor

[Home](../README.md) › [Guides](README.md)

**In short:** Learn from sp_vision_25, the open C++ auto-aim from SuperPower (Tongji University). Three teams picked it over other open code for 2026 or 2027<sup>[1](https://bbs.robomaster.com/wiki/79252748/1977029) [2](https://bbs.robomaster.com/wiki/87269098/1999512) [3](https://bbs.robomaster.com/wiki/46351571/1892611)</sup>. It runs without ROS (robot messaging software), and each module has its own test program<sup>[4](https://github.com/TongjiSuperPower/sp_vision_25)</sup>. Get calibration and timestamps right before you tune anything; one team's target is under 80 ms from light to motor motion<sup>[5](https://bbs.robomaster.com/wiki/24232688/862209)</sup>.

**Competing at ARC?** ARC does not accept an open vision pipeline that you only tuned, so write your own version and disclose the source ([rules](arc-open-designs.md)).

## Pick a starting project

| Project | Choose it when | Reported numbers | Watch out for |
|---|---|---|---|
| [sp_vision_25](https://github.com/TongjiSuperPower/sp_vision_25) | Default choice | Claims 39.6% best hit rate at 2025 nationals, at least 30% normally<sup>[4](https://github.com/TongjiSuperPower/sp_vision_25) [6](https://github.com/sjxjwh/yunqian_vision)</sup> | Calibration program rarely succeeded for TCN (Liaoning Petrochemical University)<sup>[3](https://bbs.robomaster.com/wiki/46351571/1892611)</sup> |
| [cool-sentry](https://github.com/BoLixxi/cool-sentry) | You want sp_vision_25 cut to one camera for 3v3 or 1v1<sup>[7](https://github.com/BoLixxi/cool-sentry)</sup> | None | No rune (spinning bonus target) code; no live-fire test yet<sup>[7](https://github.com/BoLixxi/cool-sentry)</sup> |
| [FYT2024_vision](https://github.com/CSU-FYT-Vision/FYT2024_vision) (Central South University) | You already use ROS 2<sup>[8](https://github.com/QYG-Vision/QYG_QDVision2026)</sup> | Claims 200 Hz, over 70% hits on targets spinning at 3 rad/s<sup>[9](https://bbs.robomaster.com/article/43412)</sup> | TCN found it compute-heavy and tied to ROS<sup>[3](https://bbs.robomaster.com/wiki/46351571/1892611)</sup> |
| [AWAKENING](https://github.com/WUST-RM/awakening), Chongshi (Wuhan University of Science and Technology) | You want aiming, rune and radar in one project<sup>[10](https://github.com/tonggeshuaiqiwudizuijunlang/YQ-vision)</sup> | 6-8 ms from image to target state on a NUC mini PC<sup>[10](https://github.com/tonggeshuaiqiwudizuijunlang/YQ-vision)</sup> | Needs C++23<sup>[10](https://github.com/tonggeshuaiqiwudizuijunlang/YQ-vision)</sup> |

sp_vision_25 runs on a NUC12WSKI7 mini PC, a Hikrobot MV-CS016-10UC camera with a 6 mm lens, and a RoboMaster C board<sup>[4](https://github.com/TongjiSuperPower/sp_vision_25) [11](https://github.com/PnX-HKUSTGZ/auto-aim-27)</sup>.

In 2027 the hit face of the armor plates (the sensor plates you aim at) is a dot-matrix screen, and its patterns will be published later ([ARC specification, page 10](https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=10)). Plan to [retrain the detector](datasets-deployment.md)<sup>[2](https://bbs.robomaster.com/wiki/87269098/1999512)</sup>.

## Know the six stages

1. **Capture:** save each image with its timestamp and frame number<sup>[12](https://github.com/Shawn061003/transistor_rm2027_algorithm_visual_ws)</sup>. Keep only the newest frame<sup>[13](https://bbs.robomaster.com/wiki/104148053/2158238)</sup>.
2. **Detect:** a neural network [finds the plate](armor-detection.md). Parallel detectors finish out of order, so sort results by frame number<sup>[14](https://bbs.robomaster.com/wiki/9302731/643710)</sup>.
3. **Solve:** PnP turns the plate's known size and its corners in the image into a 3D position<sup>[15](../translations/vision/tutorials/vannilacat-vision-training-2023/vannilacat-vision-training-2023.pdf)</sup>.
4. **Transform:** convert from camera to gimbal (the turret that aims), then to a fixed world frame using the motion sensor (IMU)<sup>[16](https://github.com/BenmaoNeko/RCIA_SP25_Vision)</sup>.
5. **Track:** a filter (EKF) estimates target motion in the world frame, so gimbal motion does not disturb it<sup>[16](https://github.com/BenmaoNeko/RCIA_SP25_Vision)</sup>.
6. **Plan and send:** run this in its own loop, so slow detection cannot delay commands<sup>[17](https://bbs.robomaster.com/wiki/104148053/2160797)</sup>.

## Bring it up in this order

Keep automatic fire off until tracking is stable. Finish each step before the next<sup>[18](https://github.com/hhhhhhhmer/sp_vision_25_rbclone)</sup>:

1. Compile and run the demo.
2. Test the serial link to the control board.
3. [Calibrate the camera](cameras-calibration.md#calibrate-in-this-order), then its mounting offset from the gimbal (hand-eye calibration).
4. Draw the solved plate back onto the image of a spinning target. It should line up.
5. Align image and gimbal timestamps ([calibration guide](cameras-calibration.md#calibrate-in-this-order), step 7).
6. Set fixed aim offsets.
7. Tune the planner and delays, then [test hits](vision-testing.md).

| If you see this | Do this |
|---|---|
| Target position jitters | Use the gimbal angle from the image's time, not the newest one<sup>[19](https://github.com/helioose/robomaster-autonomous-aiming) [20](https://seu-cx-rm-solaris.github.io/solaris-blog-rm-seu-cxxy/posts/autoaim-00-overview/)</sup> |
| Gimbal oscillates in fast motion | Sync timestamps and share one IMU<sup>[21](https://github.com/Harry-hhj/CVRM2021-sjtu)</sup> |
| Tuning never settles | Check the camera-to-gimbal transform before gains<sup>[22](https://bbs.robomaster.com/article/9155)</sup> |
| Program hangs when the camera stops | Add a timeout to the frame call<sup>[23](https://bbs.robomaster.com/wiki/79795306/1979837)</sup> |
| Gimbal responds too slowly | Fix the gimbal, not the vision code<sup>[24](https://bbs.robomaster.com/wiki/697214/7834)</sup> |

## Measure your delay

Put an LED in the robot camera's view, let a test program command a gimbal step when it sees the LED turn on, and film both with a high-speed camera<sup>[5](https://bbs.robomaster.com/wiki/24232688/862209)</sup>. The delay is the number of film frames between light and motion divided by the film frame rate (at 240 fps, one frame is about 4 ms); repeat it ten times and note the median and the worst case.

| Item | Aim for |
|---|---|
| Fire command to shot | About 100 ms; measure it separately ([how](troubleshooting/shooter-feeder.md)) |
| Light to motor motion | One team's target: under 80 ms; under 50 ms is excellent<sup>[5](https://bbs.robomaster.com/wiki/24232688/862209)</sup> |
| Image and gimbal angle alignment | Within 1 ms<sup>[5](https://bbs.robomaster.com/wiki/24232688/862209)</sup>; each 1 ms off adds 0.17 degrees at 3 rad/s<sup>[25](https://github.com/Kisketch/robot-vision-aim)</sup> |
| Frames waiting | 0-1; staying above 3-4 means a backlog<sup>[26](https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws)</sup> |
| Command rate | At least 200 Hz<sup>[27](../translations/vision/auto-aim/zhongkai-auto-aim-guide-2026/zhongkai-auto-aim-guide-2026.pdf)</sup>; Dust (Hunan University of Science and Technology) uses 500 Hz<sup>[28](https://github.com/HNUST-Dust/Dust_infantry_vision)</sup> |

Look for waiting time before you buy a faster computer. One sample report shows 12.4 ms of detection but 38.6 ms of queue waiting, out of 89.4 ms total<sup>[26](https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws)</sup>.

## Agree on the message with your control group

- **Board to PC:** mode, gimbal attitude, yaw and pitch rates, and bullet speed<sup>[29](https://github.com/Zerius486/vernier)</sup>. Add enemy color, so it is not fixed in a config file<sup>[30](https://github.com/GKD-RM-Lab/gkd_vision_26)</sup>.
- **PC to board:** mode, suggested fire rate, and yaw and pitch position, velocity and acceleration<sup>[29](https://github.com/Zerius486/vernier)</sup>.
- **Angles:** send absolute targets, not errors. Make them continuous to avoid full-turn spins<sup>[9](https://bbs.robomaster.com/article/43412)</sup>.
- **Error check:** add a CRC, which greatly improved stability on one 2023 sentry<sup>[31](https://bbs.robomaster.com/article/9414)</sup>.
- **Timeouts:** Dust stops firing 100 ms after the last match and stops control after 200 ms<sup>[28](https://github.com/HNUST-Dust/Dust_infantry_vision)</sup>.

## Read next

- **[Tongji SuperPower 2025 auto-aim: full C++ framework with MPC trajectory planner](https://github.com/TongjiSuperPower/sp_vision_25)**: The recommended project to learn from. Read it next to the Chinese [walkthrough in 22 articles](https://seu-cx-rm-solaris.github.io/solaris-blog-rm-seu-cxxy/posts/autoaim-00-overview/), which explains the code with file and line references.
- **[Modified Tongji sp_vision_25 auto-aim with a step-by-step deployment guide](https://github.com/hhhhhhhmer/sp_vision_25_rbclone)**: Step-by-step sp_vision_25 deployment, from calibration to delay tuning, with example settings.
- **[Zhongkai University QiDian Auto-Aim Guide for Mechanical, Electrical and Operators (RM2026)](../translations/vision/auto-aim/zhongkai-auto-aim-guide-2026/zhongkai-auto-aim-guide-2026.pdf)** `EN`: In English: message contents, link rate and what mechanical, electrical and operator roles must provide.
- **[C++17 auto-aim with whole-robot tracking and measured test results](https://github.com/Kisketch/robot-vision-aim)** `EN`: In English: timestamp error math, exposure-time stamping and attitude interpolation in code.
- **[HNUST Dust infantry auto-aim in C++17 with OpenVINO, 11-state EKF and TinyMPC](https://github.com/HNUST-Dust/Dust_infantry_vision)**: Thread rates, newest-value queues and safety timeouts to learn from.
- **[Multithreaded YOLO pipeline for auto-aim](https://bbs.robomaster.com/wiki/9302731/643710)**: How Tongji fixed multithreaded detection, including out-of-order frames and shared tracker objects.

<details><summary>Sources (31)</summary>

1. [RCS 2027 infantry design: comparing ways to fit through the tunnel](https://bbs.robomaster.com/wiki/79252748/1977029), RCS (Xiamen University), 2027
2. [Wheel-legged infantry design options for 2027](https://bbs.robomaster.com/wiki/87269098/1999512), COD (University of Science and Technology Liaoning), 2027
3. [TCN 2026 sentry: requirements versus match performance](https://bbs.robomaster.com/wiki/46351571/1892611), TCN (Liaoning Petrochemical University), 2026
4. [Tongji SuperPower 2025 auto-aim: full C++ framework with MPC trajectory planner](https://github.com/TongjiSuperPower/sp_vision_25), SuperPower (Tongji University), 2025
5. [Infantry reliability test plan with EtherCAT and slip ring checks](https://bbs.robomaster.com/wiki/24232688/862209), AIM (University of Nottingham Ningbo China), 2026; if the link fails, open it from the wiki menu
6. [yunqian_vision: RM2027 auto-aim built on Tongji sp_vision_25](https://github.com/sjxjwh/yunqian_vision), 2027
7. [cool-sentry: trimmed single-camera auto-aim based on Tongji sp_vision_25](https://github.com/BoLixxi/cool-sentry), 2026
8. [QD_Vision2026: ROS 2 auto-aim stack based on FYT2024_vision](https://github.com/QYG-Vision/QYG_QDVision2026), 2026
9. [Central South University FYT Infantry Technical Report (RM2024)](https://bbs.robomaster.com/article/43412), 2024
10. [AWAKENING all-in-one vision framework (YQ-vision copy)](https://github.com/tonggeshuaiqiwudizuijunlang/YQ-vision), Chongshi (Wuhan University of Science and Technology), 2026
11. [PnX auto-aim for RM2027, built from sp_vision_25](https://github.com/PnX-HKUSTGZ/auto-aim-27), PnX (HKUST Guangzhou), 2027
12. [Transistor 2027 infantry auto-aim in plain C++17 with a separate visualizer](https://github.com/Shawn061003/transistor_rm2027_algorithm_visual_ws), Transistor, 2027
13. [RM2027 sentry plan: swerve chassis, dual-yaw gimbal, stance switching](https://bbs.robomaster.com/wiki/104148053/2158238), Polar Dragon (Shenzhen University of Information Technology; Shenzhen MSU-BIT University), 2027
14. [Multithreaded YOLO pipeline for auto-aim](https://bbs.robomaster.com/wiki/9302731/643710), SuperPower (Tongji University), 2025
15. [Vision Training Document: Auto-Aim Theory (VannilaCat, 2023)](../translations/vision/tutorials/vannilacat-vision-training-2023/vannilacat-vision-training-2023.pdf), 2023
16. [RCIA 2025 auto-aim and power rune code, based on Tongji's open-source stack](https://github.com/BenmaoNeko/RCIA_SP25_Vision), RCIA, 2025
17. [RM2027 heavy robot plan: two arms (12 axes total) and a detachable 42 mm launcher](https://bbs.robomaster.com/wiki/104148053/2160797), Polar Dragon (Shenzhen University of Information Technology; Shenzhen MSU-BIT University), 2027
18. [Modified Tongji sp_vision_25 auto-aim with a step-by-step deployment guide](https://github.com/hhhhhhhmer/sp_vision_25_rbclone), 2026
19. [Auto-aim pipeline tested in a Bevy simulator, with written design notes](https://github.com/helioose/robomaster-autonomous-aiming), YueLu (Hunan University), 2026
20. [Module-by-module walkthrough of Tongji's sp_vision_25 infantry auto-aim code](https://seu-cx-rm-solaris.github.io/solaris-blog-rm-seu-cxxy/posts/autoaim-00-overview/), Solaris (Southeast University Chengxian College), 2025
21. [Shanghai Jiao Tong 2021 sentry auto-aim: YOLOv5 armor-corner model, EKF and TensorRT](https://github.com/Harry-hhj/CVRM2021-sjtu), Jiaoloong (Shanghai Jiao Tong University), 2021
22. [RMUC 2022 Full Technical Report, Nanjing Univ. of Aeronautics and Astronautics](https://bbs.robomaster.com/article/9155), 2022
23. [Folding tunnel infantry design for RMUC 2027](https://bbs.robomaster.com/wiki/79795306/1979837), VGD (Chang'an University), 2027
24. [Vision talk: digit recognition, power rune and radar station methods (Alliance)](https://bbs.robomaster.com/wiki/697214/7834), Alliance (Nanjing University of Science and Technology), 2021
25. [C++17 auto-aim with whole-robot tracking and measured test results](https://github.com/Kisketch/robot-vision-aim), 2026
26. [Transistor RM2027 infantry auto-aim in C++17 without ROS 2](https://github.com/zsj2007/transistor_rm2027_algorithm_visual_ws), 2027
27. [Zhongkai University QiDian Auto-Aim Guide for Mechanical, Electrical and Operators (RM2026)](../translations/vision/auto-aim/zhongkai-auto-aim-guide-2026/zhongkai-auto-aim-guide-2026.pdf), QiDian, 2026
28. [HNUST Dust infantry auto-aim in C++17 with OpenVINO, 11-state EKF and TinyMPC](https://github.com/HNUST-Dust/Dust_infantry_vision), Dust (Hunan University of Science and Technology), 2026
29. [Vernier: auto-aim without YOLO or ROS for Jetson NX and Intel NUC](https://github.com/Zerius486/vernier), 2026
30. [GKD 2026 RMUL vision code for hero, infantry and sentry](https://github.com/GKD-RM-Lab/gkd_vision_26), GKD (Southwest University), 2026
31. [RM2023 Technical Report, Taiyuan University of Science and Technology NewMaker](https://bbs.robomaster.com/article/9414), 2023

</details>

<sub>Written from 432 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
