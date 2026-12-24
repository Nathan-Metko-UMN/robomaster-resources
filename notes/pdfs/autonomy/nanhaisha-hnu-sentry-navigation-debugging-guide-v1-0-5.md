# Nanhaisha (HNU) Sentry Navigation Debugging Guide v1.0.5

<!-- source: https://github.com/LRaina215/HNU_NHS_SENTRY_UP -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: Sentry navigation tuning notes covering ROS 1 2D navigation, a Mid-360 and Point-LIO Nav2 stack, annotated parameters and a math appendix. -->

Handover notes for tuning a sentry's navigation, from the HNU_NHS_SENTRY_UP repository (file dated 2026-04-13). Covers an older 2D ROS 1 setup and the current Livox Mid-360 / ROS 2 Nav2 stack. It is a set of tuning reminders meant to be read beside the code, not a build guide.

[Chinese PDF](https://raw.githubusercontent.com/LRaina215/HNU_NHS_SENTRY_UP/main/rm_navi/%E5%8D%97%E6%B5%B7%E9%B2%A8%E5%93%A8%E5%85%B5%E5%AF%BC%E8%88%AA%E8%B0%83%E8%AF%95v1.0.5.pdf) · [Repo](https://github.com/LRaina215/HNU_NHS_SENTRY_UP) · 62 pages · Nanhaisha (HNU) · 2026

## Key points

- The author advises beginners to learn 2D navigation first, because Nav1 and Nav2 both plan on 2D maps and most RoboMaster robots do too. The 2D chapter is partly from memory, since the team lost its old code.
- The 2D stack is ROS Noetic with an RPLidar A1, laser_scan_matcher in place of wheel odometry, gmapping, amcl and move_base. The expected TF chain is map, odom, base_footprint, base_link, laser; amcl supplies map to odom.
- The 3D stack is split into six packages: rm_driver, rm_communication, rm_description, rm_localization, rm_perception and rm_navigation. Velocity commands from /cmd_vel go over serial to the embedded controller.
- Point-LIO is called the most important node: check it first when navigation fails. Tune its queue and QoS settings to the LiDAR data; the code shown uses a queue of 20 for Livox messages and 200 for IMU.
- Ground segmentation reads livox/lidar and splits it into obstacle and ground clouds. Only the obstacle cloud should feed pointcloud_to_laserscan, which makes the /scan topic used by Nav2.
- Pick the ROS 2 version early: Nav2 parameters change between versions and sensor drivers must support it. The notes say some Foxy nodes do not shut down cleanly, so the process has to be killed.
- In AMCL on Foxy, the author saw little difference between the omni and differential robot models. The file keeps differential, with 500 to 2000 particles.
- Check speed limits before copying the Nav2 file: DWB is capped at 0.26 m/s forward and 0 m/s sideways, and a comment refers to TurtleBot 3. An omnidirectional sentry would need other values.
- Costmaps use 0.1 m cells and update at 8 Hz. Robot radius is 0.2 m local and 0.3 m global, with inflation of 0.3 m and 0.1 m. The planner is NavFn with A* turned off.
- Keep use_sim_time the same in every package, because a mismatch breaks the TF tree. The team also tried calling Nav2 source code directly, but found the installed system packages worked better and kept the code simpler.

## Where to look

| Pages | Topic |
|---|---|
| 1-6 | 2D mapping: gmapping launch file, map saving, planner basics |
| 7-11 | amcl and move_base setup, TF tree, full launch file |
| 11-14 | Laser scan message format and a minimal navigation launch example |
| 15-17 | ROS 2 version choice, LiDAR driver and serial link layers |
| 17-20 | Robot model, Point-LIO, ground segmentation, scan conversion |
| 21-34 | Annotated nav2_params.yaml |
| 34-37 | slam_toolbox mapping parameters |
| 37-39 | Reference links, including fixes for missing maps and costmaps |
| 39-47 | Appendix in English: rotations, quaternions, Eigen, trajectory plot |
| 48-55 | Appendix: Lie groups, Sophus, point cloud drawing |
| 56-62 | Appendix: Ceres and Gauss-Newton curve fitting code, damped Newton formula |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
