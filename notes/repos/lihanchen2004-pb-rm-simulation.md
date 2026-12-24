# PB_RM_Simulation: 2024 sentry navigation simulator with Livox Mid-360

<!-- source: https://github.com/LihanChen2004/pb_rm_simulation -->
<!-- section: autonomy/simulation -->
<!-- about: Known problems and fixes from the issue threads of LihanChen2004/pb_rm_simulation. -->

Archived; the team's 2025 stack replaces it. ROS 2 Humble and Nav2 (TEB) with a simulated Mid-360 on 2024 RMUL and RMUC fields in Gazebo Classic. FAST_LIO or Point_LIO; slam_toolbox, AMCL or ICP localization. Also runs on real robots.

[Repository](https://github.com/LihanChen2004/pb_rm_simulation) · C++ · Polar bear (Shenzhen MSU-BIT University) · 2024 · license: MIT · last change 2024-06-08

## Known problems and fixes

- **Nav2 repeats "Timed out waiting for transform from base_link_fake to map ... frame does not exist"** This is only a symptom. Search the early startup output for [ERROR] and check for dead nodes with ros2 node list. Common cause: libpcl_io.so.1.12 "undefined symbol: libusb_set_option", an environment fault; the Docker image avoids it. Suggested, not confirmed. ([issue 2](https://github.com/LihanChen2004/pb_rm_simulation/issues/2))
- **What must change to simulate a differential drive robot instead of the default chassis?** Replace the drive plugin in simulation_waking_robot.xacro (lines 205-235) with the Gazebo ROS 2 diff drive plugin, then change the TEB controller parameters in the nav2 params file. The user who tried this still had wrong behavior, so it is not confirmed as complete. ([issue 2](https://github.com/LihanChen2004/pb_rm_simulation/issues/2))
- **What CPU is needed to run this navigation stack on a real robot?** The authors ran it on a NUC11 with an i7-1165G7 and did not test the lower limit. In issue 2 they say usually only virtual machines cannot run it. They admit performance problems and recommend their second generation: SMBU-PolarBear-Robotics-Team/pb2025_sentry_nav. ([issue 1](https://github.com/LihanChen2004/pb_rm_simulation/issues/1))
- **RViz shows "no map received" under the map topic** Another user had the same error and it went away on a different laptop, with OpenCV 4.5. This hints at an environment problem. Suggested, not confirmed. ([issue 5](https://github.com/LihanChen2004/pb_rm_simulation/issues/5))
- **Can it navigate to given goal coordinates on an already known map?** Yes. The owner says the repository covers both mapping while navigating in an unknown area and navigation in a known one. ([issue 6](https://github.com/LihanChen2004/pb_rm_simulation/issues/6))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
