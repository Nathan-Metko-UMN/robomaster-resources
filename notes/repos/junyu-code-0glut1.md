# 0glut1: ROS 1 sentry workspace of the "Qunxing" (Star Cluster) RoboMaster team

<!-- source: https://github.com/junyu-code/0glut1 -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS Noetic sentry workspace with Livox MID-360 mapping, path planning, armor plate tracking, serial link and 3v3 decision code; paths are hard-coded to the original robot. -->

ROS Noetic workspace for a real sentry robot from a team called Qunxing (roughly "Star Cluster"). It combines LiDAR mapping, terrain analysis, path planning, armor plate detection and tracking, serial link and 3v3 decision code. The README gives no test results or completeness status.

[Repository](https://github.com/junyu-code/0glut1) · C++ · license: not stated · last change 2026-08-17

## What you need

- Ubuntu 20.04
- ROS Noetic
- Catkin Tools
- Livox MID-360 LiDAR
- Hikvision industrial camera
- Git LFS for simulation scenes, point clouds and models
- Embedded controller that speaks the `rm_serial` protocol

## Build and run

1. Get the code: `git lfs install`, then `git clone https://github.com/junyu-code/0glut1.git` and `cd 0glut1`. Confirm that `git lfs pull` has completed.
2. Replace the `/home/rm/0glut1` paths, including the model paths in the vision nodes, and set the serial device, LiDAR network and camera configuration for your robot.
3. Install dependencies: `source /opt/ros/noetic/setup.bash`, then `rosdep install --from-paths src --ignore-src -r -y`.
4. Build: `catkin init`, `catkin build`, then `source devel/setup.bash`.
5. If Catkin did not create `src/CMakeLists.txt` automatically, run `catkin_init_workspace src`.
6. Start the whole robot: `roslaunch rm_node all.launch`.
7. Optional start at boot: read `start.sh` first, then `chmod +x start.sh` and `./start.sh`. It sets CPU performance mode, deletes old ROS logs and launches `rm_node/all.launch`. It involves `sudo` permission setup.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/junyu-code/0glut1/blob/main/README.md) | Module table, build and launch steps (Chinese) |
| [`RoboMaster.txt`](https://github.com/junyu-code/0glut1/blob/main/RoboMaster.txt) | Notes on building, networking, autostart and debugging on the real robot |
| [`src/`](https://github.com/junyu-code/0glut1/tree/main/src) | ROS packages; the module names below come from the README table, not from a listing of this folder |
| rm_node (package) | 3v3 sentry decision code and the full-robot launch file `all.launch` |
| fast_lio_sam and Point-LIO (packages) | LiDAR-inertial odometry and mapping |
| terrain_analysis and terrain_analysis_ext (packages) | Near-field height, moving obstacles and traversability; far-field extension with connectivity and overhead obstacle filtering |
| local_planner and far_planner (packages) | Local path following and global path planning |
| rm_hikcamera, rm_identify, rm_tracker (packages) | Hikvision image capture, target detection and armor plate tracking |
| rm_serial and rm_msgs (packages) | Serial protocol to embedded control and custom ROS messages |
| [`Model/`](https://github.com/junyu-code/0glut1/tree/main/Model) | Model files used by the vision nodes |
| [`maps/`](https://github.com/junyu-code/0glut1/tree/main/maps) | Map files |
| [`start.sh`](https://github.com/junyu-code/0glut1/blob/main/start.sh) | Boot script for the real robot; two sibling scripts are named for rosbag recording and for matches without rosbag recording |

## Good to know

- Paths are tied to the original robot: the workspace is expected at `/home/rm/0glut1`, and the vision nodes still use absolute model paths. Serial port, LiDAR network and camera settings also need changing.
- The decision code is written for 3v3 matches. The README does not mention logic for other match formats.
- Two LiDAR odometry and mapping packages are included, FAST-LIO-SAM and Point-LIO. The README does not say which one `all.launch` uses.
- The README gives no measured results: no localization error, detection rate, frame rate or driving speed. It also names no onboard computer model.
- The embedded control firmware is not mentioned. To use another main controller, match the protocol in `rm_serial` and the messages in `rm_msgs`.
- `vehicle_simulator` holds planner launch configuration for the real robot plus simulation scenes. The README gives no steps for running a simulation.
- No license is stated for the repository as a whole. It bundles original or modified third-party projects (FAST-LIO-SAM, Point-LIO, Livox ROS Driver, FAR Planner, Velodyne Simulator), and the README says to follow the license in each subfolder.
- The top level also has a folder of other reference configuration files and a folder named for an Ackermann steering model. The README explains neither.
- Created 2026-08-16 and last changed 2026-08-17. The README names no season.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
