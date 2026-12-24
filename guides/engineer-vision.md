# Vision for the engineer robot

[Home](../README.md) › [Guides](README.md)

**In short:** To line up the arm with the RM2026 technology core (the station where the engineer robot assembles energy units), use one RGB camera and a network that finds 12 keypoints, meaning fixed points on the target. PnP then turns those points into a pose: position plus rotation<sup>[1](../translations/vision/engineer-vision/hkust-enterprize-engineer-assembly-2026/hkust-enterprize-engineer-assembly-2026.pdf) [2](../translations/team-admin/knowledge/bit-dreamchaser-team-handover-2026/bit-dreamchaser-team-handover-2026.pdf)</sup>. Start from the data and models published by ENTERPRIZE (HKUST), which DreamChaser (BIT) used at the 2026 nationals<sup>[3](https://github.com/hkustenterprize/RM2026-Engineer-Assembly-Algorithm) [4](https://bbs.robomaster.com/article/1940784)</sup>. Keep a manual mode, and leave automatic pickup for later: TARS Go (Jilin University) never proved its version in a 2026 match<sup>[5](https://bbs.robomaster.com/article/1970703)</sup>.

## Build station alignment in seven steps

1. **Pick a wide lens.** SuperPower (Tongji) uses 2.8 mm because a 6 mm lens could crop the core up close<sup>[6](https://bbs.robomaster.com/wiki/36312070/1638379)</sup>.
2. **Run HKUST's models on your camera.** One finds the station, and the other finds keypoints inside that crop. Both were trained on synthetic data, so check them on a real or self-built core<sup>[3](https://github.com/hkustenterprize/RM2026-Engineer-Assembly-Algorithm)</sup>.
3. **Calibrate camera to arm.** DreamChaser's code gives millimeters as seen from the camera, so convert to meters from the arm base<sup>[7](https://github.com/Daisy2048/RM2027-Engineering-Vision-MoveIt2)</sup>.
4. **Drop weak detections, then smooth.** DreamChaser keeps confidence of at least 0.9 and averages keypoints over 3 frames<sup>[8](https://github.com/luvlife4/BIT_RM_eng_vision)</sup>.
5. **Solve PnP with RANSAC**, which ignores points that do not fit. DreamChaser allows 3.5 px of error and needs at least 4 good points<sup>[8](https://github.com/luvlife4/BIT_RM_eng_vision)</sup>.
6. **Reject impossible poses.** South China Tiger (SCUT) rejects corner angles outside 40 to 130 degrees and results identical to the last frame<sup>[9](https://bbs.robomaster.com/wiki/13136008/637002)</sup>.
7. **Stop short, then push.** In 2023, South China Tiger stopped the ore 20 cm away and pushed it in on a second key press<sup>[10](https://github.com/Alen-Zeng/StationLinearPath)</sup>.

## Test accuracy before the arm moves

- **Good:** 2 mm average error at 500 mm (South China Tiger, 2023)<sup>[11](https://bbs.robomaster.com/article/9478)</sup>.
- **Borderline:** 1 to 2 cm. ARTINX (SUSTech) accepted about 1.2 cm and 4 degrees for level 3 exchange in 2023, but another team gave up at 1 to 2 cm<sup>[12](https://bbs.robomaster.com/article/9342) [13](https://bbs.robomaster.com/article/9485)</sup>.
- **Stable:** NYU Ultraviolet's demo arm moves only after five frames in a row agree<sup>[14](https://github.com/Wafleem/viam-natural-lang-pick-place)</sup>.
- **Faster than a person:** Chang'an University's trained operator did level 3 exchanges in under 20 s without vision in 2023<sup>[15](https://bbs.robomaster.com/article/9378)</sup>.

Frame rate matters less, because the station is mostly static<sup>[1](../translations/vision/engineer-vision/hkust-enterprize-engineer-assembly-2026/hkust-enterprize-engineer-assembly-2026.pdf)</sup>. Results from 2025 and earlier are for ore and the old exchange station, so reuse the methods, not the limits. Check the current manual for target shapes and positions.

## Switch methods only for a clear reason

| Method | Choose it when | Reported numbers | Watch out for |
|---|---|---|---|
| Keypoints + PnP | Station; the default | About 3,600 yuan<sup>[16](https://bbs.robomaster.com/wiki/28979283/1297379)</sup> | Hidden points; spread keypoints widely<sup>[16](https://bbs.robomaster.com/wiki/28979283/1297379) [1](../translations/vision/engineer-vision/hkust-enterprize-engineer-assembly-2026/hkust-enterprize-engineer-assembly-2026.pdf)</sup> |
| OpenCV contours + PnP | Stable light, CPU only<sup>[17](https://bbs.robomaster.com/wiki/20260548/809642)</sup> | Within 5 ms per frame<sup>[9](https://bbs.robomaster.com/wiki/13136008/637002)</sup> | Blocked light bars, steep angles<sup>[9](https://bbs.robomaster.com/wiki/13136008/637002) [17](https://bbs.robomaster.com/wiki/20260548/809642)</sup> |
| Matching depth camera points to a 3D model | Energy units | Over 90% of the full cloud is background<sup>[5](https://bbs.robomaster.com/article/1970703)</sup> | Poses flipped 180 degrees<sup>[5](https://bbs.robomaster.com/article/1970703)</sup> |
| FoundationPose (needs a CAD model or photos, no retraining)<sup>[18](https://github.com/NVlabs/FoundationPose)</sup> | Energy units, strong GPU<sup>[19](https://bbs.robomaster.com/article/1893539)</sup> | Under 5 s to a pose<sup>[5](https://bbs.robomaster.com/article/1970703)</sup> | Only moderate speed on typical onboard computers<sup>[5](https://bbs.robomaster.com/article/1970703)</sup> |

Test a depth camera at your closest working distance first. DreamChaser's gave sparse, noisy points there, so the team dropped it<sup>[2](../translations/team-admin/knowledge/bit-dreamchaser-team-handover-2026/bit-dreamchaser-team-handover-2026.pdf)</sup>.

## Add energy unit pickup in stages

1. **Assist the operator.** Add the vision command to the operator's input, as Chongshi (WUST) did in 2021, so the operator can still correct it<sup>[20](https://github.com/lukehugh/wust_engineer_robot_ws)</sup>.
2. **Estimate the pose.** TARS Go crops the depth points with a detection box, then matches them to a model<sup>[5](https://bbs.robomaster.com/article/1970703)</sup>.
3. **Track only if needed.** RCIA (Shenzhen Polytechnic) gets the first pose from FoundationPose, then uses M3T, a tracker that runs on weaker hardware<sup>[19](https://bbs.robomaster.com/article/1893539)</sup>.
4. **Watch for lost tracks.** M3T cannot tell when it is lost, so score several frames and restart it when the score is poor<sup>[19](https://bbs.robomaster.com/article/1893539)</sup>.

## Avoid these match-day failures

- **No manual backup.** South China Tiger's vision aid failed in about half of its national rounds, so practice both modes<sup>[21](https://bbs.robomaster.com/article/636995)</sup>.
- **Arm moves unasked.** Wait for a key press, and time out the vision link after about 100 ms, as one 2026 arm does<sup>[22](https://github.com/Apocalypse-Faiz/Robomaster-Engineer_26)</sup>.
- **Trusting raw depth in the final push.** CUBOT's (CUMT) depth values jumped even after filtering, and ore scraped the slot<sup>[23](https://bbs.robomaster.com/wiki/91166/814277)</sup>.
- **Assuming the piece is centered.** CUBOT did not measure its offset on the suction cup and hit slot edges<sup>[23](https://bbs.robomaster.com/wiki/91166/814277)</sup>.
- **Late integration.** Chongshi's aid went unused at its 2021 regional because the control link was incomplete<sup>[24](https://bbs.robomaster.com/article/8443)</sup>.

## Read next

- **[RM2026 engineer semi-automatic energy unit assembly: vision, planning and simulation](https://github.com/hkustenterprize/RM2026-Engineer-Assembly-Algorithm)** `EN`: Start here: English repository with the synthetic dataset, trained models, and planning and simulation code for RM2026 assembly.
- **[RM2026 Engineer Robot Assembly Algorithm (HKUST, ENTERPRIZE)](../translations/vision/engineer-vision/hkust-enterprize-engineer-assembly-2026/hkust-enterprize-engineer-assembly-2026.pdf)** `EN`: Read next: English explanation of HKUST's keypoint choice, two-stage detection and pose solver.
- **[RM2026 engineer vision: dual-target keypoint detection and PnP on ROS 2](https://github.com/luvlife4/BIT_RM_eng_vision)**: DreamChaser's RM2026 vision code, with solver settings and the serial link to the robot controller.
- **[Engineer robot vision: Tech Core pose from keypoints and PnP, or point clouds](https://bbs.robomaster.com/article/1940784)**: Compares the three technology core methods DreamChaser tried and explains why keypoints went to nationals.
- **[Engineer energy unit pose from YOLO crops and point cloud matching](https://bbs.robomaster.com/article/1970703)**: For pickup: point cloud matching for energy units, with background filtering and the 180-degree flip fix.
- **[RM2026 energy unit 6DoF pose detection and tracking](https://bbs.robomaster.com/article/1893539)**: For pickup with tracking: how to detect a lost energy unit track and restart it.

<details><summary>Sources (24)</summary>

1. [RM2026 Engineer Robot Assembly Algorithm (HKUST, ENTERPRIZE)](../translations/vision/engineer-vision/hkust-enterprize-engineer-assembly-2026/hkust-enterprize-engineer-assembly-2026.pdf), ENTERPRIZE, 2026
2. [Team Knowledge Handover Analysis, Beijing Institute of Technology DreamChaser (RM2026)](../translations/team-admin/knowledge/bit-dreamchaser-team-handover-2026/bit-dreamchaser-team-handover-2026.pdf), DreamChaser, 2026
3. [RM2026 engineer semi-automatic energy unit assembly: vision, planning and simulation](https://github.com/hkustenterprize/RM2026-Engineer-Assembly-Algorithm), ENTERPRIZE (Hong Kong University of Science and Technology), 2026
4. [Engineer robot vision: Tech Core pose from keypoints and PnP, or point clouds](https://bbs.robomaster.com/article/1940784), DreamChaser (Beijing Institute of Technology), 2026
5. [Engineer energy unit pose from YOLO crops and point cloud matching](https://bbs.robomaster.com/article/1970703), TARS Go (Jilin University), 2026
6. [RM2026 engineer arm control: dual-loop PID, feedforward and tuning](https://bbs.robomaster.com/wiki/36312070/1638379), SuperPower (Tongji University), 2026
7. [RM2027 engineer arm: vision-guided planning with ROS 2 and MoveIt 2](https://github.com/Daisy2048/RM2027-Engineering-Vision-MoveIt2), 2027
8. [RM2026 engineer vision: dual-target keypoint detection and PnP on ROS 2](https://github.com/luvlife4/BIT_RM_eng_vision), Dream Chaser (Beijing Institute of Technology), 2026
9. [RM2025 engineer vision and motion planning with ROS and MoveIt](https://bbs.robomaster.com/wiki/13136008/637002), South China Tiger (South China University of Technology), 2025
10. [StationLinearPath: vision-guided ore exchange path solver for engineer arms](https://github.com/Alen-Zeng/StationLinearPath), South China Tiger (South China University of Technology), 2023
11. [SCUT South China Tiger RM2023 Engineer Robot Vision Notes](https://bbs.robomaster.com/article/9478), 2023
12. [SUSTech ARTINX RM2023 Engineer Robot Full Technical Report](https://bbs.robomaster.com/article/9342), 2023
13. [Six-Axis Arm Engineer Robot Technical Report, RM2023 (Zhejiang University Hello World)](https://bbs.robomaster.com/article/9485), 2023
14. [NYU Ultraviolet voice-driven pick and place of a RoboMaster cube (Viam hackathon)](https://github.com/Wafleem/viam-natural-lang-pick-place), Ultraviolet (New York University), 2026
15. [RM2023 Season Review (Chang'an University VGD)](https://bbs.robomaster.com/article/9378), 2023
16. [TARS Go 2026 engineer robot design options: swerve vs wheeled robot-dog chassis](https://bbs.robomaster.com/wiki/28979283/1297379), TARS Go (Jilin University), 2026
17. [Exchange station pose detection for engineer robots](https://bbs.robomaster.com/wiki/20260548/809642), ARTINX (Southern University of Science and Technology), 2025
18. [FoundationPose: 6D pose estimation and tracking of new objects](https://github.com/NVlabs/FoundationPose), 2026
19. [RM2026 energy unit 6DoF pose detection and tracking](https://bbs.robomaster.com/article/1893539), RCIA (Shenzhen Polytechnic University), 2026
20. [WUST engineer robot code for the 2021 ore mining technical challenge](https://github.com/lukehugh/wust_engineer_robot_ws), Chongshi (Wuhan University of Science and Technology), 2021
21. [(注意)请在文末设置参考文献](https://bbs.robomaster.com/article/636995), SouthChinaTiger, 2025
22. [RoboMaster Engineer 26: 7-joint arm control firmware with gravity compensation](https://github.com/Apocalypse-Faiz/Robomaster-Engineer_26), 2026
23. [CUBOT engineer arm and wheel-legged jump control report](https://bbs.robomaster.com/wiki/91166/814277), CUBOT (China University of Mining and Technology), 2025
24. [Wuhan University of Science and Technology Chongshi Team RM2021 Season Summary](https://bbs.robomaster.com/article/8443), 2021

</details>

<sub>Written from 213 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
