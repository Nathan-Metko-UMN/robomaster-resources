# Cameras, lenses and calibration

[Home](../README.md) › [Guides](README.md)

**In short:** Many teams in our sources use the Hikrobot (Hikvision) MV-CS016-10UC, a USB 3.0 camera with 1440x1080 pixels and up to about 249 fps<sup>[1](https://bbs.robomaster.com/wiki/79476243/2198835) [2](https://bbs.robomaster.com/wiki/87269098/1999512) [3](https://github.com/Gungnir-01/YC_vision)</sup>. Start with that camera, a 6 mm lens and a fixed 2 ms exposure<sup>[2](https://bbs.robomaster.com/wiki/87269098/1999512) [3](https://github.com/Gungnir-01/YC_vision)</sup>. Lock the lens, calibrate with tilted views, then compare computed distances with a tape measure. A low calibration error alone does not prove that distances are right<sup>[4](https://github.com/ForgettingOfLove/rm-vision-recruit-LiuYongrong)</sup>.

## Start with 6 mm, go longer for range

A longer lens sees farther but covers a narrower view. If you buy another camera, choose a global shutter: it exposes all rows at once, so fast targets do not skew<sup>[5](https://github.com/pym96/MA_training)</sup>.

| Lens | Choose it for | Teams and numbers | Watch out for |
|---|---|---|---|
| 5 mm | Close fights | HERO (HIT Weihai), 2027<sup>[6](https://bbs.robomaster.com/wiki/86243714/1988277)</sup>; RoboWalker (USTC) claims 0.4-10 m<sup>[7](https://bbs.robomaster.com/wiki/19000946/780418)</sup> | Fewer pixels on far targets |
| 6 mm | First build, standard robots | COD (USTL), 2027<sup>[2](https://bbs.robomaster.com/wiki/87269098/1999512)</sup>; view about 45 x 35 degrees<sup>[3](https://github.com/Gungnir-01/YC_vision)</sup> | HERO's one-camera sentry often missed targets while scanning<sup>[8](https://bbs.robomaster.com/wiki/29222608/1315461)</sup> |
| 8 mm | Sentry (autonomous robot), longer range | HERO, 2027<sup>[9](https://bbs.robomaster.com/wiki/86243714/1988347)</sup>; T-UP (Shenyang Aerospace), 2022: 0-7 m<sup>[10](https://github.com/tup-robomaster/TUP-InfantryVision-2022)</sup> | Poor view of the distant base<sup>[11](https://bbs.robomaster.com/article/1936344)</sup> |
| 12 mm | Power rune (rotating target) | FYT (Central South) uses 8 or 12 mm<sup>[12](https://github.com/CSU-FYT-Vision/Vision-Tutorial)</sup> | WDR (HFUT Xuancheng) planned 8 mm for 2026 to keep close targets in view<sup>[13](https://bbs.robomaster.com/wiki/22675807/972948)</sup> |
| 25 mm | Hero (large-ball robot) at range | TRoMaC (Taiyuan), 2024: clear armor plates at 3-11 m<sup>[14](https://bbs.robomaster.com/wiki/469355/43605)</sup> | Narrow view |
| 35 mm or more | Video for hero lob shots | The Great Lakes, 2026: 60 fps, 10 ms or more<sup>[15](../translations/embedded/referee-ui/great-lakes-hero-video-link-2026/great-lakes-hero-video-link-2026.pdf)</sup> | Not auto-aim settings |

Get one camera working before adding a second for another range, as QiDian (Zhongkai) did in 2026<sup>[16](https://bbs.robomaster.com/article/1938357)</sup>. Check the current manual before fixing camera positions.

## Fix the exposure first, then the rest

1. **Exposure:** start at 2 ms. In one test, halos merged with the armor's light bars at 3 ms but not at 2 ms<sup>[17](https://github.com/3TDOVE/week5)</sup>. Neural detectors usually need somewhat more than light-bar matching<sup>[5](https://github.com/pym96/MA_training)</sup>.
2. **Gain (signal boost):** raise it only if exposure cannot give enough brightness, because it adds noise<sup>[18](https://github.com/Finlenco/XJTU-RMV-Task04)</sup>.
3. **Auto modes:** turn off auto exposure and auto white balance<sup>[19](https://github.com/Zerius486/vernier)</sup>.
4. **Arena light:** it varies, so make exposure quick to change on site<sup>[20](https://bbs.robomaster.com/wiki/49406239/1942860) [21](https://bbs.robomaster.com/article/4470)</sup>.
5. **Image format:** send raw BayerRG8 to save USB bandwidth<sup>[3](https://github.com/Gungnir-01/YC_vision)</sup>. Convert it with OpenCV: SuperPower (Tongji) went from about 120 to 250 fps by dropping the Hikvision function<sup>[22](https://bbs.robomaster.com/wiki/9302731/643710)</sup>.
6. **Delay:** set the grab strategy to LatestImagesOnly, so old frames do not queue up<sup>[23](https://github.com/not-Coo/hikrobot_mvs_ws)</sup>.

## Calibrate in this order

1. Open the aperture fully, focus on armor numbers 2-6 m away, and lock both rings<sup>[24](../translations/vision/auto-aim/hust-langya-vision-tuning-2022/hust-langya-vision-tuning-2022.pdf) [25](https://github.com/pcpengchang/vision-code)</sup>.
2. Print the chessboard at 100% scale, mount it on stiff board, and measure the squares<sup>[26](https://github.com/explorer-exe-bilibili/rm_cube_vision) [27](https://github.com/zhuge-Tom/RDK)</sup>.
3. Take 15-25 sharp images at the resolution you will use in matches. Cover the center, corners, several distances and tilts up to 30 degrees<sup>[28](https://github.com/qzxkgin/camera-pnp-kalman)</sup>.
4. Check reprojection error (corner mismatch in pixels). Below 0.5 px is good; above 1 px, retake the images<sup>[28](https://github.com/qzxkgin/camera-pnp-kalman)</sup>.
5. Do hand-eye calibration, which finds the camera's pose on the gimbal. Fix the board and chassis, move the gimbal at least ±30° yaw and ±15° pitch, and save images only after it stops<sup>[29](https://github.com/ZHT-1214/sp_vision_25-main-plus)</sup>.
6. Check the resulting camera position with a ruler, because it is often less reliable than the rotation<sup>[29](https://github.com/ZHT-1214/sp_vision_25-main-plus) [30](https://github.com/Ryon-droid/Climber_Vision_2027)</sup>.
7. Shake the gimbal while viewing a still target. Adjust the time offset between camera and IMU (motion sensor) until estimated target speed stays near zero<sup>[31](https://github.com/hhhhhhhmer/sp_vision_25_rbclone)</sup>.

## Test before you trust it

- **Distance:** compare computed and real distance at 1.5, 3, 5 and 7 m<sup>[32](https://github.com/QDU-VRobot/AUTO-Aming-system)</sup>. Aim for about 2% error; 4% is rather large<sup>[33](https://github.com/QHaoooLG/Robomaster_QIQI)</sup>.
- **USB link:** on Linux, confirm that `lsusb` shows 5000M<sup>[34](https://bbs.robomaster.com/wiki/79476243/2198823)</sup>. Then capture at full frame rate and watch for dropouts<sup>[34](https://bbs.robomaster.com/wiki/79476243/2198823) [35](https://bbs.robomaster.com/wiki/5433786/352867)</sup>.

## If something is wrong

- **Low calibration error, wrong focal length:** add tilted, rotated and corner views<sup>[36](https://github.com/brj-boss/rm-vision-recruit-brj)</sup>.
- **Distances off by a constant ratio:** check target size, print scale and entered square size<sup>[26](https://github.com/explorer-exe-bilibili/rm_cube_vision)</sup>.
- **Camera, lens or resolution changed:** recalibrate<sup>[37](https://github.com/HUANGZHENXUAN123/vision-recruitment)</sup>.
- **Calibration shifts:** stiffen the mount. HKUST uses 4 mm carbon plate<sup>[38](https://bbs.robomaster.com/article/764738)</sup>.
- **Two cameras drop frames:** use different USB controllers<sup>[15](../translations/embedded/referee-ui/great-lakes-hero-video-link-2026/great-lakes-hero-video-link-2026.pdf)</sup>.
- **Red and blue swapped:** BayerGB8 needs OpenCV's `COLOR_BayerGR2BGR`<sup>[23](https://github.com/not-Coo/hikrobot_mvs_ws)</sup>.
- **Camera in `lsusb` but not in software:** add a udev (Linux device permission) rule<sup>[39](https://github.com/Alliance-Algorithm/ros2-hikcamera)</sup>.

## Read next

- **[Vision Group Tuning Guide, HUST Team Langya (2022)](../translations/vision/auto-aim/hust-langya-vision-tuning-2022/hust-langya-vision-tuning-2022.pdf)** `EN`: Start here: English tuning guide with the focus and aperture checks to do before mounting the camera.
- **[Honglong auto-aim: reworked Tongji sp_vision_25 with TinyMPC planner](https://github.com/ZHT-1214/sp_vision_25-main-plus)**: Detailed calibration steps: image coverage, gimbal angles, ruler check and fine adjustment.
- **[Camera, hand-eye and time-offset calibration toolkit with browser workbench](https://github.com/QYG-Vision/QYG-open-cv-calibration)**: Toolkit for camera, hand-eye and camera-IMU time calibration, with a separate validation step.
- **[MountainForge 2027 vision recruit task: calibration, armor detection and Kalman prediction](https://github.com/brj-boss/rm-vision-recruit-brj)**: Experiments with numbers showing how bad image sets give wrong results despite low error.
- **[Python and C++ wrapper for Hikrobot industrial cameras](https://github.com/not-Coo/hikrobot_mvs_ws)**: Hikrobot Python and C++ wrapper that explains grab strategies and Bayer color naming.
- **[Illini 2026 vision: Tongji auto-aim ported to Jetson and TensorRT](https://github.com/illini-robomaster/iRM_Vision_2026)** `EN`: English code from a US team, with MindVision camera setup and USB 2.0 limits.

<details><summary>Sources (39)</summary>

1. [RM2027 tunnel-crossing sentry design with roll-folding gimbal](https://bbs.robomaster.com/wiki/79476243/2198835), SuperPower (Tongji University), 2027
2. [Wheel-legged infantry design options for 2027](https://bbs.robomaster.com/wiki/87269098/1999512), COD (University of Science and Technology Liaoning), 2027
3. [YC_vision: shared infantry and sentry auto-aim that runs without hardware](https://github.com/Gungnir-01/YC_vision), Y-Crane (Wuhan Donghu University), 2026
4. [Worked vision recruiting test: calibration, armor detection, PnP, Kalman](https://github.com/ForgettingOfLove/rm-vision-recruit-LiuYongrong), MountainForge (Zhejiang University of Science and Technology), 2027
5. [Hunan University Yuelu 2022: introduction to computer vision and the RoboMaster vision group](https://github.com/pym96/MA_training), 2024
6. [HERO 2027 infantry technical design and parts selection](https://bbs.robomaster.com/wiki/86243714/1988277), HERO (Harbin Institute of Technology, Weihai), 2027
7. [Sentry chassis control with two swerve and two omni wheels](https://bbs.robomaster.com/wiki/19000946/780418), RoboWalker (University of Science and Technology of China), 2025
8. [HERO 2026 sentry development plan: LiDAR and wheel odometry localization](https://bbs.robomaster.com/wiki/29222608/1315461), HERO (Harbin Institute of Technology, Weihai), 2026
9. [HERO 2027 tunnel-passing sentry technical design](https://bbs.robomaster.com/wiki/86243714/1988347), HERO (Harbin Institute of Technology, Weihai), 2027
10. [T-UP 2022 infantry vision: auto-aim, anti-spin and power rune](https://github.com/tup-robomaster/TUP-InfantryVision-2022), T-UP (Shenyang Aerospace University), 2022
11. [Aurora RM2026 hero custom client with dual video feeds](https://bbs.robomaster.com/article/1936344), Aurora (Jiangsu University), 2026
12. [CSU FYT Vision Training 7: Computer Vision for RoboMaster (2024 season)](https://github.com/CSU-FYT-Vision/Vision-Tutorial), 2023
13. [WDR 2026 sentry design choices: chassis comparison and dual-yaw gimbal](https://bbs.robomaster.com/wiki/22675807/972948), WDR (Hefei University of Technology, Xuancheng), 2026
14. [TRoMaC RM2024 hero design chapter: shooter, feed, gimbal and chassis](https://bbs.robomaster.com/wiki/469355/43605), TRoMaC (Taiyuan University of Technology), 2024
15. [RM2026 Hero Deployment Mode Video Link (The Great Lakes)](../translations/embedded/referee-ui/great-lakes-hero-video-link-2026/great-lakes-hero-video-link-2026.pdf), The Great Lakes, 2026
16. [RM2026 QD_Vision auto-aim with a tuning guide and knowledge base](https://bbs.robomaster.com/article/1938357), QiDian (Zhongkai University of Agriculture and Engineering), 2026
17. [Classical OpenCV armor plate detector with measured thresholds and pose solving](https://github.com/3TDOVE/week5), 2026
18. [Hikvision industrial camera driver for ROS 2 Humble](https://github.com/Finlenco/XJTU-RMV-Task04), 2025
19. [Vernier: auto-aim without YOLO or ROS for Jetson NX and Intel NUC](https://github.com/Zerius486/vernier), 2026
20. [RM2026 hero auto-aim: classic vision plus YOLO with yaw refinement](https://bbs.robomaster.com/wiki/49406239/1942860), RPS (China University of Petroleum, East China), 2026
21. [2018 warm-up match review and regional preparation advice](https://bbs.robomaster.com/article/4470), 2018
22. [Multithreaded YOLO pipeline for auto-aim](https://bbs.robomaster.com/wiki/9302731/643710), SuperPower (Tongji University), 2025
23. [Python and C++ wrapper for Hikrobot industrial cameras](https://github.com/not-Coo/hikrobot_mvs_ws), Nova-Tech (Linyi University), 2027
24. [Vision Group Tuning Guide, HUST Team Langya (2022)](../translations/vision/auto-aim/hust-langya-vision-tuning-2022/hust-langya-vision-tuning-2022.pdf), 2022
25. [Dongguan University of Technology 2023 auto-aim framework](https://github.com/pcpengchang/vision-code), ACE (Dongguan University of Technology), 2023
26. [Red and yellow cube detection with webcam distance measurement](https://github.com/explorer-exe-bilibili/rm_cube_vision), 2026
27. [Red and blue armor tracking on the RDK S100 with a Hikrobot camera](https://github.com/zhuge-Tom/RDK), 2026
28. [Python demo: camera calibration, armor plate PnP and Kalman prediction](https://github.com/qzxkgin/camera-pnp-kalman), 2027
29. [Honglong auto-aim: reworked Tongji sp_vision_25 with TinyMPC planner](https://github.com/ZHT-1214/sp_vision_25-main-plus), Honglong (Southwest Petroleum University), 2027
30. [Climber Vision 2027: auto-aim and power rune code built on Tongji sp_vision_25](https://github.com/Ryon-droid/Climber_Vision_2027), 2027
31. [Modified Tongji sp_vision_25 auto-aim with a step-by-step deployment guide](https://github.com/hhhhhhhmer/sp_vision_25_rbclone), 2026
32. [QDU-VRobot ROS 2 auto-aim system with simulation and calibration tools](https://github.com/QDU-VRobot/AUTO-Aming-system), QDU-VRobot (Qingdao University), 2026
33. [Vision Pitfalls Handbook: Onboard PC Setup (Qiqi, Shandong Univ. of Technology, 2024)](https://github.com/QHaoooLG/Robomaster_QIQI), 2024
34. [RM2027 aerial system design: small autonomous drones and hangar](https://bbs.robomaster.com/wiki/79476243/2198823), SuperPower (Tongji University), 2027
35. [SuperPower 2025 schedule by robot and technical group](https://bbs.robomaster.com/wiki/5433786/352867), SuperPower (Tongji University), 2025
36. [MountainForge 2027 vision recruit task: calibration, armor detection and Kalman prediction](https://github.com/brj-boss/rm-vision-recruit-brj), MountainForge (Zhejiang University of Science and Technology), 2027
37. [Vision recruitment test solution: light bars, AprilTag pose, serial](https://github.com/HUANGZHENXUAN123/vision-recruitment), 2026
38. [HKUST ENTERPRIZE Serial-Leg Balance Infantry Mechanical Design (RM2025)](https://bbs.robomaster.com/article/764738), 2025
39. [C++23 wrapper for the Hikrobot MV-CS016-10UC camera](https://github.com/Alliance-Algorithm/ros2-hikcamera), Alliance (Nanjing University of Science and Technology), 2026

</details>

<sub>Written from 355 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
