# Sentry navigation stack

[Home](../README.md) › [Guides](README.md)

**In short:** Start with the open 2025 sentry (autonomous robot) code from PolarBear (Shenzhen MSU-BIT University, [English install steps](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_nav/blob/main/README_en.md)) and one Livox Mid-360 LiDAR<sup>[1](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_nav)</sup>. PnX (HKUST Guangzhou), WEILAI (Qingdao University) and New Legends (Ningbo University of Technology) all adapted it<sup>[2](https://github.com/PnX-HKUSTGZ/sentry_navgation_RM27) [3](https://github.com/QDU-VRobot/qdu26_sentry_navigation) [4](https://github.com/crabxia/nbut2025_sentery_nav)</sup>. Get it driving slowly and stopping when it loses its position before you try new planners<sup>[5](https://github.com/NYUSH-Robotics-Club/nyush_rm_sentry) [6](https://gitee.com/ucas-sas-robot-team/nav-2027)</sup>. Competing at ARC? Learn from this code, but do not field it as it is: read [Using open designs and code at ARC](arc-open-designs.md) first.

## The stack to start from, and when to change it

Odometry estimates motion from LiDAR and IMU data. Relocalization corrects its drift by matching scans to a saved map. Nav2 is the ROS 2 package that plans and follows paths. ARC bans verbatim use of open robot code, so [make your own version](arc-open-designs.md) and disclose the source.

| Part | Start with | Change when | Watch out for |
|---|---|---|---|
| System | Ubuntu 22.04, ROS 2 Humble<sup>[1](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_nav)</sup> | Your base code needs Ubuntu 24.04 and Jazzy<sup>[7](https://github.com/Polyacetone/HWSentryNav26) [8](https://github.com/Aurora-UJS/sentry_nav_26)</sup> | Virtual machines cause odd Mid-360 problems<sup>[9](https://github.com/Wangben1019/KDRobot_RM2023Sentry_Navigation)</sup> |
| LiDAR | One tilted Mid-360<sup>[1](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_nav)</sup> | It has a blind side: add an Odin1 sensor or depth camera<sup>[3](https://github.com/QDU-VRobot/qdu26_sentry_navigation) [10](https://github.com/XDU-IRobot/SentryNav2026_XDU)</sup> | IRobot (Xidian) hit the river wall at the start of each 2026 regional game. In its first playoff game the hit [threw off its odometry](https://github.com/XDU-IRobot/SentryNav2026_XDU/blob/main/%E5%AF%BC%E8%88%AA%E7%BB%8F%E9%AA%8C%E6%96%87%E6%A1%A3.md), and no relocalization was running<sup>[11](https://bbs.robomaster.com/wiki/103309542/2018340)</sup> |
| Odometry | Point-LIO<sup>[1](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_nav)</sup> | An Odin1 supplies it<sup>[12](https://bbs.robomaster.com/article/1969323)</sup> | Two nodes must not publish the same transform (position link)<sup>[13](https://github.com/LRaina215/QHXD_Web)</sup> |
| Relocalization | small_gicp<sup>[1](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_nav)</sup> | Small RMUL (3v3) field: COD (USTL) used no prior map<sup>[14](https://bbs.robomaster.com/article/1882897)</sup> | FYT (Central South University) relocalized only once per match, at the start, in 2024. That [failed at nationals](https://bbs.robomaster.com/wiki/420785/42994) |
| Planning and control | Nav2 default planner, PolarBear's PID path follower<sup>[1](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_nav)</sup> | The basics work: try MPPI or MPC, which predict motion<sup>[15](https://github.com/no-more-human/robovigor-2027-sentry) [16](https://github.com/LemperorD/guganav)</sup> | Test each new algorithm alone first<sup>[17](https://bbs.robomaster.com/wiki/36827278/1647279)</sup> |
| Terrain | One short-range and one long-range terrain node<sup>[18](https://github.com/xiaoqi371317/rm2026)</sup> | Steps or tunnels: mark them on the map by hand<sup>[19](https://github.com/Polyacetone/HWSentryNav26/blob/main/TUTORIAL.md) [20](https://github.com/colacondition/Lucifer_nav)</sup> | Simple checks mistake slopes for obstacles<sup>[21](https://bbs.robomaster.com/wiki/2555052/115523)</sup> |
| Computer | NUC or Jetson Orin Nano<sup>[22](https://github.com/PolarisXQ/SCURM_SentryNavigation) [15](https://github.com/no-more-human/robovigor-2027-sentry)</sup> | Load is high: run auto-aim on a second computer<sup>[23](https://bbs.robomaster.com/article/1942944)</sup> | An overloaded NUC froze and cost Nautilus (Wuhan Institute of Technology) its 2024 sentry<sup>[24](https://bbs.robomaster.com/wiki/5278504/344261)</sup> |

## Bring it up in this order

1. Build with `--symlink-install` in Release mode. Parameter edits then need only a restart<sup>[1](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_nav)</sup>.
2. Test in PolarBear's Gazebo simulator with the team's [ready point clouds](https://flowus.cn/lihanchen/share/87f81771-fc0c-4e09-a768-db01f4c136f4?code=4PP1RS), then test communication on the bench<sup>[25](https://github.com/SMBU-PolarBear-Robotics-Team/rmu_gazebo_simulator) [5](https://github.com/NYUSH-Robotics-Club/nyush_rm_sentry)</sup>.
3. Give the PC a static address on the LiDAR's subnet and ping the LiDAR. Then set all IPs in `MID360_config.json`<sup>[26](https://github.com/ZhuoruiYUN/Sentry-Navigation)</sup>.
4. Enter the LiDAR offset and height, `robot_radius` and speed limits<sup>[27](https://github.com/tudoupr/PB_RM_Vision-master)</sup>.
5. Add two stops: zero velocity when commands are over 0.3 s old, and goal canceled when relocalization keeps failing<sup>[28](https://github.com/TAMU-Robomasters/sentry-nav) [6](https://gitee.com/ucas-sas-robot-team/nav-2027)</sup>.
6. Map with `slam:=True`, then save the grid with `map_saver_cli`. Keep the point cloud (PCD) that Point-LIO writes to its `PCD/` folder. Give both files the same name, put them in `map/reality` and `pcd/reality` of `pb2025_nav_bringup`, and relaunch with `slam:=False world:=<name>`<sup>[29](https://github.com/typical-motion/rm2026_nav)</sup>.
7. Drive slowly in a small area, then on the full field<sup>[5](https://github.com/NYUSH-Robotics-Club/nyush_rm_sentry)</sup>. Before raising speed, plot odometry speed against `cmd_vel` to expose firmware errors<sup>[14](https://bbs.robomaster.com/article/1882897)</sup>.

## Pass these tests before you add speed

- **First goal:** NYU Shanghai lists 0.2 to 0.26 m/s, at most 0.2 m final error and at least 90% success over 20 trials<sup>[30](https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR)</sup>.
- **Next goal:** a 2026 test asks for 5 points among 3 obstacles in 7 x 7 m, under 10 cm error, over 90% success in 10 loops<sup>[31](https://bbs.robomaster.com/wiki/23894663/926693)</sup>.
- **Speed reference:** Sichuan University's 2024 sentry averaged 0.8 m/s, with a 1.5 m/s maximum<sup>[22](https://github.com/PolarisXQ/SCURM_SentryNavigation)</sup>.
- **Before each match:** point cloud at 8 Hz or more, relocalization confirmed<sup>[6](https://gitee.com/ucas-sas-robot-team/nav-2027)</sup>.
- **Tuning time:** one team estimates 1 to 2 weeks for static paths, and 3 to 4 once slow spinning is added<sup>[32](https://bbs.robomaster.com/wiki/36418838/1670911)</sup>.

## If it fails, check this first

| Symptom | Fix |
|---|---|
| LiDAR driver runs, no points | Set `host_ip` to the PC's address, close Livox Viewer, route the LiDAR through Ethernet, not Wi-Fi<sup>[20](https://github.com/colacondition/Lucifer_nav) [13](https://github.com/LRaina215/QHXD_Web)</sup> |
| "rmw handle is invalid" on Jetson | Set `net.core.rmem_max` to 26214400<sup>[15](https://github.com/no-more-human/robovigor-2027-sentry)</sup> |
| Goal accepted, no motion | Match `controller_id` to `controller_plugins`<sup>[6](https://gitee.com/ucas-sas-robot-team/nav-2027)</sup> |
| `base_link` draws a circle during a spin in place | Remeasure the LiDAR offset<sup>[6](https://gitee.com/ucas-sas-robot-team/nav-2027)</sup> |
| Path wobbles while the gimbal spins | Use `fake_vel_transform`, a steady virtual frame<sup>[33](https://bbs.robomaster.com/wiki/23121970/872461)</sup> |
| Swerves around nothing | Use Spatio-Temporal Voxel Layer, which expires old points<sup>[14](https://bbs.robomaster.com/article/1882897)</sup> |
| Stuck near obstacles | Use BackUpFreeSpace, which heads for the widest gap<sup>[34](https://bbs.robomaster.com/wiki/4577/714072) [33](https://bbs.robomaster.com/wiki/23121970/872461)</sup> |

## Plan for little or no mapping time

Check the current manual first. The ARC 3v3 field has two low bars, 420 mm and 300 mm high ([ARC Events Manual, page 23](https://files.arc-robotics.org/rules/2027/v1.0/2027_ARCC_Events_Manual.pdf#page=23)): keep the sentry away from any bar that it cannot pass under.

- **RMUC 2026 (main championship):** teams report no separate mapping session<sup>[35](https://bbs.robomaster.com/wiki/21459839/1102657) [36](https://bbs.robomaster.com/wiki/21898602/837444)</sup>. Prepare a rough global map from simulation and use live points for local obstacles, as HERO (HIT Weihai) recommends<sup>[37](https://github.com/LiuJinbo1027/HERO_2026_Sentry_NAV)</sup>.
- **RMUL 2027:** a level laser at about 280 mm passes over the 200 mm highlands and tunnel tops, so space that looks clear may be impassable<sup>[38](https://bbs.robomaster.com/article/1971078)</sup>. Mark it as a keepout zone, a no-go area on the map<sup>[15](https://github.com/no-more-human/robovigor-2027-sentry)</sup>.

## Read next

- **[PolarBear 2025 sentry navigation stack: English README](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_nav/blob/main/README_en.md)** `EN`: Start here: the recommended base stack, with English install steps, launch commands and parameters.
- **[UCAS SAS 2027 sentry navigation workspace (nav-2027)](https://gitee.com/ucas-sas-robot-team/nav-2027)**: Practical runbook: pre-match checks, handling of lost localization and a fault table.
- **[Livox ROS Driver 2 for Mid-360 and HAP lidars](https://github.com/Livox-SDK/livox_ros_driver2)** `EN`: English configuration reference for the Mid-360 driver; use it when setting the IPs.
- **[FJUT 2026 sentry navigation, a fork of pb2025_sentry_nav](https://github.com/typical-motion/rm2026_nav)**: A 2026 fork of the PolarBear stack with build steps and a launch parameter table.
- **[Complete sentry code for RMUL 2026: navigation, decisions, auto-aim and firmware](https://bbs.robomaster.com/article/1882897)**: Practical Nav2 fixes from an RMUL 2026 sentry, with a code link.
- **[China University of Petroleum RoboPioneers Swerve Sentry Navigation Document (RM2026)](../translations/autonomy/sentry-navigation/upc-swerve-sentry-navigation-2026/upc-swerve-sentry-navigation-2026.pdf)** `EN`: Sentry navigation document for a swerve chassis, readable in English.

<details><summary>Sources (38)</summary>

1. [PolarBear 2025 sentry navigation stack (ROS 2 Nav2), QQ group 932119307](https://github.com/SMBU-PolarBear-Robotics-Team/pb2025_sentry_nav), PolarBear (Shenzhen MSU-BIT University), 2025
2. [PnX RM2027 sentry navigation stack on Nav2 and Point-LIO](https://github.com/PnX-HKUSTGZ/sentry_navgation_RM27), PnX (Hong Kong University of Science and Technology, Guangzhou), 2027
3. [QDU 2026 sentry navigation with Odin1 and Livox MID360 on ROS 2 Nav2](https://github.com/QDU-VRobot/qdu26_sentry_navigation), WEILAI (Qingdao University), 2026
4. [NBUT 2025 sentry navigation workspace (ROS 2 Nav2)](https://github.com/crabxia/nbut2025_sentery_nav), New Legends (Ningbo University of Technology), 2025
5. [NYU Shanghai sentry stack: Nav2 navigation, behavior tree and serial bridge](https://github.com/NYUSH-Robotics-Club/nyush_rm_sentry), NYUSH Robotics (NYU Shanghai), 2026
6. [UCAS SAS 2027 sentry navigation workspace (nav-2027)](https://gitee.com/ucas-sas-robot-team/nav-2027), SAS (University of Chinese Academy of Sciences), 2027
7. [HWSentryNav26: ROS 2 navigation stack for a wheel-legged sentry](https://github.com/Polyacetone/HWSentryNav26), Hello World (Zhejiang University), 2026
8. [Sentry Nav 26: ROS 2 Jazzy sentry navigation stack with MINCO and MPC](https://github.com/Aurora-UJS/sentry_nav_26), Aurora (Jiangsu University), 2026
9. [Actor&Thinker 2023 sentry navigation code and Livox Mid-360 beginner notes](https://github.com/Wangben1019/KDRobot_RM2023Sentry_Navigation), Actor&Thinker (Hebei University of Science and Technology), 2023
10. [XDU RM2026 sentry navigation and decision stack (ROS 2 Humble, Nav2)](https://github.com/XDU-IRobot/SentryNav2026_XDU), IRobot (Xidian University), 2026
11. [RM2027 sentry plan with review of 2026 navigation failures](https://bbs.robomaster.com/wiki/103309542/2018340), IRobot (Xidian University), 2027
12. [Manifold Tech Odin1 review: odometry and point cloud on a wheel-legged sentry](https://bbs.robomaster.com/article/1969323), 2026
13. [QHXD robot platform: RK3588 backend, web dashboard and Nav2 missions](https://github.com/LRaina215/QHXD_Web), 2026
14. [Complete sentry code for RMUL 2026: navigation, decisions, auto-aim and firmware](https://bbs.robomaster.com/article/1882897), COD (University of Science and Technology Liaoning), 2026
15. [RoboVigor RMUL 2027 sentry stack on two Jetson Orin Nanos](https://github.com/no-more-human/robovigor-2027-sentry), 2027
16. [GUGANAV: RM2027 sentry navigation workspace on ROS 2 Humble](https://github.com/LemperorD/guganav), Transistor (Beihang University), 2027
17. [HIT Weihai 2026 sentry: friction wheel gap and hardness test data](https://bbs.robomaster.com/wiki/36827278/1647279), HERO (Harbin Institute of Technology, Weihai), 2026
18. [ROS 2 sentry navigation workspace with JPS and MINCO planning, sim and real robot](https://github.com/xiaoqi371317/rm2026), 2026
19. [Beginner's guide to sentry navigation design (Zhejiang University, RM2026)](https://github.com/Polyacetone/HWSentryNav26/blob/main/TUTORIAL.md), Hello World (Zhejiang University), 2026
20. [Lucifer sentry navigation: Mid-360, GTSAM, MINCO and OSQP MPC](https://github.com/colacondition/Lucifer_nav), 2026
21. [Sentry robot plan: mapping, localization and terrain analysis choices](https://bbs.robomaster.com/wiki/2555052/115523), Hot Pot (Sichuan University), 2025
22. [Sichuan University SCURM: Sentry Navigation Technical Solution (2025)](https://github.com/PolarisXQ/SCURM_SentryNavigation), 2025
23. [HERO RM2026 sentry: technical report, navigation code and CAD](https://bbs.robomaster.com/article/1942944), HERO (Harbin Institute of Technology, Weihai), 2026
24. [Nautilus review of 2024 season failures and root causes](https://bbs.robomaster.com/wiki/5278504/344261), Nautilus (Wuhan Institute of Technology), 2025
25. [rmu_gazebo_simulator: ROS 2 Gazebo sim of the 2024 and 2025 RMUL and RMUC fields](https://github.com/SMBU-PolarBear-Robotics-Team/rmu_gazebo_simulator), PolarBear (Shenzhen MSU-BIT University), 2025
26. [RoboMaster sentry navigation with Gazebo RMUL 2026 and 2027 fields](https://github.com/ZhuoruiYUN/Sentry-Navigation), 2027
27. [PolarBear ROS2 vision and navigation workspace (third-party copy)](https://github.com/tudoupr/PB_RM_Vision-master), PolarBear (Shenzhen MSU-BIT University), 2026
28. [Texas A&M ROS 2 navigation for a swerve robot with dual LD19 LiDARs](https://github.com/TAMU-Robomasters/sentry-nav), Texas A&M Robomasters (Texas A&M University), 2026
29. [FJUT 2026 sentry navigation, a fork of pb2025_sentry_nav](https://github.com/typical-motion/rm2026_nav), Kael Vanguard (Fujian University of Technology), 2026
30. [NYU Shanghai sentry navigation with FAST-LIO2 / Point-LIO and Nav2](https://github.com/AlanZhu2006/nyu_robotics_sentry_LIDAR), NYU Robotics (NYU Shanghai), 2026
31. [RM2026 sentry reliability test plan](https://bbs.robomaster.com/wiki/23894663/926693), SKY Team (Hefei University of Technology), 2026
32. [Storm RM2026 sentry: design trade-offs for a tunnel-capable folding robot](https://bbs.robomaster.com/wiki/36418838/1670911), Storm (University of Emergency Management), 2026
33. [Sentry design choices: chassis type and dual-yaw gimbal](https://bbs.robomaster.com/wiki/23121970/872461), Combat (Nanjing University of Science and Technology, Jiangyin Campus), 2026
34. [PolarBear 2025 sentry navigation stack with Gazebo simulation (ROS 2, Nav2)](https://bbs.robomaster.com/wiki/4577/714072), PolarBear (Shenzhen MSU-BIT University), 2025
35. [TUP RM2026 sentry design trade-offs: omni, swerve or hybrid chassis](https://bbs.robomaster.com/wiki/21459839/1102657), TUP (Shenyang Aerospace University), 2026
36. [RMUC 2026 rule changes and what they mean for each robot](https://bbs.robomaster.com/wiki/21898602/837444), Born of Fire (Nanjing University of Aeronautics and Astronautics Jincheng College), 2026
37. [HERO 2026 sentry navigation and decision code (MINCO + MPC)](https://github.com/LiuJinbo1027/HERO_2026_Sentry_NAV), HERO (Harbin Institute of Technology, Weihai), 2026
38. [RMUL 2027 3V3 field map for Gazebo Harmonic](https://bbs.robomaster.com/article/1971078), Courage (Oxbridge College, Kunming University of Science and Technology), 2027

</details>

<sub>Written from 463 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
