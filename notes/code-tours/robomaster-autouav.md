# Code tour: AutoUAV: self-localizing drone with ROS and ArduPilot, RoboMaster (DJI), RMUA 2023

<!-- source: https://github.com/RoboMaster/AutoUAV -->
<!-- section: autonomy/drone-autonomy -->
<!-- about: ROS 1 code for a DJI Avata based drone that localizes with a D430 camera and ORB-SLAM3, then flies hover, position and velocity tests through ArduPilot. -->

ROS 1 workspace for a drone built on DJI Avata, Jetson Xavier NX and ArduPilot. It localizes with a D430 stereo camera and flies hover, position and velocity tests in GUIDED mode. The examples look complete, but there is no landing, obstacle avoidance or mission code.

[Repository](https://github.com/RoboMaster/AutoUAV) · DJI RoboMaster (official) · 2023 · license: GPL-3.0 · commit `99adb0a` of 2023-10-27 · [README notes](../repos/robomaster-autouav.md)

## How it runs

1. Launch: `apm_d430_slam.launch` in `d430_slam/launch` starts the SLAM node through `d430_slam.launch`, then the bridge and MAVROS through `apm_bridge_mavros.launch` in `apm_d430_bridge`.
2. Camera: `realsense::D430` in `d430_camera.cpp` opens infrared streams 1 and 2 at 640x480, 30 fps. A detached thread stores the newest left and right images with a system clock time.
3. SLAM: a 0.077 s timer (about 13 Hz) calls `Slam::image_grap()` in `orbslam.cpp`. It passes the image pair to ORB-SLAM3 `TrackStereo` in `STEREO` mode with the viewer off.
4. Frame change: `orbslam.cpp` inverts the ORB-SLAM3 pose, rotates it with the fixed quaternion `Qflu2w`, and publishes `geometry_msgs/PoseStamped` on `/d430_camera/pose` in frame `map`.
5. Bridge: `poseCallback()` in `apm_d430_bridge.cpp` forwards each pose unchanged to `/mavros/vision_pose/pose`. MAVROS passes it to the flight controller.
6. Health: `publishSystemStatus()` in `apm_d430_bridge.cpp` sends `CompanionProcessStatus` (component 197) at about 1 Hz. If poses stop for over 0.5 s, it reports `MAV_STATE_FLIGHT_TERMINATION`.
7. Origin: `set_origin.py` sends a fixed GPS origin and home position twice on `/mavlink/to`, so local position can work without GPS. No launch file shown starts it, so run it separately.
8. Flight start: `offboard_test_node.cpp`, also not in any launch file, builds one flight class. Its constructor waits for the flight controller, requests `GUIDED`, arms, and calls takeoff to 1.5 m.
9. Hover or position: `offboard_rover.cpp` sends one fixed setpoint at 10 Hz. `offboard_postest.cpp` compares `/d430_camera/pose` with the current waypoint, sends it at 10 Hz and moves on when within 0.2 m.
10. Velocity: `offboard_veltest.cpp` runs four PID loops on each `/mavros/local_position/pose` message and publishes velocity and yaw rate on `mavros/setpoint_raw/local` at 50 Hz.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/RoboMaster/AutoUAV/blob/99adb0a3cb0db2fca62bc49f473442898851e3f2/README.md) | Short Chinese overview: hardware platform, folder guide, and a warning about the rubber bands that suspend the flight controller |
| [`docs/`](https://github.com/RoboMaster/AutoUAV/tree/99adb0a3cb0db2fca62bc49f473442898851e3f2/docs) | Chinese build manual (Markdown), parts list (xlsx) and wiring drawings (odg). The manual text was not part of the source read for this tour |
| [`catkin_ws_d430_ros/src/d430_slam/launch/apm_d430_slam.launch`](https://github.com/RoboMaster/AutoUAV/blob/99adb0a3cb0db2fca62bc49f473442898851e3f2/catkin_ws_d430_ros/src/d430_slam/launch/apm_d430_slam.launch) | Top-level launch for ArduPilot: SLAM, bridge and MAVROS |
| [`catkin_ws_d430_ros/src/d430_slam/src/node/d430_camera.cpp`](https://github.com/RoboMaster/AutoUAV/blob/99adb0a3cb0db2fca62bc49f473442898851e3f2/catkin_ws_d430_ros/src/d430_slam/src/node/d430_camera.cpp) | Class `realsense::D430`: stereo infrared capture through librealsense2 |
| [`catkin_ws_d430_ros/src/d430_slam/src/node/orbslam.cpp`](https://github.com/RoboMaster/AutoUAV/blob/99adb0a3cb0db2fca62bc49f473442898851e3f2/catkin_ws_d430_ros/src/d430_slam/src/node/orbslam.cpp) | Class `realsense::Slam`: ORB-SLAM3 call, axis conversion, pose publisher |
| [`catkin_ws_d430_ros/src/d430_slam/config/settings.yaml`](https://github.com/RoboMaster/AutoUAV/blob/99adb0a3cb0db2fca62bc49f473442898851e3f2/catkin_ws_d430_ros/src/d430_slam/config/settings.yaml) | ORB-SLAM3 settings: camera intrinsics, stereo baseline, ORB feature counts |
| [`catkin_ws_d430_ros/src/apm_d430_bridge/src/nodes/apm_d430_bridge.cpp`](https://github.com/RoboMaster/AutoUAV/blob/99adb0a3cb0db2fca62bc49f473442898851e3f2/catkin_ws_d430_ros/src/apm_d430_bridge/src/nodes/apm_d430_bridge.cpp) | Class `APM_D430_Bridge`: pose relay to MAVROS and companion status heartbeat |
| [`catkin_ws_d430_ros/src/apm_d430_bridge/launch/`](https://github.com/RoboMaster/AutoUAV/tree/99adb0a3cb0db2fca62bc49f473442898851e3f2/catkin_ws_d430_ros/src/apm_d430_bridge/launch) | MAVROS serial port and baud rate, plus static transforms for the camera mount |
| [`catkin_ws_d430_ros/set_origin.py`](https://github.com/RoboMaster/AutoUAV/blob/99adb0a3cb0db2fca62bc49f473442898851e3f2/catkin_ws_d430_ros/set_origin.py) | Sends the fake GPS origin and home position over MAVLink |
| [`catkin_ws_d430_ros/src/offboard/src/node/offboard_test_node.cpp`](https://github.com/RoboMaster/AutoUAV/blob/99adb0a3cb0db2fca62bc49f473442898851e3f2/catkin_ws_d430_ros/src/offboard/src/node/offboard_test_node.cpp) | Entry point for flight tests. Choose the test by commenting lines in or out |
| [`catkin_ws_d430_ros/src/offboard/src/node/offboard_rover.cpp`](https://github.com/RoboMaster/AutoUAV/blob/99adb0a3cb0db2fca62bc49f473442898851e3f2/catkin_ws_d430_ros/src/offboard/src/node/offboard_rover.cpp) | Hover at 1.5 m with a constant yaw rate |
| [`catkin_ws_d430_ros/src/offboard/src/node/offboard_postest.cpp`](https://github.com/RoboMaster/AutoUAV/blob/99adb0a3cb0db2fca62bc49f473442898851e3f2/catkin_ws_d430_ros/src/offboard/src/node/offboard_postest.cpp) | Position-controlled waypoint loop |
| [`catkin_ws_d430_ros/src/offboard/src/node/offboard_veltest.cpp`](https://github.com/RoboMaster/AutoUAV/blob/99adb0a3cb0db2fca62bc49f473442898851e3f2/catkin_ws_d430_ros/src/offboard/src/node/offboard_veltest.cpp) | Velocity-controlled waypoint loop using `RM::PIDController` from `offboard/utils/` |
| [`catkin_ws_d430_ros/src/px4_d430_bridge/`](https://github.com/RoboMaster/AutoUAV/tree/99adb0a3cb0db2fca62bc49f473442898851e3f2/catkin_ws_d430_ros/src/px4_d430_bridge) | Near copy of the bridge under the class name `PX4_D430_Bridge`, with its own launch files |
| [`files/`](https://github.com/RoboMaster/AutoUAV/tree/99adb0a3cb0db2fca62bc49f473442898851e3f2/files) | ArduCopter 4.3.3 firmware, two flight controller parameter files, two carrier board driver packages (4.6.2 and 5.0.2), and a transmitter setup file |
| [`models/`](https://github.com/RoboMaster/AutoUAV/tree/99adb0a3cb0db2fca62bc49f473442898851e3f2/models) | STEP models: side guards and brackets, battery and camera mounts, fan plate, flight controller plate |

## To run it on your robot

- `orbslam.cpp`: replace the absolute paths `/home/nvidia/Softwares/ORB_SLAM3/Vocabulary/ORBvoc.txt` and `/home/nvidia/catkin_ws_d430_ros/src/d430_slam/config/settings.yaml`. ORB-SLAM3 must be installed separately.
- `settings.yaml`: enter your own camera's values. Current ones are fx = fy = 382.328, cx 319.108, cy 236.605 px, baseline 0.0500961 m, 640x480.
- `apm_d430_bridge/launch/apm_bridge_mavros.launch`: set `fcu_url` for your wiring. The default is `/dev/ttyTHS0:921600`. The PX4 variant, `bridge_mavros.launch`, uses `/dev/ttyTHS1:115200`.
- `apm_d430_bridge/launch/bridge.launch`: set the camera offset, now 0.08 m forward of `base_link`. The bridge code does not apply this offset to the pose, so check how your flight controller handles it.
- `orbslam.cpp`: `Qflu2w` (0.5, -0.5, 0.5, -0.5) is a fixed axis conversion with no mount angle. Change it if your camera is tilted or does not face forward.
- `offboard_postest.cpp` and `offboard_veltest.cpp`: edit the waypoints for your space. They trace a 3 m by 2 m rectangle at 2 m height. Takeoff height is `srv_takeoff.request.altitude`, 1.5 m.
- `offboard_veltest.cpp`: retune the X, Y, Z and yaw gains. Output limits are 2.5 m/s in X and Y, 1.5 m/s in Z and 1.575 rad/s in yaw. The PID has no time step, so gains depend on the pose rate.
- For PX4: all three flight classes request the mode `GUIDED`, which is an ArduPilot name. Change `custom_mode` and the wait loops in each `offboard_*.cpp` file.

## Worth reusing

- `apm_d430_bridge`: relays any `PoseStamped` source to `/mavros/vision_pose/pose` with a status heartbeat. Needs ROS 1, tf and `mavros_msgs`. Change the input topic in `apm_d430_bridge.cpp`.
- `set_origin.py`: GPS origin and home setup for indoor ArduPilot flight. Needs rospy, pymavlink and MAVROS.
- `offboard/utils/pid.h` and `pid.cpp`: small incremental PID with an output limit and no ROS dependency. It has no reset function.
- `d430_camera.h` and `d430_camera.cpp`: threaded stereo infrared capture with no ROS calls. Needs librealsense2 and OpenCV 4. Fix the image copy first (see the warnings).
- `offboard_rover.cpp`: compact example of the connect, `GUIDED`, arm, takeoff and setpoint sequence through MAVROS.
- `orbslam.cpp`: ORB-SLAM3 stereo wrapper with the conversion to forward-left-up axes. Needs ORB-SLAM3, Eigen and Sophus.

## Watch out

- Starting the flight node arms the motors and takes off without asking. The code does not confirm `GUIDED` mode, ignores the takeoff result and has no landing step, position limits or low-battery check. Do first tests with propellers off.
- The default test is `OffboardRover`. It holds x 0, y 0, z 1.5 m but also commands `yaw_rate` 0.7 rad/s, so the drone turns continuously while hovering.
- `image_grap()` never checks the ORB-SLAM3 tracking state and always publishes a pose. The bridge only notices when messages stop, not when tracking is lost.
- The bridge status never becomes `MAV_STATE_ACTIVE`: the confidence check is commented out. After one timeout it stays at `MAV_STATE_FLIGHT_TERMINATION` until restart, even if poses return.
- `offboard_veltest.cpp` updates velocity only when a pose arrives, but a timer sends it at 50 Hz. If poses stop, the node keeps sending the last velocity.
- Time bugs in `orbslam.cpp`: ORB-SLAM3 gets whole seconds because of integer division, and `stamp.nsec` gets the full nanosecond count, cut to 32 bits, instead of the remainder.
- `d430_camera.cpp` wraps camera frame memory without copying it, and the thread replaces that frame outside the lock. `get_stereo_images()` could then clone a reused buffer.
- `d430_slam_px4.launch` starts `apm_d430_bridge`, not `px4_d430_bridge`. On licensing, `LICENSE` is GPL-3.0, but many file headers carry a joke MIT notice. Clarify before reusing code.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
