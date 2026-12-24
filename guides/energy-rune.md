# Energy rune

[Home](../README.md) › [Guides](README.md)

**In short:** The energy rune, also called the power rune, is a rotating five-arm target in RMUC, DJI's full championship. It gives your team buffs (temporary boosts) when you hit its lit plates. The ARC 2027 3v3 field has no rune, so skip this page if you only compete at ARC ([what changes at ARC](arc-open-designs.md#what-to-change-in-a-chinese-design)). Several 2026 teams find points on each blade with a neural network, then aim where the plate will be when the ball arrives<sup>[1](https://bbs.robomaster.com/article/1939101) [2](https://github.com/IC-Alan/HWauto_buff2026) [3](https://bbs.robomaster.com/article/1885745)</sup>. Start with a practice rune and the small rune, which turns at constant speed, then add the large rune<sup>[4](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>. Two teams without a usable practice rune failed at automatic activation in 2023<sup>[5](https://bbs.robomaster.com/article/9675) [6](https://bbs.robomaster.com/article/9561)</sup>.

## Build it in this order

1. Run the RP-26Rune demo from RobotPilots (Shenzhen University). It needs Ubuntu 22.04 but no robot<sup>[7](https://github.com/SZURPVision/RP-26Rune)</sup>.
2. Build a practice rune. Climber (Changzhou University) spent about 1,300 RMB on its 2026 version<sup>[3](https://bbs.robomaster.com/article/1885745)</sup>.
3. On your robot, recheck camera calibration, camera-to-gimbal transform, bullet speed, system delay and mechanical offsets<sup>[7](https://github.com/SZURPVision/RP-26Rune)</sup>. The gimbal is the aiming mount.
4. Get the small rune working: detect the direction, then use the rulebook speed<sup>[7](https://github.com/SZURPVision/RP-26Rune)</sup>.
5. Set the lead time. Add firing delay, ball flight, light-up time and gimbal travel, then work out how far the rune turns in that total<sup>[8](https://github.com/Ash1104/RoboMaster2021-FOSU-AWAKENLION-OpenSource)</sup>.
6. Hold fire until the prediction settles, then fire single shots<sup>[9](https://bbs.robomaster.com/article/1942651)</sup>.
7. Add the large rune. Then pass the 2026 infantry test: each rune within 20 s, three times in a row<sup>[10](https://bbs.robomaster.com/wiki/36240299/1637654)</sup>.

## Know the 2027 targets

Check the current manual before you hard-code any of this. Rings are the plate's scoring zones, and 10 is the center.

| Item | Small rune | Large rune |
|---|---|---|
| Speed (rad/s) | Fixed π/3<sup>[4](https://bbs.robomaster.com/wiki/20204847/1969149)</sup> | While activating: a·sin(ωt) + b; a 0.780 to 1.045, ω 1.884 to 2.000, b = 2.090 - a<sup>[4](https://bbs.robomaster.com/wiki/20204847/1969149)</sup> |
| Chances | 0:00, 1:30<sup>[4](https://bbs.robomaster.com/wiki/20204847/1969149)</sup> | 3:00, 4:15, 5:30<sup>[4](https://bbs.robomaster.com/wiki/20204847/1969149)</sup> |
| Time per attempt | 20 s<sup>[4](https://bbs.robomaster.com/wiki/20204847/1969149)</sup> | 20 s<sup>[4](https://bbs.robomaster.com/wiki/20204847/1969149)</sup> |
| Hit window | One plate, 2.5 s<sup>[4](https://bbs.robomaster.com/wiki/20204847/1969149)</sup> | First plate 2.5 s, second 1 s<sup>[4](https://bbs.robomaster.com/wiki/20204847/1969149)</sup> |
| Buff | 25% defense, 45 s<sup>[4](https://bbs.robomaster.com/wiki/20204847/1969149)</sup> | 150% attack at average ring 3 or less, 300% above 9<sup>[4](https://bbs.robomaster.com/wiki/20204847/1969149)</sup> |

- Direction is random each round but constant within it, so measure it<sup>[4](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.
- After two large-rune activations, only rings 7 to 10 register<sup>[4](https://bbs.robomaster.com/wiki/20204847/1969149)</sup>.

## Choose a method for each step

PnP computes a 3D pose from image points.

| Step | Start with | Reported result | Watch out for |
|---|---|---|---|
| Find blades | Keypoint network | 7.9 ms per frame, Intel NUC13<sup>[11](https://github.com/SZURPVision/26_NNDeployment_Lib_and_Detection_Models)</sup> | Point jitter hurts PnP at 7 m<sup>[1](https://bbs.robomaster.com/article/1939101)</sup> |
| Refine points | Edge fit inside the found area<sup>[1](https://bbs.robomaster.com/article/1939101)</sup> | Claims ±3 cm distance jitter at 9 m<sup>[7](https://github.com/SZURPVision/RP-26Rune)</sup> | Hand-tuned thresholds fail when light changes<sup>[12](https://github.com/scutrobotlab/rm_vision_core)</sup> |
| Predict large rune | Fit that ignores outliers<sup>[7](https://github.com/SZURPVision/RP-26Rune)</sup> | Claims 0.02 rad mean error 0.5 s ahead<sup>[7](https://github.com/SZURPVision/RP-26Rune)</sup> | Keep a at or below 1.045, or prediction can reverse<sup>[13](https://bbs.robomaster.com/wiki/431158/43226)</sup> |

- **PnP points:** Start with four plate points. Climber got worse angles when it added the center R mark<sup>[3](https://bbs.robomaster.com/article/1885745)</sup>.
- **Large-rune fit:** Fit angle over time, not speed. Two teams found measured speed too noisy<sup>[14](https://bbs.robomaster.com/article/55220) [15](https://bbs.robomaster.com/article/9464)</sup>.

## Numbers to aim for

| Measure | Reported result or goal |
|---|---|
| Small rune time | 7 s, SuperPower (Tongji), 2026<sup>[16](../translations/strategy/gameplay/tongji-superpower-tactics-attachments-2026/tongji-superpower-tactics-attachments-2026.pdf)</sup> |
| Large rune time | 7 to 12 s, SuperPower, 2026<sup>[16](../translations/strategy/gameplay/tongji-superpower-tactics-attachments-2026/tongji-superpower-tactics-attachments-2026.pdf)</sup> |
| Average ring | SuperPower, 2026: 6 to 8 in tests, 5 to 7 in matches<sup>[16](../translations/strategy/gameplay/tongji-superpower-tactics-attachments-2026/tongji-superpower-tactics-attachments-2026.pdf)</sup> |
| Average ring goal, 2027 | 7 or better, Wandering (Hefei University of Technology, Xuancheng)<sup>[17](https://bbs.robomaster.com/wiki/86858058/1988796)</sup> |
| Aim error | 60 mm for ring 7, 15 mm for ring 10<sup>[18](https://bbs.robomaster.com/article/371982)</sup> |
| Time between frames | 5 ms gave 0.035 rad mean error, 30 ms gave 0.05<sup>[18](https://bbs.robomaster.com/article/371982)</sup> |

## Fix common failures

- **Works at home, fails in the arena.** This stopped DreamChaser (Beijing Institute of Technology) in 2026<sup>[19](../translations/team-admin/knowledge/bit-dreamchaser-team-handover-2026/bit-dreamchaser-team-handover-2026.pdf)</sup>. Replay arena video after every code change.
- **Track lost between targets.** Keep predicting through up to 200 ms of darkness<sup>[20](https://bbs.robomaster.com/article/1970801)</sup>.
- **New blade read as a speed jump.** Shift the angle and its history by the multiple of 72° closest to the prediction<sup>[21](https://bbs.robomaster.com/article/1942229)</sup>.
- **Gimbal motion read as rune motion.** Convert poses to a steady frame, such as chassis yaw<sup>[2](https://github.com/IC-Alan/HWauto_buff2026)</sup>.
- **Good prediction, low rings.** Tune the gimbal for target switches<sup>[22](https://bbs.robomaster.com/article/1938210)</sup>. Pause fire briefly after each switch<sup>[21](https://bbs.robomaster.com/article/1942229)</sup>.
- **Hits do not register.** In 2026, balls had to strike at over 12 m/s, measured straight into the plate<sup>[20](https://bbs.robomaster.com/article/1970801)</sup>.

## Read next

- **[RP-26Rune: 2026 power rune pose, prediction and auto-fire](https://github.com/SZURPVision/RP-26Rune)**: Start here: full 2026 pipeline from contour fitting to auto-fire, with a demo that needs no robot.
- **[Practice energy rune for RM2026, built for about 1,300 RMB](https://bbs.robomaster.com/article/1885745)**: Practice rune for about 1,300 RMB, plus matching detection, pose and target selection methods.
- **[NUS power rune auto-aim in Python with full English design write-up](https://github.com/nusrobomaster/PowerRune25)** `EN`: English design write-up of a complete rune auto-aim system, with Python code.
- **[Hello World RM2026 power rune aiming library (TensorRT, no ROS)](https://github.com/IC-Alan/HWauto_buff2026)**: Reusable C++ aiming library covering detection, PnP pose selection, tracking and prediction.
- **[RMUC 2027 Competition Rules Manual V1.0.0 (October 2026)](https://bbs.robomaster.com/wiki/20204847/1969149)**: Exact 2027 speeds, hit windows, ring scoring and buff tables.
- **[RuneLab: MATLAB comparison of big rune speed-fitting methods](https://github.com/SnocrashWang/RuneLab)**: MATLAB comparison of methods for fitting the large rune's changing speed.

<details><summary>Sources (22)</summary>

1. [Energy rune five-keypoint detection model with OpenVINO inference code](https://bbs.robomaster.com/article/1939101), RobotPilots (Shenzhen University), 2026
2. [Hello World RM2026 power rune aiming library (TensorRT, no ROS)](https://github.com/IC-Alan/HWauto_buff2026), Hello World (Zhejiang University), 2026
3. [Practice energy rune for RM2026, built for about 1,300 RMB](https://bbs.robomaster.com/article/1885745), Climber (Changzhou University), 2026
4. [RMUC 2027 Competition Rules Manual V1.0.0 (October 2026)](https://bbs.robomaster.com/wiki/20204847/1969149), 2026
5. [Foshan University Xingshi (Lion Dance) Team Season Summary (2024)](https://bbs.robomaster.com/article/9675), 2024
6. [RMUC 2024 Season Plan (Zhongkai Univ. of Agriculture and Engineering Singularity)](https://bbs.robomaster.com/article/9561), 2023
7. [RP-26Rune: 2026 power rune pose, prediction and auto-fire](https://github.com/SZURPVision/RP-26Rune), RobotPilots (Shenzhen University), 2026
8. [RM2021 infantry vision code: armor plates and power rune (FOSU)](https://github.com/Ash1104/RoboMaster2021-FOSU-AWAKENLION-OpenSource), Awakenlion (Foshan University), 2021
9. [RM2026 auto-aim for ground robots, outpost and power rune (rmcs_auto_aim_v2)](https://bbs.robomaster.com/article/1942651), Alliance (Nanjing University of Science and Technology), 2026
10. [RMUC 2026 infantry assessment tests](https://bbs.robomaster.com/wiki/36240299/1637654), 2026
11. [RobotPilots RM2026 vision model deployment library and detection models](https://github.com/SZURPVision/26_NNDeployment_Lib_and_Detection_Models), RobotPilots (Shenzhen University), 2026
12. [RM2025 power rune detection with multi-corner extraction (SCUT)](https://github.com/scutrobotlab/rm_vision_core), SouthChinaTiger (South China University of Technology), 2025
13. [RM2024 infantry auto-aim algorithm based on rm-vision](https://bbs.robomaster.com/wiki/431158/43226), FYT (Central South University), 2024
14. [SUSTech ARTINX Technical Report (RM2024)](https://bbs.robomaster.com/article/55220), 2024
15. [Northeast Forestry University Ares: Technical Report (2023)](https://bbs.robomaster.com/article/9464), 2023
16. [Tactics Attachments: Match Plans and Operator Training, Tongji SuperPower (RM2026)](../translations/strategy/gameplay/tongji-superpower-tactics-attachments-2026/tongji-superpower-tactics-attachments-2026.pdf), SuperPower, 2026
17. [WDR analysis of the RMUC 2027 rule changes](https://bbs.robomaster.com/wiki/86858058/1988796), Wandering (Hefei University of Technology, Xuancheng), 2027
18. [RM2024 power rune detection and angle fitting with classical vision](https://bbs.robomaster.com/article/371982), 2024
19. [Team Knowledge Handover Analysis, Beijing Institute of Technology DreamChaser (RM2026)](../translations/team-admin/knowledge/bit-dreamchaser-team-handover-2026/bit-dreamchaser-team-handover-2026.pdf), DreamChaser, 2026
20. [RMUC 2026 finals: organizer replies to team survey feedback](https://bbs.robomaster.com/article/1970801), 2026
21. [RM2026 power rune algorithm with hardware-free demo (RP-26Rune)](https://bbs.robomaster.com/article/1942229), RobotPilots (Shenzhen University), 2026
22. [RM2026 power rune aiming code with RANSAC speed-curve fitting](https://bbs.robomaster.com/article/1938210), Hello World (Zhejiang University), 2026

</details>

<sub>Written from 435 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
