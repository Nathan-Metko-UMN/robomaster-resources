# rmua19_gazebo_simulator: ROS 2 Gazebo simulator for RoboMaster AI Challenge 2019

<!-- source: https://github.com/robomaster-oss/rmua19_gazebo_simulator -->
<!-- section: autonomy/simulation -->
<!-- about: ROS 2 Humble and Gazebo Fortress simulator for the RoboMaster AI Challenge 2019, with camera and lidar robots, a walls-only field and a 1v1 referee script; shooting can crash Gazebo. -->

A ROS 2 Humble package from the robomaster-oss community that simulates the RMUA 2019 standard robot in Gazebo Fortress for testing AI algorithms. It has two robot variants, a walls-only field and a simple 1v1 mode with a referee script. The README calls it incomplete.

[Repository](https://github.com/robomaster-oss/rmua19_gazebo_simulator) · JavaScript · RoboMaster OSS (RMOSS) · 2019 · license: Apache-2.0 · last change 2023-03-02

## What you need

- ROS 2 Humble
- Gazebo (Ignition) Fortress: `ignition-fortress`, `libignition-cmake2-dev`
- `ros-humble-ros-gz` bridge packages
- Python tool `xmacro` (XML macros for SDF), installed with pip
- `rmoss_interfaces`, `humble` branch
- `rmoss_core`, `humble` branch
- `rmoss_gazebo`, `humble` branch
- `rmoss_gz_resources`, `humble` branch (holds the robot model)

## Build and run

1. Install dependencies: `sudo apt-get install ignition-fortress libignition-cmake2-dev ros-humble-ros-gz` and `pip install xmacro`.
2. In the workspace `src` folder, clone with `-b humble` from github.com/robomaster-oss: `rmoss_interfaces`, `rmoss_core`, `rmoss_gazebo`, `rmoss_gz_resources` (add `--depth=1`) and `rmua19_gazebo_simulator`.
3. From the workspace root: `rosdep install -y -r -q --from-paths src --ignore-src --rosdistro humble`, then `colcon build`.
4. Start one robot: `ros2 launch rmua19_gazebo_simulator standard_robot_b_test.launch.py` (or `standard_robot_a_test.launch.py`), then click the orange-red start button in the Gazebo window.
5. Drive the chassis: `ros2 run rmoss_gz_base test_chassis_cmd.py --ros-args -r __ns:=/red_standard_robot1/robot_base -p v:=0.3 -p w:=0.3`, then follow the prompts.
6. Test the gimbal or shooter: run `test_gimbal_cmd.py` or `test_shoot_cmd.py` from `rmoss_gz_base` with `--ros-args -r __ns:=/red_standard_robot1/robot_base`.
7. Start the 1v1 match: `ros2 launch rmua19_gazebo_simulator simple_competition_1v1.launch.py`.
8. Start its referee: `ros2 run rmua19_gazebo_simulator simple_competition_1v1_referee.py`. Run it again for a new match.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/robomaster-oss/rmua19_gazebo_simulator/blob/humble/README.md) | Setup, launch commands, test scripts and ROS 2 topic list (Chinese) |
| [`launch/`](https://github.com/robomaster-oss/rmua19_gazebo_simulator/tree/humble/launch) | Launch files; the README names two single-robot tests and the 1v1 match |
| [`scripts/`](https://github.com/robomaster-oss/rmua19_gazebo_simulator/tree/humble/scripts) | Scripts folder; probably holds the 1v1 referee script (contents not listed) |
| [`config/`](https://github.com/robomaster-oss/rmua19_gazebo_simulator/tree/humble/config) | Configuration files (contents not listed) |
| [`resource/`](https://github.com/robomaster-oss/rmua19_gazebo_simulator/tree/humble/resource) | Package resources (contents not listed) |
| [`doc/`](https://github.com/robomaster-oss/rmua19_gazebo_simulator/tree/humble/doc) | Documentation files (contents not listed) |
| [`package.xml`](https://github.com/robomaster-oss/rmua19_gazebo_simulator/blob/humble/package.xml) | ROS 2 package manifest with dependencies |
| [`requirements.txt`](https://github.com/robomaster-oss/rmua19_gazebo_simulator/blob/humble/requirements.txt) | Python requirements |

## Good to know

- Known unresolved bug: shooting uses the `ProjectileShooter` plugin from `rmoss_gz`, which in some cases causes a physics engine error and crashes Gazebo. This also affects the 1v1 mode.
- The field model has only the outer walls, so it does not reproduce the full 2019 layout.
- Both robot variants carry an industrial camera on the gimbal and an RPLIDAR A2. The camera is on the yaw axis in variant A and on the pitch axis in variant B.
- The chassis uses a mecanum plugin and accepts translation and spinning. The gimbal uses position PID and accepts absolute angle commands.
- 1v1 rules: each robot has 500 HP and each projectile hit removes 10. The referee script reads `/referee_system/attack_info`, prints the winner when a robot reaches 0 HP, then exits.
- Your code connects through topics under `/red_standard_robot1/`: `robot_base/chassis_cmd`, `robot_base/gimbal_state`, `robot_base/odom`, `robot_base/shoot_cmd`, `front_camera/image`, `rplidar_a2/scan`. The blue robot has the same set.
- The standard robot model (`rmua19_standard_robot`) is in the separate `rmoss_gz_resources` repository. The README does not explain how to add a different robot.
- Apache License 2.0. The last recorded change is 2023-03-02, and the README targets only Humble with Fortress. It warns that Gazebo itself was still in rapid development and may have bugs.
- The README gives no simulation speed, computer requirements or accuracy comparison with a real robot.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
