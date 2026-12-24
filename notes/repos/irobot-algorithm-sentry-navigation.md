# sentry_navigation: ROS 1 sentry navigation stack, IRobot (Xidian University), 2024

<!-- source: https://github.com/IRobot-Algorithm/sentry_navigation -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: IRobot (Xidian) 2024 sentry navigation on ROS Noetic: Faster-LIO at about 200 Hz, fast_gicp relocalization, FAR Planner and a CMU local planner modified for omnidirectional drive. -->

Autonomous navigation workspace for the 2024 RoboMaster sentry of IRobot, Xidian University. It covers lidar localization, terrain analysis, global and local planning, path following, a decision state machine and USB communication. The README covers setup and launch but not tuning.

[Repository](https://github.com/IRobot-Algorithm/sentry_navigation) · C++ · IRobot (Xidian University) · 2024 · license: not stated · last change 2025-03-19 · **[Code tour](../code-tours/irobot-algorithm-sentry-navigation.md)**

## What you need

- ROS Noetic (ROS 1)
- Lidar with IMU data for Faster-LIO (models not stated in the README)
- Optional extra depth sensor for point cloud fusion, for example a RealSense D435
- Referee system UWB position, used to detect lost localization
- Embedded controller connected by USB
- Git LFS for the bundled third-party archives
- Eigen3, PCL, glog, SDL2, libusb 1.0, libudev
- ROS packages: rviz, cv-bridge, pcl-ros, costmap-2d, nav-core, navfn and others listed in the README
- Docker (optional, Dockerfile included)

## Build and run

1. Add the RealSense apt repository and install the system packages listed in the README, then copy the Eigen headers to `/usr/include/Eigen` as shown there.
2. Clone with `git clone git@github.com:IRobot-Algorithm/sentry_navigation.git`. Use `main` for the two-head sentry or the `spare-sentry` branch for the one-head sentry.
3. Fetch the third-party archives with `git lfs install` and `git lfs pull`.
4. Run the README shell loop that unpacks every archive in `thirdparty/` and runs each `install.sh`. The loop deletes the archives after unpacking.
5. Install the listed `ros-noetic-*` packages with `apt-get install`.
6. Build with `./build.sh` from the repository root.
7. Source `/opt/ros/noetic/setup.bash` and the workspace `devel/setup.bash`, then run `roslaunch nav_bringup sentry_nav.launch`.
8. Docker alternative: `docker build . -t sentry_navigation:latest`, then `docker run -it sentry_navigation:latest`, then source and launch as above.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/IRobot-Algorithm/sentry_navigation/blob/main/README.md) | Module overview, dependency commands, build, launch and Docker steps (Chinese) |
| [`src/`](https://github.com/IRobot-Algorithm/sentry_navigation/tree/main/src) | Source folder of the catkin workspace |
| [`thirdparty/`](https://github.com/IRobot-Algorithm/sentry_navigation/tree/main/thirdparty) | Third-party library archives stored with Git LFS, installed through their install.sh scripts |
| [`build.sh`](https://github.com/IRobot-Algorithm/sentry_navigation/blob/main/build.sh) | Build script for the workspace |
| [`Dockerfile`](https://github.com/IRobot-Algorithm/sentry_navigation/blob/main/Dockerfile) | Container image definition |
| [`.github/`](https://github.com/IRobot-Algorithm/sentry_navigation/tree/main/.github) | GitHub configuration; the README links a build workflow named build-CI.yaml |
| [`images/`](https://github.com/IRobot-Algorithm/sentry_navigation/tree/main/images) | Image folder |

## Good to know

- Localization: Faster-LIO was extended with forward prediction from IMU data through its internal error-state Kalman filter, giving a pose rate of about 200 Hz. An added transform matrix supports different lidar mounting positions.
- Relocalization: fast_gicp matches live point clouds to a prebuilt map and maintains the map to odom correction. The same thread restarts the LIO when its position strongly disagrees with the referee UWB, which the team found very accurate at the venue.
- Perception: pointcloud_repub crops the cloud before LIO, moves the undistorted cloud to the world frame and merges other sensors. Terrain analysis can limit which grid areas update according to the lidar field of view.
- Planning: FAR Planner builds global routes on a topological graph. The team reports good results in dynamic scenes and says its paths suit the local planner better than A* paths.
- The local planner is the CMU exploration planner, which picks from precomputed trajectories. Trajectory scoring was changed for omnidirectional motion.
- The path_follow module is a simple proportional follower. It also sends the decision commands for target following, gimbal control and spinning, so expect to edit it for another robot.
- Use the USB link: the README says the CAN communication has not been maintained for a long time.
- For another robot or field, expect to replace the prebuilt point cloud map, the static obstacles from obstacle_generator and the lidar transform. The README does not explain how to make the map or where the parameters are.
- No license is stated, so ask the team about reuse terms. The README sources `/devel/setup.bash` at the filesystem root; outside Docker you probably need the `devel` folder in your workspace.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
