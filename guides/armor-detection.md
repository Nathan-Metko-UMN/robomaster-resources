# Detecting armor plates

[Home](../README.md) › [Guides](README.md)

**In short:** Find armor plates (the robot's hit sensors) with a neural network, then refine the four corners it returns. Storm (University of Emergency Management) and TRoMaC (Taiyuan University of Technology) dropped light-bar-only detection because it kept needing retuning<sup>[1](https://bbs.robomaster.com/wiki/36418838/1670911) [2](https://bbs.robomaster.com/wiki/21498773/823534)</sup>. Start with the v5n model from RobotPilots (Shenzhen University), which outputs corners, plate number and color together<sup>[3](https://bbs.robomaster.com/article/1942761)</sup>. Keep the detector easy to replace: in 2027 the hit face is a dot-matrix screen, and its patterns will be published later ([ARC specification, page 10](https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=10)).

**Competing at ARC?** ARC does not accept an open vision pipeline that you only tuned, so write your own version and disclose the source ([rules](arc-open-designs.md)).

## Pick a detector: network plus corner refinement

Light bars are the glowing strips on both sides of a plate.

| Option | Choose it when | Reported numbers | Watch out for |
|---|---|---|---|
| Light-bar matching | Weak computer, steady light | 2 ms or less; over 95% in clean scenes, 70% or less in complex ones<sup>[1](https://bbs.robomaster.com/wiki/36418838/1670911)</sup> | One hidden bar: 0% found in a synthetic test<sup>[5](https://github.com/Yakap168/rm-vision-autoaim)</sup> |
| Network only | You need a quick first version | 3-5 ms on CPU; at least 85% in complex scenes<sup>[1](https://bbs.robomaster.com/wiki/36418838/1670911)</sup> | Corners 1-3 px off, about 2-6 cm at 2 m<sup>[6](https://github.com/qzxkgin/camera-pnp-kalman)</sup> |
| Network plus refinement | Default for auto-aim | Position jitter fell from 0.558 to 0.113 m on one video<sup>[6](https://github.com/qzxkgin/camera-pnp-kalman)</sup> | Motion blur: fall back to network corners<sup>[7](https://bbs.robomaster.com/wiki/49406239/1942860)</sup> |

RobotPilots offers two models:

- **v5n-20250725:** start here. It is faster, but may mistake your own exchange station (a field structure) for armor<sup>[3](https://bbs.robomaster.com/article/1942761)</sup>.
- **v8n-20260726:** better at image edges and outposts, but does not recognize robot number 5 or purple plates<sup>[3](https://bbs.robomaster.com/article/1942761)</sup>.

## Build it in seven steps

1. **Calibrate the camera.** Ignoring lens distortion shifted yaw by 0.80 degrees near the image edge in one test<sup>[8](https://github.com/ForgettingOfLove/rm-vision-recruit-LiuYongrong)</sup>.
2. **Set exposure.** Start at 2 ms and raise gain only if the image stays too dark, because gain adds noise ([details](cameras-calibration.md#fix-the-exposure-first-then-the-rest)). RobotPilots recommends low exposure with high gain for its 2024 model<sup>[9](https://github.com/broalantaps/RobotDetectionModel)</sup>. Raise exposure if bars are cut off or numbers vanish; lower it if the image blurs<sup>[10](../translations/vision/auto-aim/hust-langya-vision-tuning-2022/hust-langya-vision-tuning-2022.pdf) [11](https://bbs.robomaster.com/wiki/86858058/1988791)</sup>.
3. **Run the model.** Save its corners, number and color for each plate.
4. **Refine the corners.** Use the ends of each bar's long axis, not its highest and lowest points<sup>[8](https://github.com/ForgettingOfLove/rm-vision-recruit-LiuYongrong)</sup>.
5. **Sort the corners by position.** A wrong order gives mirrored poses with believable distances<sup>[6](https://github.com/qzxkgin/camera-pnp-kalman)</sup>.
6. **Solve the pose.** PnP turns the four corners into position and angle, but a flat plate has two solutions. Get both with OpenCV's `SOLVEPNP_IPPE`, then keep the one that fits the corners and the last frame best<sup>[6](https://github.com/qzxkgin/camera-pnp-kalman)</sup>.
7. **Confirm before locking.** Require three detections in a row, since false ones usually last one frame<sup>[9](https://github.com/broalantaps/RobotDetectionModel)</sup>.

## Test against these numbers

- **Speed:** above 90 frames per second, as Storm reports for 2026<sup>[1](https://bbs.robomaster.com/wiki/36418838/1670911)</sup>.
- **Detection:** 95% at 2 and 3 m. Purdue met this in 2024-2025 but had not reached 90% at 5 m<sup>[12](https://github.com/PurdueRM/auto-aiming)</sup>.
- **Range:** stable to 7 m and usable accuracy within 5 m, reported by Reborn (University of Science and Technology Beijing) in 2024<sup>[13](https://github.com/RebornVision/Reborn-Vision-2024-armor-Inference)</sup>.
- **Corners:** as close to exact as you can get. At about 3 m, one pixel of error on a small plate means 0.06-0.08 m of depth uncertainty<sup>[14](https://github.com/SecrificeYuan/202612-robomaster-vision)</sup>.

Test still, spinning, angled and dimmed plates. Compare the output with tape-measured distances, because a good corner fit does not prove the distance is right<sup>[15](https://github.com/LyuxuanChen/RoboMaster-Vision)</sup>.

## Fix common problems

| Problem | Fix |
|---|---|
| No targets, or the wrong side | Check the enemy color setting and color numbering<sup>[16](https://github.com/ranxi0221/autoaim-tasks) [17](https://seu-cx-rm-solaris.github.io/solaris-blog-rm-seu-cxxy/posts/autoaim-00-overview/)</sup> |
| Distance about 10 cm short | Give PnP the light-bar rectangle, about 140x59 mm on small plates, not the plate size<sup>[18](https://github.com/helioose/robomaster-autonomous-aiming)</sup> |
| Target switches when a hit plate blinks | Accept unlit plates for a few frames<sup>[19](https://bbs.robomaster.com/article/9046)</sup> |
| Matching pairs bars from neighboring plates | Limit top offset to 0.5 bar length<sup>[20](https://github.com/brj-boss/rm-vision-recruit-brj)</sup> |
| Building lights look like armor | Require digit pixels between the bars<sup>[21](https://github.com/ShiinaMahiur/rm_evaluation_cjl)</sup> |
| Bars look white, so color checks fail | Threshold brightness, then compare red and blue sums<sup>[22](https://bbs.robomaster.com/article/9454) [23](https://github.com/pcpengchang/vision-code)</sup> |

## Prepare for 2027 plates

- The ARC specification still mentions side lights on two edges of the armor module ([page 44](https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Robot_Building_Specifications.pdf#page=44)). RCS (Xiamen University) expects none and plans to redo detection and PnP but keep its tracking structure<sup>[4](https://bbs.robomaster.com/wiki/79252748/1977029)</sup>.
- Plan to label new images, because a network can fail when the plate pattern changes<sup>[24](../translations/mechanical/infantry/hfut-sky-team-infantry-report-2022/hfut-sky-team-infantry-report-2022.pdf)</sup>.
- Do not rely on early dot-matrix code: one 2026 project used placeholder patterns and is untested on real displays<sup>[25](https://github.com/tedgamer-hub/robomaster-dot-matrix-vision)</sup>.

## Read next

- **[NNdeployment: C++ inference library and armor plate models](https://bbs.robomaster.com/article/1942761)**: Start here: RobotPilots' two open armor models, with input and output layouts, class tables and stated weaknesses.
- **[Northstar CV course: armor plate detection from scratch in seven exercises](https://github.com/Northstar-Advanced-Robotics/Northstar-CV-Learning)** `EN`: English course from Northstar (University of Minnesota): build plate detection from scratch in seven exercises.
- **[Offline armor plate detection and PnP pipeline in Python (ONNX)](https://github.com/LyuxuanChen/RoboMaster-Vision)** `EN`: English Python pipeline that runs offline: ONNX plate detection, PnP and pose checks, with honest limits.
- **[Python demo: camera calibration, armor plate PnP and Kalman prediction](https://github.com/qzxkgin/camera-pnp-kalman)**: Demo code for calibration, corner refinement, PnP and Kalman prediction, with before-and-after numbers.
- **[WDR recruit assessment: auto-aim pipeline tested in Daedalus](https://github.com/ShiinaMahiur/rm_evaluation_cjl)**: Compares light-bar matching with YOLOv8n in a simulator, with thresholds, timing and failure cases.
- **[Tongji SuperPower 2025 auto-aim: full C++ framework with MPC trajectory planner](https://github.com/TongjiSuperPower/sp_vision_25)**: Tongji's full 2025 C++ auto-aim code, which uses open four-point armor models; read it once the basics work.

<details><summary>Sources (25)</summary>

1. [Storm RM2026 sentry: design trade-offs for a tunnel-capable folding robot](https://bbs.robomaster.com/wiki/36418838/1670911), Storm (University of Emergency Management), 2026
2. [Infantry design trade study: swerve, wheel-legged or omni with step lift](https://bbs.robomaster.com/wiki/21498773/823534), TRoMaC (Taiyuan University of Technology), 2026
3. [NNdeployment: C++ inference library and armor plate models](https://bbs.robomaster.com/article/1942761), RobotPilots (Shenzhen University), 2026
4. [RCS 2027 infantry design: comparing ways to fit through the tunnel](https://bbs.robomaster.com/wiki/79252748/1977029), RCS (Xiamen University), 2027
5. [Auto-aim and power rune pipeline tested in the Daedalus simulator](https://github.com/Yakap168/rm-vision-autoaim), 2026
6. [Python demo: camera calibration, armor plate PnP and Kalman prediction](https://github.com/qzxkgin/camera-pnp-kalman), 2027
7. [RM2026 hero auto-aim: classic vision plus YOLO with yaw refinement](https://bbs.robomaster.com/wiki/49406239/1942860), RoboPioneers (China University of Petroleum, East China), 2026
8. [Worked vision recruiting test: calibration, armor detection, PnP, Kalman](https://github.com/ForgettingOfLove/rm-vision-recruit-LiuYongrong), MountainForge (Zhejiang University of Science and Technology), 2027
9. [RobotPilots armor plate detection model (YOLOv5 keypoints, ONNX)](https://github.com/broalantaps/RobotDetectionModel), RobotPilots (Shenzhen University), 2024
10. [Vision Group Tuning Guide, HUST Team Langya (2022)](../translations/vision/auto-aim/hust-langya-vision-tuning-2022/hust-langya-vision-tuning-2022.pdf), 2022
11. [WDR 2027 infantry design: tunnel-passing and wheel-legged robots](https://bbs.robomaster.com/wiki/86858058/1988791), Wandering (Hefei University of Technology, Xuancheng), 2027
12. [Purdue auto-aiming suite for ROS 2 and Jetson Orin](https://github.com/PurdueRM/auto-aiming), Purdue RoboMaster Club (Purdue University), 2025
13. [USTB Reborn 2024 armor plate inference in C++ with OpenVINO](https://github.com/RebornVision/Reborn-Vision-2024-armor-Inference), Reborn (University of Science and Technology Beijing), 2024
14. [Outpost rotation estimator with causal distance filter](https://github.com/SecrificeYuan/202612-robomaster-vision), 2026
15. [Offline armor plate detection and PnP pipeline in Python (ONNX)](https://github.com/LyuxuanChen/RoboMaster-Vision), 2026
16. [autoaim-tasks: summer auto-aim practice project based on sp_vision_25](https://github.com/ranxi0221/autoaim-tasks), 2026
17. [Module-by-module walkthrough of Tongji's sp_vision_25 infantry auto-aim code](https://seu-cx-rm-solaris.github.io/solaris-blog-rm-seu-cxxy/posts/autoaim-00-overview/), Solaris (Southeast University Chengxian College), 2025
18. [Auto-aim pipeline tested in a Bevy simulator, with written design notes](https://github.com/helioose/robomaster-autonomous-aiming), YueLu (Hunan University), 2026
19. [Shenyang Aerospace University TUP Team Technical Report (RMUC 2022)](https://bbs.robomaster.com/article/9046), 2022
20. [MountainForge 2027 vision recruit task: calibration, armor detection and Kalman prediction](https://github.com/brj-boss/rm-vision-recruit-brj), MountainForge (Zhejiang University of Science and Technology), 2027
21. [WDR recruit assessment: auto-aim pipeline tested in Daedalus](https://github.com/ShiinaMahiur/rm_evaluation_cjl), Wandering (Hefei University of Technology, Xuancheng), 2027
22. [SCNU PIONEER: Infantry Robot Technical Report (2023)](https://bbs.robomaster.com/article/9454), 2023
23. [Dongguan University of Technology 2023 auto-aim framework](https://github.com/pcpengchang/vision-code), ACE (Dongguan University of Technology), 2023
24. [Infantry Robot Technical Report, Hefei University of Technology SKY Team (2022 Season)](../translations/mechanical/infantry/hfut-sky-team-infantry-report-2022/hfut-sky-team-infantry-report-2022.pdf), SKY Team, 2025
25. [Dot-matrix armor display detection experiment based on sp_vision_25](https://github.com/tedgamer-hub/robomaster-dot-matrix-vision), 2026

</details>

<sub>Written from 462 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
