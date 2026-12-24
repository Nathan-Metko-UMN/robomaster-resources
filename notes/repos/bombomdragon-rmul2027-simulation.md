# rmul2027_simulation: RMUL 2027 3v3 field and sentry navigation simulator in Docker

<!-- source: https://github.com/bombomdragon/rmul2027_simulation -->
<!-- section: autonomy/simulation -->
<!-- about: Docker simulator that puts a 1:1 RMUL 2027 field and one red sentry in Gazebo with ROS 2 Humble and Nav2, for testing sentry navigation and behavior trees. -->

Docker package by bombomdragon that adds a 1:1 RMUL 2027 3v3 field to SMBU PolarBear's rmu_gazebo_simulator, for testing sentry behavior trees and navigation. It runs one red mecanum sentry with simulated lidar, IMU, camera and a simplified referee system. The field is static and hits are not detected.

[Repository](https://github.com/bombomdragon/rmul2027_simulation) · Shell · 2027 · license: Apache-2.0 · last change 2026-11-05

## What you need

- Linux with Docker
- X11 display: local desktop, `ssh -X` or XWayland, with `DISPLAY` set
- Optional: NVIDIA GPU with `nvidia-container-toolkit`; otherwise slow Mesa llvmpipe software rendering
- Base image `ghcr.io/smbu-polarbear-robotics-team/rmu_gazebo_simulator:1.0.0`, pulled on first build
- In the container: ROS 2 Humble and Ignition Fortress; no host install needed
- Navigation: SMBU PolarBear `pb2025_sentry_nav` (Nav2, Point-LIO, slam_toolbox), as a separate image
- Disk space: the prebuilt simulation image is 2.7 GB and is not in the repository

## Build and run

1. Run `git clone https://github.com/bombomdragon/rmul2027_simulation.git`, then `cd rmul2027_simulation`. The README says `cd rmul2027_sentry_sim`, which does not match the clone folder.
2. Run `chmod +x *.sh` if the scripts are not executable. Their file names are in Chinese; the top-level list in the README gives the purpose of each.
3. Run the start-simulation script. The first run builds the image from `docker/` in about 2 to 3 minutes, or loads an offline archive if one is in `images/`.
4. Wait for the Gazebo window. The script runs self-check and starts the match by itself, with the robot at the red spawn point (-4.6, 3.1, yaw 0).
5. For navigation, run the start-navigation script, or the start-all script to launch both. Set `RVIZ=true` before the navigation script to open RViz.
6. Drive test, in a container shell: `ros2 topic pub -r 20 /red_standard_robot1/cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.8}}"`
7. Send navigation goals to the action `/red_standard_robot1/navigate_to_pose` (`nav2_msgs/action/NavigateToPose`) in frame `map`.
8. After editing resources in the container, run `colcon build --packages-select rmu_gazebo_simulator` in `/root/ros_ws`. Use the stop script to end all containers.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/bombomdragon/rmul2027_simulation/blob/main/README.md) | Setup, field coordinates, topic tables, behavior tree notes and known limits (Chinese) |
| `docker/Dockerfile` | Builds the simulation image on top of the SMBU PolarBear base image |
| `docker/models/rmul2027_field/` | Gazebo field model: 35 collision boxes and DAE visual meshes converted from Blender |
| `docker/worlds/rmul_2027_world.sdf` | World file for the RMUL 2027 field |
| `docker/config/gz_world.yaml` | Spawn points and match setup; the blue robot is commented out here by default |
| [`preview/`](https://github.com/bombomdragon/rmul2027_simulation/tree/main/preview) | Gazebo screenshots |
| *.sh (top level, Chinese names) | Scripts to start simulation, navigation or both, open a container shell, follow logs and stop |
| Behavior tree notes (.md, Chinese name) | Nav2 and behavior tree interfaces, SLAM map frame notes and tested BT.CPP build steps |
| [`NOTICE`](https://github.com/bombomdragon/rmul2027_simulation/blob/main/NOTICE) | Notice file next to the Apache-2.0 LICENSE |

## Good to know

- Drivable area is 12.0 x 8.0 m (12.6 x 8.6 m with walls), origin at field center, Z up, red on the -X side. Physics uses DART with a 0.002 s step (500 Hz).
- The field has ground, walls, high ground, a tunnel and a workbench. It has no power rune, darts, armor plates or projectile hit detection; the referee only deducts projectiles from `shoot_info`.
- The referee script is a simplified 1v1 (`simple_competition_1v1.py`), although the field is the 3v3 one. To add a blue robot, uncomment it and set up its bridge yourself.
- Listed sensor rates with a GPU: 2D lidar scan 10 Hz, Livox point cloud 20 Hz, IMU 200 Hz, 1920x1080 camera 30 Hz, ground-truth odometry 50 Hz.
- Robot topics, including TF, are under `/red_standard_robot1`. Control topics there: `cmd_vel`, `robot_base/chassis_cmd`, `robot_base/gimbal_cmd` and `robot_base/shoot_cmd`; the last three use `rmoss_interfaces` messages.
- PolarBear's `pb2025_sentry_behavior` does not work unchanged: it expects `pb_rm_interfaces` and `auto_aim_interfaces/Target`, while the simulator publishes `rmoss_interfaces`. Change the subscriptions or write a bridge node.
- Navigation runs in SLAM mode without a prior map, and the map drifts with motion. The author advises against using it to judge accuracy; stable localization needs your own `.pcd` and `.yaml` of the 2027 field.
- The robot is PolarBear's standard sentry from `pb2025_robot_description` (mecanum chassis, gimbal, shooter). The README does not explain how to swap in another robot.
- License is Apache-2.0, but the README says field design rights stay with the original designers and asks users to confirm permission before commercial use or redistribution.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
