# small_gicp relocalization node for ROS 2 sentry navigation

<!-- source: https://github.com/SMBU-PolarBear-Robotics-Team/small_gicp_relocalization -->
<!-- section: autonomy/localization-mapping -->
<!-- about: Known problems and fixes from the issue threads of SMBU-PolarBear-Robotics-Team/small_gicp_relocalization. -->

C++ node for ROS 2 Humble that aligns a live registered point cloud to a prior map with small_gicp and publishes the map-to-odom correction. The prior map can come from Point-LIO or similar tools.

[Repository](https://github.com/SMBU-PolarBear-Robotics-Team/small_gicp_relocalization) · C++ · Polar bear (Shenzhen MSU-BIT University) · license: Apache-2.0 · last change 2026-12-21 · **[Code tour](../code-tours/smbu-polarbear-robotics-team-small-gicp-relocalization.md)**

## Known problems and fixes

- **map to odom TF drops out while performRegistration() runs, because it shares one executor with publishTransform()** A reply agreed the problem exists. Both timers run in a SingleThreadedExecutor, so slow registration blocks the TF. Another reply lists the Humble containers component_container_mt (multi-threaded) and component_container_isolated (one executor per component). Suggested, not confirmed. ([issue 3](https://github.com/SMBU-PolarBear-Robotics-Team/small_gicp_relocalization/issues/3))
- **Accurate localization drifts after the robot stands still for a while** No fix in the thread. The reporter blames the registration step. One reply says long standstills were never tested. Another user saw the same drift and says the only option for now is to compensate with wheel odometry. ([issue 5](https://github.com/SMBU-PolarBear-Robotics-Team/small_gicp_relocalization/issues/5))
- **Has the relocalization been tested on real maps and point clouds?** Yes, on a rosbag from a Livox Mid-360 in a campus hallway with a Point-LIO prior map, started after moving the LiDAR about 0.5 m. It gave correct map to odom transforms in most places, with some match failures in a narrow stairway. Not tested on public datasets; called a small prototype. ([issue 1](https://github.com/SMBU-PolarBear-Robotics-Team/small_gicp_relocalization/issues/1))
- **Can the package run on ROS 2 Foxy instead of Humble?** Probably with little work, since the core is the plain C++ library small_gicp and the Humble to Foxy differences are small. Suggested, not confirmed. ([issue 2](https://github.com/SMBU-PolarBear-Robotics-Team/small_gicp_relocalization/issues/2))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
