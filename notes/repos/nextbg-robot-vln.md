# robot-vln: ROS 2 vision-language navigation on a RoboMaster S1 (InternVLA-N1)

<!-- source: https://github.com/NextBG/robot-vln -->
<!-- section: s1-ep/projects -->
<!-- about: ROS 2 Humble setup for vision-language navigation on a RoboMaster S1 with Livox Mid-360, GNSS and camera. InternVLA-N1 runs on a GPU server; driving by the model is not yet tested. -->

ROS 2 Humble platform that turns a DJI RoboMaster S1 into a robot that follows text instructions, with the InternVLA-N1 (DualVLN) model on a separate GPU server. By GitHub user NextBG. Sensors and model server run; closed-loop driving on the real robot is not done.

[Repository](https://github.com/NextBG/robot-vln) · Python · license: not stated · last change 2026-11-02

## What you need

- DJI RoboMaster S1 (mecanum wheel chassis), connected by micro-USB RNDIS; internal CAN is optional
- Livox Mid-360 lidar (not the S version), gigabit Ethernet, 9 to 27 V supply
- WHEELTEC G60 GNSS receiver (ATGM336H-5N, NMEA) over USB Type-C
- Generic USB UVC camera
- M11 mini PC with Intel N305, no discrete GPU, as onboard computer
- Ubuntu 22.04 and ROS 2 Humble on the onboard computer
- NVIDIA GPU server, 24 GB VRAM or more recommended, reachable over Wi-Fi or LAN, running InternNav
- Drivers: `jeguzzi/robomaster_ros`, `livox_ros_driver2` with Livox-SDK2, `usb_cam`, `nmea_navsat_driver`

## Build and run

1. On the onboard computer, not a development PC: `git clone https://github.com/NextBG/robot-vln.git ~/robot-vln && cd ~/robot-vln`
2. Find the Ethernet interface name with `ip -br link`, then run `LIDAR_IFACE=enp1s0 USE_CN_MIRROR=1 ./scripts/onboard/setup_all.sh` with your name in place of `enp1s0`. Log in again afterwards.
3. Set up the GPU server by following `docs/setup/gpu-server.md`. Pass your camera calibration to it with `--intrinsic` (the author uses `493.4 494.0 325.3 241.0`).
4. Check the sensors with `scripts/onboard/check_hardware.sh`. Fill in `extrinsics.yaml` and `99-vln-robot.rules` for your robot.
5. Start the robot: `ros2 launch vln_robot_bringup robot.launch.py serial_number:=<S1 serial number>`
6. Start the navigation client: `ros2 launch vln_robot_client vln.launch.py server_url:=http://<GPU server IP>:5801/eval_dual`
7. Send an instruction: `ros2 topic pub --once /vln/instruction std_msgs/String "data: 'Go forward and stop at the door.'"`
8. Optional web dashboard: `ros2 launch vln_robot_web web.launch.py`, then open `http://<robot IP>:8080/`. `scripts/onboard/install_web_service.sh` starts it at boot.

## Where things are

| Path | What is there |
|---|---|
| `docs/hardware/` | Notes per device: low-level control, wiring, parameters and pitfalls |
| `docs/vln/sota-survey.md` | Comparison of vision-language navigation methods and the choice of InternVLA-N1 |
| `docs/setup/gpu-server.md` | GPU server installation |
| `docs/web/dashboard.md` | Web monitoring and remote control page |
| `docs/navigation/dishui-lake-loop.md` | GPS waypoint route around a lake |
| `scripts/onboard/` | Install scripts 00 to 05, hardware check and udev rules for the onboard computer |
| `ros2_ws/src/vln_robot_bringup/` | Launch and config for chassis, camera, lidar, GNSS and TF |
| `ros2_ws/src/vln_robot_client/` | HTTP model client, lidar-to-depth projection and safety stop |
| `ros2_ws/src/vln_robot_nav/` | GPS waypoint following |
| `ros2_ws/src/vln_robot_web/` | Web dashboard, driver process hosting and reconnection |
| [`server/`](https://github.com/NextBG/robot-vln/tree/main/server) | HTTP service wrapper for InternVLA-N1 on the GPU server |
| [`tools/`](https://github.com/NextBG/robot-vln/tree/main/tools) | Standalone test scripts, such as `s1_wheel_test.py` |

## Good to know

- This is a research platform on a consumer S1. The README shows no link to a RoboMaster competition robot, team or season, and mentions no shooter, armor plate or referee system functions.
- The README header still says environment setup, but its roadmap is further along: sensors work on the onboard computer and the inference service runs at 0.2 to 0.5 s per step.
- Not finished: extrinsic measurement, ground odometry scale, a dry run with the wheels disconnected, and low-speed driving with the model. GPS route following has only been simulated.
- The N305 cannot run a 7B-class vision-language model, so the robot sends sensor data over HTTP and executes the returned discrete actions or trajectory. Driving by instruction depends on the network link.
- Depth for the model comes from Mid-360 points projected into the camera view. The roadmap also lists lidar plus monocular depth completion as done.
- Velocity commands from the model go through a `safety_stop` node that also reads the lidar before they reach the S1 driver.
- Camera calibration in the repository fits the author's camera only: 640x480, 66 degree horizontal field of view, 0.10 px RMS error. Recalibrate for another camera.
- For another robot, change the lidar and host IP addresses (192.168.1.156 and 192.168.1.101), sensor extrinsics, USB device IDs and S1 serial number. Another chassis also needs its own `/cmd_vel` and `/odom` driver.
- No license is stated. Manufacturer files such as the G60 manual are kept in `vendor/`, which is not in the repository.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
