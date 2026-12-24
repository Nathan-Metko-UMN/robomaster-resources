# Navigation and simulation: common problems

This page covers sentry LiDAR odometry, Nav2, localization, robot model export and simulators. If localization drifts or jumps, check LiDAR and IMU time sync first, then the stiffness of the LiDAR mount.

[All topics](README.md). Answers come from Chinese forum threads and are shortened here. **Tested** means someone in the thread said it worked, **staff** means RoboMaster staff answered. Check rules and part numbers against the current season.

Jump to: [LiDAR and Point-LIO](#lidar-and-point-lio) · [Nav2 and path planning](#nav2-and-path-planning) · [Localization](#localization) · [Starter code](#starter-code) · [Simulation and robot models](#simulation-and-robot-models) · [Operator training](#operator-training)

## LiDAR and Point-LIO

**Point-LIO is unstable with a Livox Mid-360. What should we check first?**  
Turn on PTP time sync. Do not assume the Mid-360 point cloud and IMU timestamps are already synchronized: without PTP or similar sync, the driver stamps each message with the computer time at which it arrived, and Point-LIO is very sensitive to timestamps. <sub>2025 · thread [1](https://bbs.robomaster.com/article/813022)</sub>

**Point-LIO uses too much CPU on the sentry computer. How do we speed it up?**  
Try one of two rewrites. Small Point-LIO (GitHub: yancey2023/small_point_lio): about 2 to 3 times faster with the same parameters, by its author's measurement. Batch-LIO (github.com/Functionhx/Batch-LIO, ROS 1 Noetic and ROS 2 Humble): 12.42 to 3.51 ms per frame on an x86 PC. Set its batch_dt to 0.001-0.002; longer windows add motion error. <sub>2025 to 2026 · threads [1](https://bbs.robomaster.com/article/1936372), [2](https://bbs.robomaster.com/article/813022)</sub>

**Points go missing in Point-LIO, or the point load is too high. Which parameters matter?**  
Check all four filters, because they act together: the Mid-360 tag field (removes low-confidence points), blind and det_range (minimum and maximum distance), point_filter_num (keeps one of every N points) and filter_size_surf (voxel grid size for downsampling). In the original code this logic is spread over several places. <sub>2025 · thread [1](https://bbs.robomaster.com/article/813022)</sub>

**The sentry LiDAR shakes while the robot drives or spins. How do we stop it?**  
Stiffen the mount. One team replaced a stand built up from fiberglass plates with a single long 40 x 40 mm aluminum square tube running through the whole main gimbal, and the shaking stopped. Another reply suggested vibration-damping balls, as used for flight controllers and gimbals on industrial drones. <sub>tested; 2024 · thread [1](https://bbs.robomaster.com/article/9635)</sub>

## Nav2 and path planning

**The Nav2 sentry wobbles at high speed and avoids obstacles that are not there. Why?**  
Replace nav2_costmap_2d::VoxelLayer with the Spatio-Temporal Voxel Layer. One RMUL 2026 team on ROS 2 Humble found that VoxelLayer did not clear the costmap fully and left noise points behind. The replacement removes voxels after a decay time instead of relying on ray clearing. <sub>2026 · thread [1](https://bbs.robomaster.com/article/1882897)</sub>

**How do we run Nav2 without a prior map, and without stopping at waypoints or hitting walls?**  
Give Nav2 the map->odom->base_link TF and data on /map. One RMUL 2026 team used small_pointlio for odom->base_link, slam_toolbox for /map and a static zero map->odom; drift was acceptable on the small field. Use Navigate Through Poses for one continuous path, since single goals often drove the robot into walls. They made waypoints in waypoint_editor and saved them as CSV. <sub>2026 · thread [1](https://bbs.robomaster.com/article/1882897)</sub>

**The global planner sometimes plans a route outside the map. Why?**  
Check that the map border is closed and has no gaps. RoboMaster staff said the planner needs a closed map. The answer is from 2019, and the thread does not confirm that this was the cause. <sub>staff; 2019 · thread [1](https://bbs.robomaster.com/article/5445)</sub>

## Localization

**Is there an open localization system for a Mid-360 sentry with a prior map or UWB?**  
Use github.com/mozihe/z-localization from Northeastern University's TDT team. The front end fuses LiDAR and IMU into odometry. The back end maintains map-to-odom from prior-map registration, UWB and, without a map, loop closure. Each half can run alone. Normal load is about 15% of one logical core for both; start-up and recovery cost more. Back-end parameters can lower the fairly high memory use. <sub>2026 · thread [1](https://bbs.robomaster.com/article/1971759)</sub>

**Which sensors should an autonomous robot use for position and heading?**  
Combine LiDAR, IMU and wheel odometry. Take heading from a gyro, not UWB: in 2019 staff said the UWB module's yaw is not very accurate; its position is good to about 10 cm. Gyro-based dead-reckoning modules build up error, so plan for drift. Staff advised beginners against a single camera instead of LiDAR: it has no scale information, the arena has few visual features and moving robots add noise. <sub>staff; 2017 to 2020 · threads [1](https://bbs.robomaster.com/article/7598), [2](https://bbs.robomaster.com/article/5292), [3](https://bbs.robomaster.com/article/5289), [4](https://bbs.robomaster.com/article/3522)</sub>

## Starter code

**How do we learn and test sentry navigation without a finished robot?**  
Start with the Sim2Real project from the Polar Bear team of Shenzhen MSU-BIT University (bbs.robomaster.com/article/714072). It uses ROS 2 Humble, has a Docker setup and runs on a gaming laptop. You can try common localization and planning methods for RMUL and RMUC. Its transform tree also supports vision and large/small yaw gimbals. <sub>staff; 2025 · thread [1](https://bbs.robomaster.com/article/767577)</sub>

**Which older sentry navigation code is still useful to read?**  
Three 2023 sources: the official Livox package (Lio-Livox, FAST-LIO, simulator); github.com/Wangben1019/KDRobot_RM2023Sentry_Navigation, aimed at beginners, ROS Noetic; and github.com/HUSTLYRM/Hust_Sentry_SLAM. If the official simulator fails to compile on a missing ignition/math header, run: sudo apt-get install libignition-math4-dev <sub>staff; 2023; older gear · threads [1](https://bbs.robomaster.com/article/9269), [2](https://bbs.robomaster.com/article/9479), [3](https://bbs.robomaster.com/article/9389)</sub>

**Can we run robot control on a PC with ROS instead of an embedded controller?**  
Yes, with rm-controls from Guangdong University of Technology's DynamicX team. It is based on ros-controls, combines vision and control on the PC and has both hardware and simulation interfaces. Motors run over CAN. As of February 2023 it had no PWM output, so friction wheels need CAN motors, not PWM ESCs. <sub>tested; 2023 · thread [1](https://bbs.robomaster.com/article/8565)</sub>

## Simulation and robot models

**How do we export a clean robot model, including closed linkages, from CAD for simulation?**  
Merge parts that never move relative to each other, redraw motors as simple shapes, delete circuit boards. Use English names with underscores. Export with Onshape (onshape-urdf-exporter plus API key keeps parallel linkages) or from SolidWorks with swDescribe (test version; MuJoCo XML or ROS 2; set joint limits yourself). URDF cannot describe closed loops; there, add empty links and join them by hand. <sub>tested; 2026 · threads [1](https://bbs.robomaster.com/article/1972650), [2](https://bbs.robomaster.com/article/810105)</sub>

**Which simulator should we use to test code or mechanisms before the robot exists?**  
Pick by task. Adams: mechanisms and gimbal torque. MATLAB: quick algorithm tests, slow for large programs. Gazebo, Webots or CoppeliaSim: whole robots; Gazebo also simulates LiDAR, cameras and contact sensors. Keep application code separate from low-level drivers so the same logic runs in simulation and on the robot. Field models from the 2020 threads are outdated. <sub>2020 · threads [1](https://bbs.robomaster.com/article/7475), [2](https://bbs.robomaster.com/article/7327)</sub>

**Is there real match data for training sentry decision making?**  
Yes. On July 18, 2026 RoboMaster released referee system logs of 613 RMUC 2026 regional matches on its forum, about 4 million per-second records. Harkerbest/RMUC-OfflineRL parses them and trains IQL, behavior cloning and Decision Transformer policies at 1 Hz. Judge any policy in simulation first; the authors say theirs only begins to learn human infantry tactics. <sub>2026 · thread [1](https://bbs.robomaster.com/article/1936370)</sub>

## Operator training

**Is there a match simulator for operators, and what if clients cannot connect?**  
SimulatorX from South China University of Technology (github.com/scutrobotlab/SimulatorX) covers driving, team battles and tactics. It follows 2022 and 2023 rules, so check what has changed. If clients cannot connect (advice for the university's 2021 simulator), allow both private and public networks in Windows and open inbound port 7777, UDP and TCP, on the host PC or cloud server. <sub>2021 to 2023; older gear · threads [1](https://bbs.robomaster.com/article/9463), [2](https://bbs.robomaster.com/article/9145), [3](https://bbs.robomaster.com/article/8436)</sub>
