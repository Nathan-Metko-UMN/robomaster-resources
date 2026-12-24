# RoboMaster-SLAM: Mid-360 sentry navigation on ROS Noetic, SWU GKD, RMUL 2024

<!-- source: https://github.com/HaoqinHong/RoboMaster-SLAM -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS Noetic workspace and Docker setup log for a CPU-only RMUL 2024 sentry using a Livox Mid-360, FAST-LIO and move_base, by Southwest University's GKD team. -->

ROS 1 workspace and setup log for the autonomous sentry of team GKD (Southwest University), RMUL 2024. It uses a Livox Mid-360 lidar and FAST-LIO / Point-LIO based SLAM on a NUC, with ROS in Docker. The README covers installation and building, not mapping, tuning or match use.

[Repository](https://github.com/HaoqinHong/RoboMaster-SLAM) · C++ · GKD (Southwest University) · 2024 · license: not stated · last change 2026-01-06

## What you need

- Livox Mid-360 lidar
- Intel NUC class onboard computer; no GPU or CUDA needed
- RoboMaster C board connected by virtual serial port
- Ubuntu 22.04 host with Docker
- Docker image `osrf/ros:noetic-desktop-full`
- Livox-SDK2, Livox-SDK and livox_ros_driver2
- Eigen3 and glog
- ROS Noetic packages: move_base, move_base_flex, map_server, global_planner, TEB and DWA local planners
- ROS Noetic packages: serial, pcl_conversions, laser_filters, tf2_sensor_msgs, octomap

## Build and run

1. Install Docker, then `sudo docker pull osrf/ros:noetic-desktop-full`. Write a Dockerfile from that image adding `libeigen3-dev`, `libgoogle-glog-dev` and `vim`, and run `sudo docker build -f Dockerfile -t ros1 .`
2. Start the container with `sudo docker run --privileged --network host -it`, mounting `/dev`, `/tmp/.X11-unix` and your workspace folder, and passing `DISPLAY`. The full command is in the README.
3. Clone Livox-SDK2, then `mkdir build && cd build && cmake .. && make && sudo make install`. Build the older Livox-SDK the same way, but skip `mkdir`: the README enters its existing `build` folder.
4. Clone livox_ros_driver2 into `ws_livox/src/livox_ros_driver2`, with Livox-SDK2 cloned and built beside it in `src`. In the driver folder run `source /opt/ros/noetic/setup.sh` and `./build.sh ROS1`.
5. Test the driver: `source ../../devel/setup.sh`, then `roslaunch livox_ros_driver2 [launch file]`. The README example, `rviz_HAP.launch`, is for the HAP lidar.
6. Install the packages listed in README section 6 with `apt-get`. The README also points to a `rosenvironment.sh` file in `sentry_ros_3d` for this step.
7. In `sentry_ros_3d/src/simple_robot/udev` run `sudo sh setup.sh` to create the udev alias for the C board serial port.
8. In `sentry_ros_3d` run `catkin_make -DCATKIN_WHITELIST_PACKAGES="NAME"` for `robot_msgs`, `livox_ros_driver2`, `livox_ros_driver`, `fast_lio` in that order, then once with an empty name.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/HaoqinHong/RoboMaster-SLAM/blob/master/README.md) | Setup log in Chinese: Docker, Livox drivers, dependencies, udev, build order and error fixes |
| [`sentry_ros_3d/`](https://github.com/HaoqinHong/RoboMaster-SLAM/tree/master/sentry_ros_3d) | The catkin workspace; run the staged `catkin_make` commands here |
| `sentry_ros_3d/src/simple_robot/udev` | `setup.sh`, which creates the udev alias for the C board serial port |

## Good to know

- The README gives no launch command for the full navigation stack. It also omits mapping, localization, planner parameters, lidar network setup and the C board serial protocol, so read the launch files and source for these.
- The team moved from a Jetson NX to a NUC, which ruled out CUDA-based methods. They rely on ROS to spread work across CPU threads.
- Docker is used because the host runs Ubuntu 22.04, while the README says most current SLAM projects are based on ROS 1, which supports only Ubuntu 20.04 and older.
- The title names Point-LIO, but the build steps compile a package called `fast_lio`. The README does not say which algorithm runs on the robot.
- The sample `docker run` command mounts a desktop folder from the team's own NUC. Replace that path with yours.
- Run `conda deactivate` before building livox_ros_driver2. The team lost a long time to a build problem caused by an active Anaconda environment.
- If Livox-SDK fails to compile, add `#include <memory>` to `sdk_core/src/base/thread_base.h`.
- If `catkin_make` reports a parse error at `CMakeLists.txt:1` mentioning `toplevel.cmake`, delete the CMakeLists.txt in `src` and run `catkin_init_workspace` there.
- No license is stated and no accuracy, speed or CPU load figures are given. The GitHub description claims a third-place RMUL finish in 2023, the season before this setup.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
