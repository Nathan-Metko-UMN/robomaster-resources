# Gazebo simulator for the 2020 ICRA RoboMaster AI Challenge

<!-- source: https://github.com/yizhengzhang1/RoboMaster-Simulator -->
<!-- section: autonomy/simulation -->
<!-- about: Known problems and fixes from the issue threads of yizhengzhang1/RoboMaster-Simulator. -->

ROS Melodic world with the 2020 arena, visual tags and four 2019 AI robots with multi_jackal navigation; RoboRTS compatible. A referee node tracks HP, ammo and buff zones. Gym code is a skeleton: observation and reward functions are stubs.

[Repository](https://github.com/yizhengzhang1/RoboMaster-Simulator) · C++ · Living Machine Lab (ShanghaiTech University) · 2020 · license: LGPL-3.0 (README says GPL-3.0) · last change 2021-11-13

## Known problems and fixes

- **ROS Noetic: Failed to build tree: child link [front_camera] of joint [front_camera_bracket_joint] not found** Noetic rejects xacro tags without a namespace. Adding xacro: to every tag that lacks it fixed this error. A later localization error, no transform from center_laser to base_link, stayed unsolved. The author never tested Noetic; Melodic worked. ([issue 11](https://github.com/yizhengzhang1/RoboMaster-Simulator/issues/11))
- **catkin_make: no rule to make target devel/lib/libflycapture.so.2, needed by libPointGreyCamera.so** The user had run install_flycapture.sh. The author points to the README command instead: echo "y\n" | sudo ./install_flycapture_only_simulation.sh. Suggested, not confirmed. ([issue 4](https://github.com/yizhengzhang1/RoboMaster-Simulator/issues/4))
- **Build error: flycapture/FlyCapture2.h: No such file or directory** The camera driver is probably not installed. Install it as the README describes, from the bundled flycapture2-2.11.3.121-amd64-pkg.tgz. Suggested, not confirmed. ([issue 2](https://github.com/yizhengzhang1/RoboMaster-Simulator/issues/2))
- **Weapon system, scoreboard and radar enemy detection do not work** They are not open source. You have to design and write them yourself. ([issue 12](https://github.com/yizhengzhang1/RoboMaster-Simulator/issues/12))
- **start_training.launch fails because my_utility.py is missing** The author uploaded the file, which fixed the import. It only sets the robot's actions, so you can define your own. The user then got repeated "Current /jackal0/joint_states not ready yet" errors, which nobody answered. ([issue 10](https://github.com/yizhengzhang1/RoboMaster-Simulator/issues/10))
- **Can the simulator run the official decision code instead of RViz goal arrows?** The author says you do not need to run roborts.launch, and you can edit behavior_test_node to get different behaviors. No detailed steps were given. Suggested, not confirmed. ([issue 7](https://github.com/yizhengzhang1/RoboMaster-Simulator/issues/7))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
