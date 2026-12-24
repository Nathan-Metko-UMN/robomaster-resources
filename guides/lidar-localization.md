# LiDAR odometry, mapping and relocalization

[Home](../README.md) › [Guides](README.md)

**In short:** Run two programs side by side. Odometry tracks motion quickly from the LiDAR and the IMU (motion sensor), while relocalization matches live points to a saved map and corrects the drift<sup>[1](https://bbs.robomaster.com/article/1971759) [2](https://github.com/ZQU-Foray/diesel_localization) [3](https://github.com/Polyacetone/HWSentryNav26/blob/main/TUTORIAL.md)</sup>. Start with a Livox Mid-360 LiDAR, Point-LIO for odometry and small_gicp for matching, as PolarBear (SMBU) did on its 2025 sentry, the autonomous robot<sup>[4](https://bbs.robomaster.com/wiki/4577/714072)</sup>. If it fails, first check the LiDAR mounting pose, timestamps and transforms (position links between robot parts): one handbook blames them for about 80% of beginner failures<sup>[5](https://github.com/TuxMonkey2004/localization-navigation-handbook)</sup>.

## First calibrate, then make the map

1. **Find the horizontal offset.** Spin the robot in place 1 to 3 turns and fit a circle to the odometry; its radius is the offset<sup>[6](https://github.com/colacondition/Lucifer_nav)</sup>.
2. **Get the other mounting values.** Measure height and yaw by hand, and take roll and pitch from gravity at rest<sup>[6](https://github.com/colacondition/Lucifer_nav)</sup>.
3. **Set gravity in Point-LIO if the LiDAR is tilted.** Read the resting acceleration and write it with a negative sign in `gravity` and `gravity_init`<sup>[7](https://github.com/xiaoqi371317/rm2026)</sup>.
4. **Record the map.** Walk the whole empty field slowly, without fast rotations<sup>[8](https://github.com/AlanZhu2006/LIDAR_Station)</sup>.
5. **Remove traces of people.** In CloudCompare, apply the SOR (outlier) filter and keep the main connected component<sup>[9](https://github.com/PolarisXQ/SCURM_SentryNavigation)</sup>.
6. **Make the 2D grid with pcd2pgm.** Its RMUC 2025 sample uses 0.05 resolution and heights of 0.1 to 2.0<sup>[10](https://github.com/LihanChen2004/pcd2pgm)</sup>.
7. **Keep one origin.** Make the grid and the PCD (3D point cloud file) from the same mapping run<sup>[2](https://github.com/ZQU-Foray/diesel_localization) [11](https://github.com/LC-RoboMaster/LCRM_Navigation)</sup>.

Check the current manual for mapping access. HERO (HIT Weihai) says it is tightening and suggests a rough map from simulation, with obstacles taken from live LiDAR<sup>[12](https://bbs.robomaster.com/article/1942944)</sup>.

## Match live points to the map

- **Start pose:** start close to where mapping started, or matching may never recover<sup>[13](https://github.com/crabxia/nbut2025_sentery_nav)</sup>.
- **Input:** collect 0.5 s of points, because single Mid-360 frames are sparse<sup>[4](https://bbs.robomaster.com/wiki/4577/714072)</sup>.
- **First settings:** copy Foray (Zhaoqing, 2027): 0.10 m live and 0.25 m map voxels (grid cells), 10 iterations, 0.5 m match distance<sup>[2](https://github.com/ZQU-Foray/diesel_localization)</sup>.
- **Rate:** match at 1 to 5 Hz<sup>[3](https://github.com/Polyacetone/HWSentryNav26/blob/main/TUTORIAL.md) [11](https://github.com/LC-RoboMaster/LCRM_Navigation) [2](https://github.com/ZQU-Foray/diesel_localization)</sup>. Matching only at startup saves computing power but leaves drift<sup>[14](../translations/autonomy/sentry-navigation/upc-swerve-sentry-navigation-2026/upc-swerve-sentry-navigation-2026.pdf)</sup>.
- **Accept a match if:** the mean error is at most 0.15 m and at least 0.55 of the points fit (Foray's limits)<sup>[2](https://github.com/ZQU-Foray/diesel_localization)</sup>.
- **Reject jumps:** compare each result with the last pose; a wrong update is worse than a slow one<sup>[3](https://github.com/Polyacetone/HWSentryNav26/blob/main/TUTORIAL.md)</sup>.
- **When lost:** freeze the output at the last trusted pose and search again<sup>[1](https://bbs.robomaster.com/article/1971759)</sup>.

## Change the odometry only for a reason

| Option | Choose it when | Reported numbers | Watch out for |
|---|---|---|---|
| Point-LIO (default) | Fast spins, impacts<sup>[13](https://github.com/crabxia/nbut2025_sentery_nav)</sup> | 100+ Hz<sup>[15](https://github.com/PnX-HKUSTGZ/sentry-navigation)</sup> | More CPU, thinner cloud<sup>[15](https://github.com/PnX-HKUSTGZ/sentry-navigation) [16](https://bbs.robomaster.com/wiki/36827278/1647281)</sup> |
| FAST-LIO2 | Mapping, modest computer<sup>[17](https://github.com/QDU-VRobot/rm_navigation) [18](https://bbs.robomaster.com/wiki/28979283/1297175)</sup> | About 10 Hz<sup>[15](https://github.com/PnX-HKUSTGZ/sentry-navigation)</sup> | Height drift<sup>[19](https://bbs.robomaster.com/wiki/8552994/648413) [17](https://github.com/QDU-VRobot/rm_navigation)</sup> |
| Small Point-LIO | Point-LIO is too slow | Claims 2-3x speed<sup>[20](https://github.com/Yancey2023/small_point_lio)</sup> | Map saving needs memory<sup>[20](https://github.com/Yancey2023/small_point_lio)</sup> |
| Point-LIWO (adds wheel speed) | Tunnels, impacts<sup>[21](https://bbs.robomaster.com/wiki/8562105/566833)</sup> | Claims 2 cm error after about 100 m<sup>[22](https://bbs.robomaster.com/article/803727)</sup> | Wrong wheel speeds after power loss<sup>[23](https://bbs.robomaster.com/article/803727)</sup> |
| FAST-LIVO2, LiDAR only | You need a dense cloud<sup>[16](https://bbs.robomaster.com/wiki/36827278/1647281)</sup> | 2 mm jitter; Point-LIO 2 cm<sup>[24](https://bbs.robomaster.com/wiki/36827278/1647279)</sup> | Only 20 Hz; HERO adds wheel speed<sup>[16](https://bbs.robomaster.com/wiki/36827278/1647281)</sup> |
| GLIM-based | Robot may roll over<sup>[25](https://github.com/Polyacetone/HWSentryNav26)</sup> | 20 Hz default<sup>[3](https://github.com/Polyacetone/HWSentryNav26/blob/main/TUTORIAL.md)</sup> | More computing than filters like Point-LIO<sup>[3](https://github.com/Polyacetone/HWSentryNav26/blob/main/TUTORIAL.md)</sup> |

- **Use one LiDAR first.** Alliance (NJUST) found that two diverge very easily; TARS Go (Jilin) accepted the extra work in 2026 to reduce drift<sup>[26](https://github.com/Alliance-Algorithm/rmcs_slam) [18](https://bbs.robomaster.com/wiki/28979283/1297175)</sup>.
- **Do not load the saved map into the odometry.** PolarBear saw more drift, and TDT (Northeastern University, China) noticed failures too late<sup>[27](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_nav) [1](https://bbs.robomaster.com/article/1971759)</sup>.

## Keep ramps passable

A plain height limit marks ramps as obstacles. Use CMU's terrain_analysis, which measures height above the local ground<sup>[28](https://github.com/PolarisXQ/SCURM_SentryNavigation)</sup>.

## Test, then fix by symptom

Aim for HIT's 2023 targets: position error under 10 cm, yaw error under 0.2 rad, updates above 10 Hz<sup>[29](https://bbs.robomaster.com/article/9461)</sup>. Then repeat 30-minute hard runs, as RoboWalker (USTC) did<sup>[21](https://bbs.robomaster.com/wiki/8562105/566833)</sup>.

- **Doubled walls after spinning:** add wheel speed<sup>[22](https://bbs.robomaster.com/article/803727)</sup>.
- **Tilted cloud:** correct the mounting angle once, in the driver or the transforms, never both<sup>[30](https://github.com/PnX-HKUSTGZ/sentry_navgation_RM27)</sup>.
- **Robot rotated on the map:** do not pair Point-LIO's own `scans.pcd` with a grid from another frame<sup>[11](https://github.com/LC-RoboMaster/LCRM_Navigation)</sup>.
- **Missing transforms:** move slow matching out of the thread that publishes them<sup>[3](https://github.com/Polyacetone/HWSentryNav26/blob/main/TUTORIAL.md)</sup>.
- **Wrong half of the field:** this can happen at startup, so set the start pose on your own side<sup>[31](https://bbs.robomaster.com/wiki/22675807/972948)</sup>.
- **Map overwritten:** back up the PCD; Point-LIO can replace it on exit<sup>[32](https://github.com/LemperorD/guganav)</sup>.

## Read next

- **[Beginner's guide to sentry navigation design (Zhejiang University, RM2026)](https://github.com/Polyacetone/HWSentryNav26/blob/main/TUTORIAL.md)**: Read this first: a beginner's guide that explains odometry, global localization, update checks and timing problems step by step.
- **[PolarBear 2025 sentry navigation stack (ROS 2 Nav2), QQ group 932119307](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_nav)**: Complete 2025 ROS 2 sentry stack with the recommended Point-LIO and small_gicp setup.
- **[small_gicp relocalization node for ROS 2 sentry navigation](https://github.com/SMBU-PolarBear-Robotics-Team/small_gicp_relocalization)** `EN`: Small English relocalization node for ROS 2 to run next to your odometry.
- **[Foray prior-map LiDAR localization for sentry and infantry](https://github.com/ZQU-Foray/diesel_localization)**: Match localization code with parameters, health states, a map format and acceptance limits to copy.
- **[FAST-LIO2: LiDAR-inertial odometry package](https://github.com/hku-mars/FAST_LIO)** `EN`: English FAST-LIO2 package, useful for mapping and for modest computers.
- **[TDT sentry localization: LiDAR-inertial odometry with map and UWB fusion](https://bbs.robomaster.com/article/1971759)**: Open-source split design with map matching, UWB and clear recovery states, for when the basic setup works.

<details><summary>Sources (32)</summary>

1. [TDT sentry localization: LiDAR-inertial odometry with map and UWB fusion](https://bbs.robomaster.com/article/1971759), TDT (Northeastern University, China), 2026
2. [Foray prior-map LiDAR localization for sentry and infantry](https://github.com/ZQU-Foray/diesel_localization), Foray (Zhaoqing University), 2027
3. [Beginner's guide to sentry navigation design (Zhejiang University, RM2026)](https://github.com/Polyacetone/HWSentryNav26/blob/main/TUTORIAL.md), Hello World (Zhejiang University), 2026
4. [PolarBear 2025 sentry navigation stack with Gazebo simulation (ROS 2, Nav2)](https://bbs.robomaster.com/wiki/4577/714072), PolarBear (Shenzhen MSU-BIT University), 2025
5. [Localization and Navigation Handbook: Odometry, SLAM, Nav2 (C·ONE Team, 2026)](https://github.com/TuxMonkey2004/localization-navigation-handbook), 2026
6. [Lucifer sentry navigation: Mid-360, GTSAM, MINCO and OSQP MPC](https://github.com/colacondition/Lucifer_nav), 2026
7. [ROS 2 sentry navigation workspace with JPS and MINCO planning, sim and real robot](https://github.com/xiaoqi371317/rm2026), 2026
8. [NYU Shanghai radar station: Mid-360 LiDAR and camera fusion in ROS 2](https://github.com/AlanZhu2006/LIDAR_Station), NYU Robotics (NYU Shanghai), 2026
9. [SCURM 2025 sentry navigation stack with FAST-LIO2 relocalization](https://github.com/PolarisXQ/SCURM_SentryNavigation), SCURM Huoguo (Sichuan University), 2025
10. [pcd2pgm: convert PCD point clouds to 2D grid maps for navigation](https://github.com/LihanChen2004/pcd2pgm), Polar Bear (Shenzhen MSU-BIT University), 2026
11. [RM2027 sentry and infantry navigation workspace (ROS 2 Humble, Nav2)](https://github.com/LC-RoboMaster/LCRM_Navigation), Lichuang / LCRM (Hubei University of Technology), 2027
12. [HERO RM2026 sentry: technical report, navigation code and CAD](https://bbs.robomaster.com/article/1942944), HERO (Harbin Institute of Technology, Weihai), 2026
13. [NBUT 2025 sentry navigation workspace (ROS 2 Nav2)](https://github.com/crabxia/nbut2025_sentery_nav), New Legends (Ningbo University of Technology), 2025
14. [China University of Petroleum RoboPioneers Swerve Sentry Navigation Document (RM2026)](../translations/autonomy/sentry-navigation/upc-swerve-sentry-navigation-2026/upc-swerve-sentry-navigation-2026.pdf), RoboPioneers, 2026
15. [Sentry navigation in Gazebo and on real robots (PnX fork of PB_RMSimulation)](https://github.com/PnX-HKUSTGZ/sentry-navigation), PnX (HKUST Guangzhou), 2026
16. [HIT Weihai 2026 sentry: LiDAR-inertial localization and algorithms](https://bbs.robomaster.com/wiki/36827278/1647281), HERO (Harbin Institute of Technology, Weihai), 2026
17. [Qingdao University 2025 sentry navigation and perception stack (ROS 2)](https://github.com/QDU-VRobot/rm_navigation), Weilai (Qingdao University), 2025
18. [TARS Go 2026 sentry design options: swerve, omni-wheel or mecanum chassis](https://bbs.robomaster.com/wiki/28979283/1297175), TARS Go (Jilin University), 2026
19. [Sentry behavior-tree pursuit and algorithm design (NEUQ, RM2025)](https://bbs.robomaster.com/wiki/8552994/648413), Zhenglong Lingcang (Northeastern University at Qinhuangdao), 2025
20. [Small Point-LIO: faster Point-LIO lidar-inertial odometry for ROS 2](https://github.com/Yancey2023/small_point_lio), 2026
21. [Point-LIO odometry with wheel speed fusion for a sentry](https://bbs.robomaster.com/wiki/8562105/566833), RoboWalker (University of Science and Technology of China), 2025
22. [Batch-LIWO: High-Bandwidth Lidar-Inertial-Wheel Odometry Thesis (USTC RoboWalker, 2025)](https://bbs.robomaster.com/article/803727), 2025
23. [USTC RoboWalker Sentry Navigation Technical Report (RM2025)](https://bbs.robomaster.com/article/803727), 2025
24. [HIT Weihai 2026 sentry: friction wheel gap and hardness test data](https://bbs.robomaster.com/wiki/36827278/1647279), HERO (Harbin Institute of Technology, Weihai), 2026
25. [HWSentryNav26: ROS 2 navigation stack for a wheel-legged sentry](https://github.com/Polyacetone/HWSentryNav26), Hello World (Zhejiang University), 2026
26. [RMCS SLAM: Fast-LIO based sentry localization for Livox Mid-360](https://github.com/Alliance-Algorithm/rmcs_slam), Alliance (Nanjing University of Science and Technology), 2025
27. [PolarBear 2025 sentry navigation stack (ROS 2 Nav2), QQ group 932119307](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_nav), PolarBear (Shenzhen MSU-BIT University), 2025
28. [Sichuan University SCURM: Sentry Navigation Technical Solution (2025)](https://github.com/PolarisXQ/SCURM_SentryNavigation), 2025
29. [Harbin Institute of Technology I Hiter RMUC 2023 Sentry Technical Report](https://bbs.robomaster.com/article/9461), 2023
30. [PnX RM2027 sentry navigation stack on Nav2 and Point-LIO](https://github.com/PnX-HKUSTGZ/sentry_navgation_RM27), PnX (Hong Kong University of Science and Technology, Guangzhou), 2027
31. [WDR 2026 sentry design choices: chassis comparison and dual-yaw gimbal](https://bbs.robomaster.com/wiki/22675807/972948), WDR (Hefei University of Technology, Xuancheng), 2026
32. [GUGANAV: RM2027 sentry navigation workspace on ROS 2 Humble](https://github.com/LemperorD/guganav), Transistor (Beihang University), 2027

</details>

<sub>Written from 454 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
