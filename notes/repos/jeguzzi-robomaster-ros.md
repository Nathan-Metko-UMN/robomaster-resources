# ROS 2 driver, messages and URDF models for the RoboMaster EP and S1

<!-- source: https://github.com/jeguzzi/robomaster_ros -->
<!-- section: s1-ep/ros -->
<!-- about: Known problems and fixes from the issue threads of jeguzzi/robomaster_ros. -->

Wraps a patched DJI Python SDK and exposes camera, odometry, gimbal, arm, gripper, LEDs and armor hits as ROS 2 topics and actions. Supports Foxy through Lyrical, with Docker files. An S1 must first be modified to accept the SDK.

[Repository](https://github.com/jeguzzi/robomaster_ros) · Python · license: MIT · last change 2026-10-02 · **[Code tour](../code-tours/jeguzzi-robomaster-ros.md)**

## Known problems and fixes

- **RoboMaster S1 joins the Wi-Fi in STA mode, but the ROS 2 driver fails to connect** Expected on an unmodified S1: the RoboMaster SDK, which this driver wraps, does not officially support it. Issue #2 confirms the driver needs the S1 hack. The robot software must be modified first (see the DJI forum), then test with the plain Python SDK. ([issue 19](https://github.com/jeguzzi/robomaster_ros/issues/19))
- **ROS Humble (Python 3.10) setup and Docker build fail installing rm-libmedia-codec; wheels need Python 3.11+** Owner's workaround, build from source: python3 -m pip install git+https://github.com/jeguzzi/RoboMaster-SDK.git#"egg=rm_libmedia_codec&subdirectory=lib/libmedia_codec" ([issue 20](https://github.com/jeguzzi/robomaster_ros/issues/20))
- **Host lists topics from the driver container but gets no data; rqt_graph and RViz2 fail, same ROS_DOMAIN_ID** The owner normally sets all three of these on each docker compose service: network_mode: host, pid: host, ipc: host. The reporter had only network_mode: host. Suggested, not confirmed by the reporter. ([issue 13](https://github.com/jeguzzi/robomaster_ros/issues/13))
- **Driver on ROS 2 Humble in WSL2 or Docker cannot find the robot** Owner's debug order: 1) connect with the official RoboMaster app, 2) connect with a Python SDK example such as 05_sta_conn.py using the right mode (ap or sta), 3) only then start ROS 2 with the same mode in the launch file. Suggested, not confirmed. ([issue 15](https://github.com/jeguzzi/robomaster_ros/issues/15))
- **Launch fails: "pkg_resources.DistributionNotFound: The 'robomaster' distribution was not found"** The Python used by ROS 2 cannot see the RoboMaster SDK, here probably because of miniconda. Install RoboMaster-SDK with the system Python that ROS 2 uses. The reporter thanked the owner for the solution. ([issue 7](https://github.com/jeguzzi/robomaster_ros/issues/7))
- **Robot creeps or rotates slowly with no command on cmd_vel** The robot holds position using its own state estimate, so a wrong estimate makes it move. Calibrate the IMU (accelerometer and gyroscope) in the RoboMaster app. Slow rotation in place is very probably gyroscope bias. Suggested, not confirmed. ([issue 11](https://github.com/jeguzzi/robomaster_ros/issues/11))
- **EP arm falls apart in Gazebo: only 1 joint between triangle_link and arm_1_link instead of 3** URDF cannot describe closed kinematic chains, so two joints come loose on import. Gazebo needs a custom plugin to keep the loops closed. The owner simulates the arm in CoppeliaSim instead (jeguzzi/robomaster_sim). The same limit applies to Isaac Gym (#14). ([issue 6](https://github.com/jeguzzi/robomaster_ros/issues/6))
- **How to play a wav file on the robot through the ROS 2 driver?** Confirmed working: ros2 action send_goal /play robomaster_msgs/action/PlaySound "{file: '<path to the wavfile>'}" --feedback. It uploads the file by FTP, gives it an ID (printed in the console) and plays it. ([issue 12](https://github.com/jeguzzi/robomaster_ros/issues/12))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
