# Code tour: ICRA 2024 Sim2Real baseline: RoboMaster EP block-sorting client, AIR-DISCOVER

<!-- source: https://github.com/AIR-DISCOVER/ICRA2024-Sim2Real-RM -->
<!-- section: autonomy/ai-challenge -->
<!-- about: ROS Noetic baseline for a RoboMaster EP that reads three digits, navigates with Cartographer and TEB, and grasps and places marked blocks in simulation or on the real robot. -->

ROS Noetic client in Docker for a RoboMaster EP with arm, lidar, RGB-D camera and NUC, or its Habitat simulation. It reads three digits, fetches the matching blocks, places them at stations and parks. The full game sequence is present, but failure handling is weak.

[Repository](https://github.com/AIR-DISCOVER/ICRA2024-Sim2Real-RM) · AIR-DISCOVER (Tsinghua University) · 2024 · license: GPL-2.0 · commit `ad3c393` of 2024-02-26

## How it runs

1. `scripts/launch.sh` creates the Docker network, ROS core, server and client containers, per the README. Passing `bash` creates the client without starting the game. The script text was not part of the source shown.
2. `src/rmus_solution/launch/start_game.launch` starts navigation, a static camera transform, `manipulater.py`, `img_processor.py` and `play_game.py`.
3. `src/carto_navigation/launch/navigation.launch` starts the lidar and RGB-D scan merge, EP bringup, `map_server`, Cartographer localization, `move_base` (TEB planner by default), rviz and joystick control.
4. `src/rmus_solution/scripts/play_game.py` waits for three services, resets the arm, sets image mode 9 and drives to point 9, `noticeboard`.
5. `src/rmus_solution/scripts/img_processor.py` reads three digits in the top 32% of the image using `detect.py`. After two identical readings it publishes them left to right on `/get_gameinfo`.
6. For each digit, `play_game.py` calls `/set_navigation_goal`. `src/rmus_solution/scripts/navi_control.py` looks up the pose in `mission_point`, publishes `/move_base_simple/goal` and blocks until `move_base` reports status 3.
7. `img_processor.py` switches to that block ID. `detect.py` thresholds red in HSV, finds quads, runs `solvePnP` and matches 7x7 templates. The marker pose goes out on `/get_blockinfo`.
8. `src/rmus_solution/scripts/manipulater.py` mode 1 aligns the chassis through `/cmd_vel` to 0.385 m in x and about 0.018 m in y, drives forward 0.3 s, lowers the arm, closes the gripper and backs off.
9. `play_game.py` drives to point 6, 7 or 8 (`station1` to `station3`) and calls `manipulater.py` mode 2, which aligns to marker B, O or X, moves forward, opens the gripper and reverses.
10. After three blocks, `play_game.py` sends the robot to point 11, `park`, through `navi_control.py`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/AIR-DISCOVER/ICRA2024-Sim2Real-RM/blob/ad3c3935746cf813274a2e0ac3e40cdbd1970b25/README.md) | Hardware, Docker images, launch, halt and shell commands |
| [`reference.md`](https://github.com/AIR-DISCOVER/ICRA2024-Sim2Real-RM/blob/ad3c3935746cf813274a2e0ac3e40cdbd1970b25/reference.md) | ROS topic definitions between server and client, per the README; text not shown here |
| [`src/rmus_solution/launch/start_game.launch`](https://github.com/AIR-DISCOVER/ICRA2024-Sim2Real-RM/blob/ad3c3935746cf813274a2e0ac3e40cdbd1970b25/src/rmus_solution/launch/start_game.launch) | Top-level launch for the whole game |
| [`src/rmus_solution/scripts/play_game.py`](https://github.com/AIR-DISCOVER/ICRA2024-Sim2Real-RM/blob/ad3c3935746cf813274a2e0ac3e40cdbd1970b25/src/rmus_solution/scripts/play_game.py) | Game sequence: read digits, fetch, place, park |
| [`src/rmus_solution/srv/`](https://github.com/AIR-DISCOVER/ICRA2024-Sim2Real-RM/tree/ad3c3935746cf813274a2e0ac3e40cdbd1970b25/src/rmus_solution/srv) | Service types `setgoal`, `graspsignal` and `switch` that connect the nodes |
| [`src/rmus_solution/scripts/navi_control.py`](https://github.com/AIR-DISCOVER/ICRA2024-Sim2Real-RM/blob/ad3c3935746cf813274a2e0ac3e40cdbd1970b25/src/rmus_solution/scripts/navi_control.py) | `router` class: named field points and the `/set_navigation_goal` service |
| [`src/rmus_solution/scripts/img_processor.py`](https://github.com/AIR-DISCOVER/ICRA2024-Sim2Real-RM/blob/ad3c3935746cf813274a2e0ac3e40cdbd1970b25/src/rmus_solution/scripts/img_processor.py) | `Processor` class: image modes 0 to 9, marker tracking, `/get_gameinfo` and `/get_blockinfo` |
| [`src/rmus_solution/scripts/detect.py`](https://github.com/AIR-DISCOVER/ICRA2024-Sim2Real-RM/blob/ad3c3935746cf813274a2e0ac3e40cdbd1970b25/src/rmus_solution/scripts/detect.py) | Marker detection: HSV threshold, quad search, `solvePnP`, template matching |
| [`src/rmus_solution/scripts/manipulater.py`](https://github.com/AIR-DISCOVER/ICRA2024-Sim2Real-RM/blob/ad3c3935746cf813274a2e0ac3e40cdbd1970b25/src/rmus_solution/scripts/manipulater.py) | `manipulater` class: chassis alignment, grasp and place, arm and gripper commands |
| [`src/rmus_solution/launch/manipulate.launch`](https://github.com/AIR-DISCOVER/ICRA2024-Sim2Real-RM/blob/ad3c3935746cf813274a2e0ac3e40cdbd1970b25/src/rmus_solution/launch/manipulate.launch) | Starts EP bringup, robot description, camera transform, manipulator and image nodes, without navigation or the game node |
| [`src/carto_navigation/launch/`](https://github.com/AIR-DISCOVER/ICRA2024-Sim2Real-RM/tree/ad3c3935746cf813274a2e0ac3e40cdbd1970b25/src/carto_navigation/launch) | Mapping, localization, `move_base` and full navigation launch files |
| [`src/carto_navigation/param/teb/`](https://github.com/AIR-DISCOVER/ICRA2024-Sim2Real-RM/tree/ad3c3935746cf813274a2e0ac3e40cdbd1970b25/src/carto_navigation/param/teb) | Default planner and costmap settings; `param/dwa/` holds the alternative. `move_base.launch` never loads `base_global_planner_params.yaml`, so edits there have no effect |
| [`src/carto_navigation/param/cartographer_2d_localization.lua`](https://github.com/AIR-DISCOVER/ICRA2024-Sim2Real-RM/blob/ad3c3935746cf813274a2e0ac3e40cdbd1970b25/src/carto_navigation/param/cartographer_2d_localization.lua) | Cartographer localization settings; `cartographer_2d.lua` is for mapping |
| [`src/carto_navigation/maps/`](https://github.com/AIR-DISCOVER/ICRA2024-Sim2Real-RM/tree/ad3c3935746cf813274a2e0ac3e40cdbd1970b25/src/carto_navigation/maps) | Saved field map: `map.pbstream`, `map.pgm` and `map.yaml` |
| [`ep_teleop/`](https://github.com/AIR-DISCOVER/ICRA2024-Sim2Real-RM/tree/ad3c3935746cf813274a2e0ac3e40cdbd1970b25/ep_teleop) | Keyboard and joystick control of the chassis, arm and gripper |
| [`scripts/`](https://github.com/AIR-DISCOVER/ICRA2024-Sim2Real-RM/tree/ad3c3935746cf813274a2e0ac3e40cdbd1970b25/scripts) | Shell scripts: build, launch, halt, shell, keyboard control and judging |

## To run it on your robot

- Field points: edit `mission_point` in `navi_control.py`. All poses are hard-coded in the `map` frame, in m and rad, for this field.
- Map: record a new one with `mapping.launch`, then replace the files in `src/carto_navigation/maps/`. `map.yaml` has an absolute image path under `/opt/ep_ws` and a fixed origin, at 0.05 m per pixel.
- Robot size: change `footprint` in `param/teb/costmap_common_params.yaml` and `footprint_model` in `param/teb/base_local_planner_params.yaml`. Both are 0.32 x 0.24 m, noted as slightly smaller than the real robot.
- Speed: `param/teb/base_local_planner_params.yaml` sets 0.5 m/s in x and y, 0.5 rad/s and 3.0 m/s^2, with sideways motion allowed. A chassis that cannot strafe needs other limits and a new alignment loop in `manipulater.py`.
- Sensor topics: `cartographer_localization.launch` uses `/scan_multi`, `/imu/data_raw` and `/ep/odom`. `move_base.launch` uses `/ep/odom`, while the TEB file names `/cartographer/odom`.
- Camera: `img_processor.py` reads intrinsics from `/camera/color/camera_info`, but `detect.py` assumes zero distortion. The camera frame name and rotation are set in `start_game.launch` and `manipulater.py`.
- Markers: `detect.py` assumes a 0.045 m marker, red HSV limits and eight template images. `img_processor.py` accepts blocks only when camera-frame y is 0 to 0.06 m.
- Arm and gripper: `manipulater.py` hard-codes `arm_position` targets (0.19, -0.08), (0.21, 0.0) and (0.1, 0.12), gripper values 0 and 1, the 0.385 m stop distance and all timed moves.

## Worth reusing

- `detect.py`: red square marker detector with pose output. Needs OpenCV, NumPy, rospy logging, camera intrinsics and the template images.
- `navi_control.py`: service that turns a point number into a blocking `move_base` goal. Needs tf2, `move_base` and the `setgoal` service. Add a timeout first.
- `param/teb/` with `move_base.launch`: TEB settings for a small mecanum wheel robot. Needs `teb_local_planner`, `global_planner` and a merged `/scan_multi` topic.
- Cartographer launch files and Lua settings in `src/carto_navigation/`: separate mapping and localization setups. Need `cartographer_ros`, a laser scan, IMU and odometry.
- `teleop_twist_keyboard.py`: keyboard driving plus keys 1 to 4 for arm and gripper. Needs only rospy and `geometry_msgs`; topics are `cmd_vel`, `arm_position` and `arm_gripper`.

## Watch out

- The grasp check cannot work as written: `play_game.py` waits for `/get_blockinfo` as `Int32MultiArray`, but `img_processor.py` publishes `Pose`. The exception is caught and logged, so the retry never runs.
- Stale marker poses: once a block has been seen, `img_processor.py` republishes the last pose on every frame even if the marker is lost. This defeats the 0.1 s age check in `manipulater.py`, which keeps driving on old data.
- `navi_control.py` waits forever if `move_base` aborts, because only status 3 ends the loop. The tolerances in `mission_point` are never used, and point 12 passes the range check but has no entry.
- `manipulater.py` returns `res = True` with "Successfully Grasp fake" after 6 s without a marker, in modes 1 and 2. From 3 s on it commands 0.2 m/s in reverse, and it returns without a stop command. The caller cannot tell that the step failed.
- `play_game.py` does not catch the 7 s timeout on `/get_gameinfo`. If the digits are not read in time, the game node exits.
- Joystick limits in `joy_stick.launch` are ignored: `control_teleop.cpp` reads `max_joy_linear_velocity`, not `max_linear_velocity`, and uses it for rotation too. Both become 0.5, not the 0.3 m/s set for driving.
- Not in the file tree shown: `ep_bringup`, `ep_description`, `ira_laser_tools`, the `template/` images for `detect.py` and an `eband` parameter folder. The README says base functions come from image `orange131/test:v1.1`.
- `detect.py` and `img_processor.py` use `np.int` or `np.float`, which NumPy 1.24 and later removed, so keep an older NumPy. The repository is GPL-2.0; check its terms before sharing derived code.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
