# PingpongPickRobot: ping-pong ball pickup and color sorting on a RoboMaster EP

<!-- source: https://github.com/Ryankreys/PingpongPickRobot -->
<!-- section: s1-ep/projects -->
<!-- about: RoboMaster EP robot that maps a closed field, patrols it, and picks up and sorts yellow and white ping-pong balls using ROS 2 Humble and YOLO; grasping is not yet calibrated. -->

Software that makes a RoboMaster EP patrol a mapped, enclosed field, find yellow and white ping-pong balls with YOLO, pick them up with its arm and sort them by color. By GitHub user Ryankreys; no team is named. Mapping, localization, route generation and detection are reported as tested; grasping and sorting still need calibration.

[Repository](https://github.com/Ryankreys/PingpongPickRobot) · Python · license: not stated · last change 2026-06-03

## What you need

- RoboMaster EP with robotic arm and gripper, connected by USB (RNDIS network)
- Jetson Orin NX
- YDLIDAR 2D lidar on USB serial (model not stated)
- USB camera (model not stated)
- Arduino on USB serial at 115200 baud, with a sorting servo on pin D9
- ROS 2 Humble with Nav2, AMCL, `map_server` and `slam_toolbox`
- `robomaster_ros` with the RoboMaster SDK, and `ydlidar_ros2_driver`
- OpenCV and a trained YOLO model file, `best.pt`
- Windows PC to run the PowerShell deployment script

## Build and run

1. Run the PowerShell deployment script on Windows to copy files to the Jetson. Put `best.pt` in `/home/aaa/pingpong_patrol/`, `nav2_ep_params.yaml` in its `config/` folder, and `final_field.yaml` and `final_field.pgm` in `/home/aaa/maps/`.
2. Source ROS 2 and `~/ydlidar_ws`, then run `ros2 launch robomaster_ros main.launch model:=ep conn_type:=rndis camera:=false arm:=true gripper:=true led:=false speaker:=false battery:=false chassis:=true chassis_timeout:=0.5`
3. Start the lidar node `ydlidar_ros2_driver_node` with `ydlidar.yaml`, then publish its pose: `ros2 run tf2_ros static_transform_publisher 0.10 0 0.15 0 0 3.14159 base_link laser_frame`
4. If there is no map yet, launch `slam_toolbox online_async_launch.py` with `slam_toolbox_ep.yaml`, then run `start_auto_mapping.sh`. Check the resulting `auto_field` map, copy it to `final_field` and fix the image name in the YAML.
5. Launch `nav2_bringup localization_launch.py` with the saved map and `nav2_ep_params.yaml`, then `nav2_bringup navigation_launch.py` with the same parameter file.
6. Choose the patrol area: `bash /home/aaa/pingpong_patrol/select_patrol_region.sh`
7. Start the task: `bash /home/aaa/pingpong_patrol/start_pick_sort.sh`
8. To stop the robot in an emergency: `bash /home/aaa/pingpong_patrol/emergency_stop.sh`

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Ryankreys/PingpongPickRobot/blob/main/README.md) | Full documentation in English and Chinese: wiring, data flow, launch commands, status |
| [`PingpongPickCode/`](https://github.com/Ryankreys/PingpongPickRobot/tree/main/PingpongPickCode) | By its name, the main code; its contents were not listed. The README names `pingpong_pick_sort.py`, `pingpong_patrol_detector.py` and `lidar_auto_mapper.py` as the main programs |
| [`arduino_sort_servo.ino`](https://github.com/Ryankreys/PingpongPickRobot/blob/main/arduino_sort_servo.ino) | Arduino firmware that moves the sorting servo on serial commands `L`, `R` and `C` |
| [`jetson_launchers/`](https://github.com/Ryankreys/PingpongPickRobot/tree/main/jetson_launchers) | Shell scripts for region selection, mapping, pickup, emergency stop, a narrow-field Nav2 fix and motion diagnosis |
| [`visual_model/`](https://github.com/Ryankreys/PingpongPickRobot/tree/main/visual_model) | By its name, the vision model; its contents were not listed |

## Good to know

- This is not a competition robot project: it uses the RoboMaster EP education robot, and the README mentions no RMUC or RMUL task.
- Still to be calibrated: grasp trigger position for the final camera mount, pickup success rate, servo angle and chute position. There are no success statistics yet for the full test with two yellow and two white balls.
- The README lists the pickup and sorting program structure as implemented and tested, but gives no measured grasp rate, detection accuracy or speed.
- Paths are hard-coded to the user `aaa`, for example `/home/aaa/maps/`. Change them if your Jetson uses another user name.
- The README file tree does not match the top level: it shows the Python programs and a `maps/` folder at the root, but neither is there. Look in `PingpongPickCode/` first.
- The README tells you to supply `best.pt`, `nav2_ep_params.yaml` and the map files yourself. The top-level listing does not show whether copies are included.
- Installation of ROS 2 packages, the robot driver and Python dependencies is not explained, and neither is YOLO training. No YOLO version is given.
- The lidar transform (0.10 m forward, 0.15 m up, 180 degrees of roll, as for an upside-down lidar) fits the author's mount. Measure and change it for yours.
- No license is stated. The repository was created and last changed on 2026-06-03.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
