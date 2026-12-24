# Tianracer: ROS autonomous race car stack with Gazebo simulation, by Tianbot

<!-- source: https://github.com/tianbot/tianracer -->
<!-- section: autonomy/planning-control -->
<!-- about: ROS 1 stack for Tianbot's Jetson-based, car-steered race cars, with Gazebo simulation, three SLAM options, and TEB, L1 and reactive navigation. -->

ROS packages for Tianbot's commercial car-like race cars (1:10 to 1:5 scale, NVIDIA Jetson). They cover drivers, SLAM, map-based and reactive navigation, and Gazebo simulation with one or two cars. It is not a RoboMaster robot. Object detection, traffic light detection and lane keeping are listed as goals.

[Repository](https://github.com/tianbot/tianracer) · Python · license: GPL-3.0 · last change 2026-10-09

## What you need

- ROS 1 with a catkin workspace (ROS and Ubuntu versions not stated)
- Gazebo and RViz for simulation
- Computer on the car: NVIDIA Jetson Nano, TX2, NX, Xavier or Orin
- Chassis: brushless motor, steering servo, TianBoard Mini controller
- Lidar: Slamtec (RPLIDAR A1 on the basic car), Osight, Richbeam or Livox
- Camera: 1080p undistorted fisheye USB 3.0, or RGBD
- DJI DT7 remote controller
- LiPo battery (voltage not stated)
- GPS (optional)

## Build and run

1. Build: `cd ~/catkin_ws/src/`, `git clone https://github.com/tianbot/tianracer.git`, then `cd ~/catkin_ws && catkin_make`.
2. Full simulation demo (world, map, car, controllers, AMCL, TEB, RViz): `roslaunch tianracer_gazebo demo_tianracer_teb_nav.launch`.
3. Simulated car only, to check controllers, odometry and TF: `roslaunch tianracer_gazebo tianracer_bringup.launch`. Race timing, in another terminal: `roslaunch tianracer_sim_referee referee.launch`.
4. Real car, all parts at once: `roslaunch tianracer_bringup tianracer_bringup.launch`. Base only: `roslaunch tianracer_core tianracer_core.launch`.
5. Map with the car running: `roslaunch tianracer_slam tianracer_gmapping.launch`. Alternatives: `tianracer_hector.launch`, or `gazebo/gazebo_cartographer_2d.launch` in Gazebo.
6. Save a Gazebo map to `tianracer_gazebo/maps/`: `roslaunch tianracer_slam gazebo/gazebo_map_save.launch`. The generic `map_save.launch` writes to `tianracer_slam/maps/`.
7. Navigate on a saved map: `roslaunch tianracer_navigation tianracer_teb_nav.launch use_rviz:=true map_file:=tianbot_office`. For the L1 controller use `tianracer_l1_nav.launch`.
8. Reactive demo, with the car already running: `roslaunch tianracer_navigation wall_following.launch use_rviz:=true`, or `follow_the_gap.launch`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/tianbot/tianracer/blob/main/README.md) | English instructions: simulation, mapping, navigation, referee |
| [`tianracer_gazebo/`](https://github.com/tianbot/tianracer/tree/main/tianracer_gazebo) | Worlds, robot model, controllers, demo launches; two-car launches in `launch/swarm/` |
| [`tianracer_navigation/`](https://github.com/tianbot/tianracer/tree/main/tianracer_navigation) | TEB, L1, wall following and follow-the-gap launches |
| [`tianracer_slam/`](https://github.com/tianbot/tianracer/tree/main/tianracer_slam) | GMapping, Hector and Cartographer launches, map saving |
| [`tianracer_bringup/`](https://github.com/tianbot/tianracer/tree/main/tianracer_bringup) | Real-car startup: lidar, cameras, GPS |
| [`tianracer_core/`](https://github.com/tianbot/tianracer/tree/main/tianracer_core) | Launch for the car base |
| [`tianracer_description/`](https://github.com/tianbot/tianracer/tree/main/tianracer_description) | Meshes and TF-related model resources |
| [`tianracer_rviz/`](https://github.com/tianbot/tianracer/tree/main/tianracer_rviz) | Generic RViz views |
| [`tianracer_sim_referee/`](https://github.com/tianbot/tianracer/tree/main/tianracer_sim_referee) | Simulation race timing; core logic is a compiled `.so` |
| [`tianracer.rosinstall`](https://github.com/tianbot/tianracer/blob/main/tianracer.rosinstall) | Workspace source list; the README does not explain it |
| [`cartographer_ros.rosinstall`](https://github.com/tianbot/tianracer/blob/main/cartographer_ros.rosinstall) | Separate source list for Cartographer; the README does not explain it |

## Good to know

- Steering is car-like (Ackermann). `cmd_vel_to_ackermann_drive.py` converts `move_base` velocity commands, so a mecanum, omni wheel or swerve chassis needs a different output stage, robot model and planner settings.
- Stated top speed is 3 m/s for the basic car and 10 m/s for the pro version. The README gives no lap times, localization accuracy or planner comparison.
- The race-timing referee ships its logic only as `_referee_core.so`. Gate geometry is compiled in, unsupported worlds are rejected, and only verified `tianracer_racetrack` runs can be submitted. It is unrelated to the RoboMaster referee system.
- The README says not to use `navigation.launch`, `tianracer_gmapping.launch` or `spawn_model.launch` in `tianracer_gazebo/launch/` as main entry points for now.
- `wall_following.launch` needs only lidar. `follow_the_gap.launch` is grouped as no-map navigation but still starts `map_server` and AMCL.
- The install section gives only clone and `catkin_make`. It does not name the ROS distribution, list dependencies or explain the two `.rosinstall` files.
- The README does not describe wiring or TianBoard Mini firmware. The car is sold complete on Taobao, and a more detailed manual, in Chinese, is at docs.tianbot.com/tianracer.
- The car is based on HyphaROS RaceCar, and the Gazebo simulation was imported from Lord-Z/ackermann_gazebo.
- License is GPL-3.0. The repository was last changed on 2026-10-09.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
