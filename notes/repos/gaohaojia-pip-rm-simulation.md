# PIP multi-robot navigation, mapping and obstacle avoidance simulator (ROS 2, Gazebo)

<!-- source: https://github.com/gaohaojia/PIP_RM_Simulation -->
<!-- section: autonomy/simulation -->
<!-- about: Beta ROS 2 Humble and Gazebo 11 simulator with 6 preset robots, each on its own ROS_DOMAIN_ID, for testing navigation with Livox lidar and IMU data. -->

A Gazebo simulator for testing navigation, mapping and obstacle avoidance on a full RoboMaster robot lineup at once. Written by Gao Haojia of team PIP, Beijing University of Technology, on top of the SMBU PolarBear team's open-source simulator. The README labels it a beta; 6 robots are preset.

[Repository](https://github.com/gaohaojia/PIP_RM_Simulation) · C++ · PIP (Beijing University of Technology) · license: not stated · last change 2024-09-01

## What you need

- Ubuntu 22.04
- ROS 2 Humble, full desktop install
- Gazebo 11
- Livox-SDK2, built from source
- rosdep for the remaining dependencies
- PC with a strong CPU and plenty of RAM (no figures given)

## Build and run

1. Install ROS 2 Humble full desktop and Gazebo 11 on Ubuntu 22.04.
2. Clone `https://github.com/Livox-SDK/Livox-SDK2.git`, then in a new `build` folder inside it run `cmake .. && make -j` and `sudo make install`.
3. Run `git clone https://github.com/gaohaojia/PIP_RM_Simulation.git` and `cd PIP_RM_Simulation`.
4. Run `sudo rosdep init` and `rosdep update`.
5. Run `rosdep install -r --from-paths src --ignore-src --rosdistro $ROS_DISTRO -y`.
6. Build with `./toBuild.sh`.
7. Start with `./run.sh [robot_count]`, where `[robot_count]` is the number of robots to simulate.
8. In each terminal that runs a robot's navigation code, first run `export ROS_DOMAIN_ID=[id]` with that robot's ID.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/gaohaojia/PIP_RM_Simulation/blob/main/README.md) | Setup, run and tuning notes, in Chinese, with a structure diagram |
| [`toBuild.sh`](https://github.com/gaohaojia/PIP_RM_Simulation/blob/main/toBuild.sh) | Build script |
| [`run.sh`](https://github.com/gaohaojia/PIP_RM_Simulation/blob/main/run.sh) | Start script; takes the robot count |
| [`src/communication_client/`](https://github.com/gaohaojia/PIP_RM_Simulation/tree/main/src/communication_client) | ROS 2 C++ package with one source file and a launch file; the README does not explain its role |
| [`src/integration_service/`](https://github.com/gaohaojia/PIP_RM_Simulation/tree/main/src/integration_service) | Bundled Integration Service middleware bridge: core, examples and the xtypes library |
| [`src/ROS2-SH/`](https://github.com/gaohaojia/PIP_RM_Simulation/tree/main/src/ROS2-SH) | ROS 2 plugin (system handle) for Integration Service |
| [`src/integration_service/examples/basic/ros2__domain_id_change.yaml`](https://github.com/gaohaojia/PIP_RM_Simulation/blob/main/src/integration_service/examples/basic/ros2__domain_id_change.yaml) | Bundled example config for passing ROS 2 data between domain IDs |

## Good to know

- Each robot's navigation stack uses its own ROS_DOMAIN_ID, so topics and TF trees of different robots do not interfere. If the matching ID is not set before starting the navigation code, communication fails.
- The simulator only publishes `livox/lidar` and `livox/imu` and only accepts `cmd_vel`. Other data must be added by editing the files in the yaml folder.
- The README covers the simulator only. It says to set the ID before running a robot's navigation algorithm, but does not name a navigation package or explain how to start one.
- CPU and RAM load is high. The README suggests fewer simulated lidar points or fewer robots.
- Map choice, the ID of each robot type and starting positions are set in the launch files of the `simulation_bringup` package.
- To go beyond 6 robots, edit the `simulation_bringup` launch files and add a matching yaml file for each new robot.
- The file list seen for this note is partial and does not show `simulation_bringup`, so its exact path, the available maps and the default IDs were not checked.
- No license is stated for the repository, so ask the author about reuse terms. No benchmarks or test results are given.
- The last change was on 2024-09-01, three days after the repository was created. The upstream project is at https://gitee.com/SMBU-POLARBEAR/pb_rm_simulation.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
