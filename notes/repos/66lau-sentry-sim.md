# sentry_sim: Gazebo sentry exploration and planning simulator

<!-- source: https://github.com/66Lau/sentry_sim -->
<!-- section: autonomy/simulation -->
<!-- about: Known problems and fixes from the issue threads of 66Lau/sentry_sim. -->

ROS Noetic and Gazebo test platform for the 2023/2024 sentry, with an RMUC launch file. Bundles modified copies of far_planner and autonomous_exploration_development_environment. Developed on Ubuntu 20.04.

[Repository](https://github.com/66Lau/sentry_sim) · C++ · 2024 · license: MIT · last change 2023-12-13

## Known problems and fixes

- **Build stops with "c++: fatal error: Killed signal terminated program cc1plus" in far_planner and vehicle_simulator** The owner thinks the compiler ran out of RAM and asks whether it was built in a virtual machine. Suggested fix: give the device or virtual machine more memory. The reporter did not confirm it. ([issue 2](https://github.com/66Lau/sentry_sim/issues/2))
- **How to simulate a Livox Mid-360 in this simulator?** Not included: the owner found no suitable Mid-360 package for ROS Noetic and used a Velodyne model. If you find a Mid-360 simulation package, you only need to change the PointCloud2 topic name to connect it to the planner. ([issue 1](https://github.com/66Lau/sentry_sim/issues/1))
- **Can autonomous_exploration_development_environment and FAR planner be deployed on arm64?** The owner says the algorithms do not depend on the computing platform, only on the ROS version. For a real-robot deployment of the local planner, see github.com/66Lau/NEXTE_Sentry_Nav_3D. ([issue 4](https://github.com/66Lau/sentry_sim/issues/4))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
