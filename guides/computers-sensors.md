# Choosing computers, cameras and LiDAR

[Home](../README.md) › [Guides](README.md)

**In short:** Start with an x86 (Intel or AMD) mini PC, a Hikrobot MV-CS016-10UC USB camera and a 6 mm lens. SuperPower (Tongji) published its 2025 auto-aim (camera-guided aiming) code for this set, and ROBOT-Z (Guangxi) reused the hardware in 2026<sup>[1](https://github.com/TongjiSuperPower/sp_vision_25) [2](https://github.com/Justin186/gxu_robotz_26_auto_aim)</sup>. Add a LiDAR (laser scanner) only for the sentry, the robot that drives itself. Leave time to test heat, power and drivers, because these cause many of the failures below.

## Buy this first

- **Computer:** NUC12WSKI7 mini PC with an i7-1260P and 16 GB, or a similar newer model<sup>[1](https://github.com/TongjiSuperPower/sp_vision_25) [2](https://github.com/Justin186/gxu_robotz_26_auto_aim)</sup>.
- **Camera and lens:** Hikrobot MV-CS016-10UC with a 6 mm lens<sup>[1](https://github.com/TongjiSuperPower/sp_vision_25) [2](https://github.com/Justin186/gxu_robotz_26_auto_aim)</sup>.
- **IMU (motion sensor):** use the BMI088 already built into the RoboMaster C board<sup>[1](https://github.com/TongjiSuperPower/sp_vision_25)</sup>.
- **Sentry only:** a Livox Mid-360, or the newer Mid-360S if you cannot get one. Order early in the season to leave time for testing<sup>[3](https://bbs.robomaster.com/article/43608) [4](https://bbs.robomaster.com/article/9423)</sup>.
- **Budget clue:** in 2023, PIONEER (South China Normal) reported 3,100 yuan for a NUC and 1,500 yuan for a sentry LiDAR<sup>[5](https://bbs.robomaster.com/article/9558)</sup>.

**2027 rules:** the computer must be a general-market product. It must also either cost at most 8000 RMB, or stay within 160 TOPS (AI speed rating) and 25 GHz summed base clock<sup>[6](https://bbs.robomaster.com/article/1969149)</sup>. Windows and macOS are banned on robots, so use Linux<sup>[6](https://bbs.robomaster.com/article/1969149)</sup>. Check the current manual before buying.

## Pick another computer only for a clear reason

| Option | Choose it when | What teams report | Watch out for |
|---|---|---|---|
| x86 mini PC | Default for most robots | i7-13620H: about 55% CPU for navigation plus auto-aim<sup>[7](https://bbs.robomaster.com/wiki/4577/714072)</sup> | Heat can lower the frame rate<sup>[8](https://bbs.robomaster.com/wiki/36418838/1665541)</sup> |
| Jetson Orin NX | You need CSI (ribbon cable) cameras<sup>[9](https://bbs.robomaster.com/wiki/36827278/1647279)</sup> | SuperPower: CPU too weak for navigation plus auto-aim<sup>[10](https://bbs.robomaster.com/wiki/79476243/2198835)</sup> | Laptop code, CUDA and camera drivers need separate checks<sup>[11](../translations/vision/tutorials/aurora-ujs-rmcv-vision-textbook-2026/aurora-ujs-rmcv-vision-textbook-2026.pdf)</sup> |
| Jetson Orin Nano | Space is very tight | Smallest and lightest of one team's four types<sup>[12](https://github.com/hhhhhhhmer/sp_vision_25_rbclone)</sup> | Same software checks as Orin NX<sup>[11](../translations/vision/tutorials/aurora-ujs-rmcv-vision-textbook-2026/aurora-ujs-rmcv-vision-textbook-2026.pdf)</sup> |
| RK3588-class board | You build a small drone | Orange Pi CM5: 12 g<sup>[13](https://bbs.robomaster.com/wiki/103325896/2017390)</sup> | The weaker RK3566 was judged too slow for camera-based positioning<sup>[14](https://bbs.robomaster.com/wiki/79476243/2198823)</sup> |
| Self-built AX650 board | You have electronics experience | About 60 g; team claims over 300 fps<sup>[15](https://bbs.robomaster.com/article/1883967)</sup> | Ask if it meets the 2027 market-product rule<sup>[6](https://bbs.robomaster.com/article/1969149)</sup> |
| Intel N4100, Jetson Nano, TX2 | Avoid | N4100: 10-12 fps neural detection<sup>[16](https://github.com/pym96/MA_training)</sup> | Hunan University advises against Nano and TX2<sup>[16](https://github.com/pym96/MA_training)</sup> |

- **One or two PCs in the sentry?** One is simpler: VGD (Chang'an) selected a single Ultra 5 255H PC for 2027<sup>[17](https://bbs.robomaster.com/wiki/79795306/1995016)</sup>. Two keep one function alive if a computer fails, as IRobot (Xidian) planned for 2024<sup>[18](https://bbs.robomaster.com/article/9577)</sup>.
- **Do not overspend:** Beiyang Jijia (Tianjin) bought bulky Jetson AGX units for 2023, neglected auto-aim stability and saw no matching benefit<sup>[19](https://bbs.robomaster.com/article/9562)</sup>.

## Match the camera and lens to the job

- **Camera type:** buy a USB 3.0 industrial camera with a global shutter, which exposes the whole image at once and avoids skewed images of moving targets.
- **Other models:** Daheng MER-131 reaches 210 fps and MindVision SUA133GC reaches 241.5 fps, both at 1280x1024<sup>[20](https://bbs.robomaster.com/wiki/8563640/567210) [21](https://bbs.robomaster.com/wiki/78938361/2012706)</sup>. HERO (HIT Weihai) found its MindVision units unreliable, so test one before buying more<sup>[9](https://bbs.robomaster.com/wiki/36827278/1647279)</sup>.
- **Lens:** a longer focal length sees farther but covers less.
  - 5 mm: RoboWalker (USTC), 2025 sentry<sup>[22](https://bbs.robomaster.com/article/803727)</sup>.
  - 8 mm: TARS Go (Jilin), 2027 standard robot, with 6 mm as backup<sup>[23](https://bbs.robomaster.com/wiki/78919082/1974226)</sup>.
  - 50 mm: 3SE (Southeast), 2026 hero, for long arcing shots<sup>[24](https://bbs.robomaster.com/article/1884179)</sup>.

## Add LiDAR or depth sensors where needed

| Sensor | Choose it for | Numbers | Watch out for |
|---|---|---|---|
| Livox Mid-360 | Sentry default | 360 x 59 degrees; 200,000 points/s<sup>[25](https://bbs.robomaster.com/article/803727)</sup> | One team reports it is discontinued<sup>[26](https://bbs.robomaster.com/wiki/104157318/2166014)</sup> |
| Livox Mid-360S | Sentry, if buying new | Range on bright surfaces: 100 m, against 70 m for Mid-360<sup>[27](https://bbs.robomaster.com/wiki/87269098/1995948)</sup> | On dark surfaces both reach 40 m<sup>[27](https://bbs.robomaster.com/wiki/87269098/1995948)</sup> |
| Odin1 | Built-in position output | Up to 700,000 points/s; 120 x 90 degrees<sup>[28](https://bbs.robomaster.com/article/1939247)</sup> | Blind spots; very noisy close up<sup>[28](https://bbs.robomaster.com/article/1939247) [29](https://bbs.robomaster.com/article/1940784)</sup> |
| Unitree L2 | Experiments only | 43,200 points/s; 30 m<sup>[30](https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR)</sup> | Weak time sync; drift when tilted<sup>[30](https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR)</sup> |
| RealSense D435i depth camera | Engineer robot; sentry blind areas<sup>[31](https://bbs.robomaster.com/article/1970703) [27](https://bbs.robomaster.com/wiki/87269098/1995948)</sup> | Minimum depth about 10.5 cm<sup>[32](https://bbs.robomaster.com/wiki/21498773/829453)</sup> | Depth may be missing up close<sup>[31](https://bbs.robomaster.com/article/1970703)</sup> |
| Livox HAP or Avia | Radar station (off-field sensor post) | About 8,000 or 10,000 yuan<sup>[33](https://bbs.robomaster.com/wiki/79476243/2198807)</sup> | HAP: only 25 degrees vertical<sup>[33](https://bbs.robomaster.com/wiki/79476243/2198807)</sup> |

## Set up and test in this order

1. Test Wi-Fi from the live USB before installing Ubuntu 22.04. Keep phone tethering as a backup<sup>[11](../translations/vision/tutorials/aurora-ujs-rmcv-vision-textbook-2026/aurora-ujs-rmcv-vision-textbook-2026.pdf)</sup>.
2. Set the PC to start when power returns, run its fan at maximum and log in automatically<sup>[34](https://github.com/faccoco/artinx-hub)</sup>.
3. Turn off automatic updates once everything works<sup>[35](https://bbs.robomaster.com/article/1936150)</sup>.
4. Cut and restore power. Camera, LiDAR and auto-aim must restart without a keyboard.
5. Spin up the launcher while accelerating hard. The PC must not restart.
6. Stress the PC for 30 minutes in its closed housing. AIM (Nottingham Ningbo) requires less than 85°C and no throttling (automatic slowdown)<sup>[36](https://bbs.robomaster.com/wiki/24232688/862209)</sup>.
7. Run all programs together. Record CPU load and frame rate, then pack a tested spare PC.

## Fix common failures

| Failure | Fix |
|---|---|
| NUC15 freezes at boot after a kernel (Linux core) update breaks the Hikrobot driver<sup>[35](https://bbs.robomaster.com/article/1936150)</sup> | Boot the last working kernel; disable automatic upgrades<sup>[35](https://bbs.robomaster.com/article/1936150)</sup> |
| Mini PC drops offline when voltage changes<sup>[37](https://bbs.robomaster.com/article/9555)</sup> | Use a regulated supply that matches the PC's rating |
| LiDAR runs directly from the battery | Add a step-down module; 12 V is recommended for the Mid-360<sup>[38](https://bbs.robomaster.com/article/9637)</sup> |
| Camera overheats or disconnects | Improve cooling; use official USB cables<sup>[39](https://github.com/pcpengchang/vision-code)</sup> |
| Units get mixed up between robots | Number every camera and PC; log its robot<sup>[40](https://bbs.robomaster.com/wiki/5580477/371696)</sup> |

## Read next

- **[Tongji SuperPower 2025 auto-aim: full C++ framework with MPC trajectory planner](https://github.com/TongjiSuperPower/sp_vision_25)**: Complete C++ auto-aim code for the recommended NUC 12, Hikrobot camera, 6 mm lens and C board.
- **[RMCV Tutorial: RoboMaster Computer Vision Textbook, Aurora-UJS (2026)](../translations/vision/tutorials/aurora-ujs-rmcv-vision-textbook-2026/aurora-ujs-rmcv-vision-textbook-2026.pdf)** `EN`: English textbook covering Ubuntu setup, drivers and moving code from a laptop to Jetson.
- **[NYU Shanghai sentry navigation with FAST-LIO2 / Point-LIO and Nav2](https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR)**: Sentry navigation code with a side-by-side Mid-360 and Unitree L2 comparison.
- **[Fix for Ubuntu 24.04 boot hangs caused by the Hikvision MVS camera driver](https://bbs.robomaster.com/article/1936150)**: Diagnosis and commands for NUC15 boot freezes caused by the Hikrobot camera driver.
- **[Hunan University Yuelu 2022: introduction to computer vision and the RoboMaster vision group](https://github.com/pym96/MA_training)**: Compares mini PCs, NUCs and Jetsons with frame rates; written in 2022, so check newer models.
- **[Jetson Orin Nano developer kit user guide](https://docs.nvidia.com/jetson/orin-nano-devkit/user-guide/latest/quick_start.html)** `EN`: English setup guide for the Jetson Orin Nano developer kit; only needed if you choose that board.

<details><summary>Sources (40)</summary>

1. [Tongji SuperPower 2025 auto-aim: full C++ framework with MPC trajectory planner](https://github.com/TongjiSuperPower/sp_vision_25), SuperPower (Tongji University), 2025
2. [ROBOT-Z RM2026 auto-aim, based on Tongji sp_vision_25](https://github.com/Justin186/gxu_robotz_26_auto_aim), ROBOT-Z (Guangxi University), 2026
3. [Taiyuan University of Technology TRoMaC Team Cost Report (RMUC 2024)](https://bbs.robomaster.com/article/43608), 2024
4. [China University of Petroleum (East China) RPS Team Season Summary (2023)](https://bbs.robomaster.com/article/9423), 2023
5. [South China Normal University PIONEER RMUC 2024 Season Plan](https://bbs.robomaster.com/article/9558), 2023
6. [RoboMaster 2027 University Series Robot Building Specifications V1.0.0 (October 2026)](https://bbs.robomaster.com/article/1969149), 2026
7. [PolarBear 2025 sentry navigation stack with Gazebo simulation (ROS 2, Nav2)](https://bbs.robomaster.com/wiki/4577/714072), PolarBear (Shenzhen MSU-BIT University), 2025
8. [Storm RM2026 hero: mecanum chassis and six-friction-wheel shooter](https://bbs.robomaster.com/wiki/36418838/1665541), Storm (University of Emergency Management), 2026
9. [HIT Weihai 2026 sentry: friction wheel gap and hardness test data](https://bbs.robomaster.com/wiki/36827278/1647279), HERO (Harbin Institute of Technology, Weihai), 2026
10. [RM2027 tunnel-crossing sentry design with roll-folding gimbal](https://bbs.robomaster.com/wiki/79476243/2198835), SuperPower (Tongji University), 2027
11. [RMCV Tutorial: RoboMaster Computer Vision Textbook, Aurora-UJS (2026)](../translations/vision/tutorials/aurora-ujs-rmcv-vision-textbook-2026/aurora-ujs-rmcv-vision-textbook-2026.pdf), 2026
12. [Modified Tongji sp_vision_25 auto-aim with a step-by-step deployment guide](https://github.com/hhhhhhhmer/sp_vision_25_rbclone), 2026
13. [RMUC 2027 four-drone system with battery-swap station](https://bbs.robomaster.com/wiki/103325896/2017390), Combat (Nanjing University of Science and Technology, Jiangyin Campus), 2027
14. [RM2027 aerial system design: small autonomous drones and hangar](https://bbs.robomaster.com/wiki/79476243/2198823), SuperPower (Tongji University), 2027
15. [Compact AX650 computer for auto-aim (carrier board design)](https://bbs.robomaster.com/article/1883967), Magician (ShanghaiTech University), 2026
16. [Hunan University Yuelu 2022: introduction to computer vision and the RoboMaster vision group](https://github.com/pym96/MA_training), 2024
17. [Shape-changing sentry design for RMUC 2027](https://bbs.robomaster.com/wiki/79795306/1995016), VGD (Chang'an University), 2027
18. [Xidian University IRobot Season Plan (RMUC 2024)](https://bbs.robomaster.com/article/9577), 2023
19. [Tianjin University Beiyang Jijia RMUC 2024 Season Plan](https://bbs.robomaster.com/article/9562), 2023
20. [Sentry power layout and TL431 supercapacitor balancing board](https://bbs.robomaster.com/wiki/8563640/567210), Xingchen (Beijing Information Science and Technology University), 2025
21. [Tunnel-crossing sentry design for RMUC 2027: folding head, control and vision](https://bbs.robomaster.com/wiki/78938361/2012706), PHOENIX (Hangzhou Dianzi University), 2027
22. [USTC RoboWalker Sentry Navigation Technical Report (RM2025)](https://bbs.robomaster.com/article/803727), 2025
23. [RM2027 tunnel-capable infantry design: omni vs steering-wheel chassis](https://bbs.robomaster.com/wiki/78919082/1974226), TARS Go (Jilin University), 2027
24. [Custom client for hero lob shots: 24 fps video in 560 bytes a frame](https://bbs.robomaster.com/article/1884179), 3SE (Southeast University), 2026
25. [Batch-LIWO: High-Bandwidth Lidar-Inertial-Wheel Odometry Thesis (USTC RoboWalker, 2025)](https://bbs.robomaster.com/article/803727), 2025
26. [Dual-yaw folding sentry design for RMUC 2027](https://bbs.robomaster.com/wiki/104157318/2166014), Chengfeng (Jiangxi University of Science and Technology), 2027
27. [Sentry design options for 2027: swerve, half-swerve or omni](https://bbs.robomaster.com/wiki/87269098/1995948), COD (University of Science and Technology Liaoning), 2027
28. [Odin1 sensor guard and MID-360 point cloud fusion for sentry](https://bbs.robomaster.com/article/1939247), RobotPilots (Shenzhen University), 2026
29. [Engineer robot vision: Tech Core pose from keypoints and PnP, or point clouds](https://bbs.robomaster.com/article/1940784), DreamChaser (Beijing Institute of Technology), 2026
30. [NYU Shanghai sentry navigation with FAST-LIO2 / Point-LIO and Nav2](https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR), NYU Robotics (NYU Shanghai), 2026
31. [Engineer energy unit pose from YOLO crops and point cloud matching](https://bbs.robomaster.com/article/1970703), TARS Go (Jilin University), 2026
32. [Engineer robot design trade study: step-climbing chassis and other modules](https://bbs.robomaster.com/wiki/21498773/829453), TRoMaC (Taiyuan University of Technology), 2026
33. [RM2027 radar station design with SDR signal decoding](https://bbs.robomaster.com/wiki/79476243/2198807), SuperPower (Tongji University), 2027
34. [ARTINX-HUB: C++17 vision framework for detection, tracking and prediction](https://github.com/faccoco/artinx-hub), ARTINX (Southern University of Science and Technology), 2026
35. [Fix for Ubuntu 24.04 boot hangs caused by the Hikvision MVS camera driver](https://bbs.robomaster.com/article/1936150), Critical HIT (Harbin Institute of Technology, Shenzhen), 2026
36. [Infantry reliability test plan with EtherCAT and slip ring checks](https://bbs.robomaster.com/wiki/24232688/862209), AIM (University of Nottingham Ningbo China), 2026
37. [Tongji University SuperPower: RMUC 2024 Season Plan](https://bbs.robomaster.com/article/9555), 2023
38. [How to make your own Livox MID360 LiDAR cable](https://bbs.robomaster.com/article/9637), Stellaris (Guilin University of Technology), 2025
39. [Dongguan University of Technology 2023 auto-aim framework](https://github.com/pcpengchang/vision-code), ACE (Dongguan University of Technology), 2023
40. [COD purchasing, deadline and meeting rules run in Feishu](https://bbs.robomaster.com/wiki/5580477/371696), COD (University of Science and Technology Liaoning), 2025

</details>

<sub>Written from 207 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
