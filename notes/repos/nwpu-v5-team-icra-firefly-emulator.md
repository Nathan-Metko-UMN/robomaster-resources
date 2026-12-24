# Northwestern Polytechnical University Firefly Gazebo simulator for ICRA 2020

<!-- source: https://github.com/nwpu-v5-team/ICRA-Firefly-Emulator -->
<!-- section: autonomy/simulation -->
<!-- about: Known problems and fixes from the issue threads of nwpu-v5-team/ICRA-Firefly-Emulator. -->

Gazebo arena for the 2020 rules with four corner outpost cameras, a robot imported from SolidWorks with colored armor and lights, depth camera, IMU and 2D lidar, plus a reinforcement learning interface.

[Repository](https://github.com/nwpu-v5-team/ICRA-Firefly-Emulator) · C++ · Firefly (Northwestern Polytechnical University) · 2020 · license: not stated · last change 2022-02-12

## Known problems and fixes

- **catkin_make on ROS Melodic fails: Could not find a package configuration file provided by "roborts_msgs"** The package is not in this repo. Clone https://github.com/RoboMaster/RoboRTS, which contains roborts_msgs, into the same workspace and compile them together. Author's answer; the asker later reported running catkin_make, but some nodes were still missing (issue 2). ([issue 1](https://github.com/nwpu-v5-team/ICRA-Firefly-Emulator/issues/1))
- **Keyboard control command from the readme fails: package 'infantry2020' not found** The readme has the wrong package name. Replace infantry2020 with icra_robomaster_emulator: rosrun icra_robomaster_emulator keyboard_ctrl_node __ns:=/red2. The asker confirmed the package was then found. ([issue 1](https://github.com/nwpu-v5-team/ICRA-Firefly-Emulator/issues/1))
- **[rosrun] Couldn't find executable named keyboard_ctrl_node; roslaunch also cannot locate icra_robomaster_emulator_node** The author thinks the node was not compiled: check whether catkin_make really succeeded. The map and robots can still load despite these errors, so a visible simulation does not prove the build worked. Suggested, not confirmed. ([issue 2](https://github.com/nwpu-v5-team/ICRA-Firefly-Emulator/issues/2))
- **Where to run the keyboard node when roslaunch icra_robomaster_emulator simulation_2021.launch occupies the terminal?** Leave the launch running, open a second terminal, run source devel/setup.bash in the workspace there, then start keyboard_ctrl_node with rosrun. ([issue 2](https://github.com/nwpu-v5-team/ICRA-Firefly-Emulator/issues/2))
- **How to see the simulated robot camera images?** The author says the cameras should normally work. Find their topics with rostopic list, then view the live image with rosrun rqt_image_view rqt_image_view. ([issue 2](https://github.com/nwpu-v5-team/ICRA-Firefly-Emulator/issues/2))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
