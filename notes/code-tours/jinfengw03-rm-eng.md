# Code tour: rm_eng: vision-guided 6-DOF engineer arm on ROS 2 Humble and MoveIt 2 (team not stated)

<!-- source: https://github.com/jinfengw03/rm_eng -->
<!-- section: vision/engineer-vision -->
<!-- about: ROS 2 Humble workspace that locates the exchange slot and the held ore cube by camera, plans a 6-DOF engineer arm with MoveIt 2 and sends joint angles over serial. -->

ROS 2 Humble workspace for the onboard computer of an engineer. It finds the exchange slot and the held 224 mm ore cube with a camera, plans arm motion with MoveIt 2 and sends joint angles to the embedded controller over serial. The main chain is complete, but camera extrinsics, baud rate and byte order are marked as unverified.

[Repository](https://github.com/jinfengw03/rm_eng) · license: MIT (original code; third-party parts keep their own terms) · commit `49c0d25` of 2026-12-21

## How it runs

1. Start: `src/global_launch/launch/global.launch.py` includes the MoveIt `demo.launch.py` and starts `mine_detector`, `rm_eng_action_server`, `rm_eng_auto_control` and `goal_state_publisher`. Camera driver, `front_sign_detector` and `serial_port` are off by default.
2. Slot: `src/front_sign_detector/src/front_sign_detector.cpp` thresholds the image, groups four corner contours and solves the pose. It publishes `slot_state` (stable after more than 10 frames) and `sucker_goal` (more than 50 frames).
3. Goal: `src/goal_state_publisher/src/goal_state_publisher.cpp` drops unstable `sucker_goal` messages, normalizes the quaternion and forwards at most one pose per `min_publish_interval_sec` (10 s) to `goal_state`.
4. Cube: `src/mine_detector/src/mine_detector.cpp` runs `best.onnx` at 640 x 640, takes the largest contour in the top box, solves a square PnP and publishes `/payload_state` after 5 frames that agree within 0.01 m.
5. Payload: `payloadStateCallback` in `src/rm_eng_auto_control/src/rm_eng_auto_control.cpp` attaches a collision box to `roll_link_2`, rewrites the `mine_joint` origin and republishes `robot_description`.
6. Obstacles: a stable `slot_state` makes `rm_eng_auto_control.cpp` call `publish_slot`. `SlotObstacle` in `src/rm_eng_auto_control/src/slot.cpp` builds the five slot walls as collision boxes.
7. Planning: `planForGoal` in `rm_eng_auto_control.cpp` targets `mine_link`, or `roll_link_2` corrected by the measured cube offset when a cube is attached. The default planner is `RRTstarkConfigDefault`. The end of this function is not shown.
8. Execution: `src/rm_eng_action_server/src/rm_eng_action_server.cpp` serves `/robotic_arm_controller/follow_joint_trajectory`, maps joints by name and publishes each waypoint to `goal_joint_states`.
9. Serial out: `src/serial_port/src/SerialPort.cpp` turns `goal_joint_states` into a 14-byte frame with `encodeJointStatePacket` from `serial_protocol.hpp`: `0xFF`, six `int16` angles, `0xFE`.
10. Serial in: `SerialPort.cpp` waits for a `0xFF` byte, reads 14 more bytes, decodes them with `decodeJointStatePayload` and publishes `joint_states` for MoveIt.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/jinfengw03/rm_eng/blob/49c0d25fbb42562b9deac14090e5c509a7ce3bcf/README.md) | Architecture diagram, package table, default launch behavior, joint scale and sign table, build steps |
| [`src/global_launch/launch/global.launch.py`](https://github.com/jinfengw03/rm_eng/blob/49c0d25fbb42562b9deac14090e5c509a7ce3bcf/src/global_launch/launch/global.launch.py) | Top-level launch file with all switches and their defaults |
| [`src/msg_interfaces/msg/`](https://github.com/jinfengw03/rm_eng/tree/49c0d25fbb42562b9deac14090e5c509a7ce3bcf/src/msg_interfaces/msg) | `SlotState.msg` and `PayloadState.msg`, the two custom messages between vision and planning |
| [`src/rm_eng_auto_control/src/rm_eng_auto_control.cpp`](https://github.com/jinfengw03/rm_eng/blob/49c0d25fbb42562b9deac14090e5c509a7ce3bcf/src/rm_eng_auto_control/src/rm_eng_auto_control.cpp) | Main logic: goal and payload callbacks, planning scene, URDF update, planning |
| [`src/rm_eng_auto_control/src/slot.cpp`](https://github.com/jinfengw03/rm_eng/blob/49c0d25fbb42562b9deac14090e5c509a7ce3bcf/src/rm_eng_auto_control/src/slot.cpp) | `SlotObstacle`: collision boxes for the exchange slot and the resource island |
| [`src/rm_eng_auto_control/include/rm_eng_auto_control/`](https://github.com/jinfengw03/rm_eng/tree/49c0d25fbb42562b9deac14090e5c509a7ce3bcf/src/rm_eng_auto_control/include/rm_eng_auto_control) | Header-only math: `payload_geometry.hpp`, `slot_geometry.hpp`, `urdf_updater.hpp` |
| [`src/front_sign_detector/`](https://github.com/jinfengw03/rm_eng/tree/49c0d25fbb42562b9deac14090e5c509a7ce3bcf/src/front_sign_detector) | Classical OpenCV detector for the slot pose; `sign_geometry.hpp` holds corner selection, smoothing and YAML loading |
| [`src/mine_detector/`](https://github.com/jinfengw03/rm_eng/tree/49c0d25fbb42562b9deac14090e5c509a7ce3bcf/src/mine_detector) | YOLOv8 cube detector with `best.onnx` and `best.pt`; `mine_pose_utils.hpp` holds decoding, NMS and transforms |
| [`src/goal_state_publisher/`](https://github.com/jinfengw03/rm_eng/tree/49c0d25fbb42562b9deac14090e5c509a7ce3bcf/src/goal_state_publisher) | Rate limiter from `sucker_goal` to `goal_state` |
| [`src/rm_eng_action_server/`](https://github.com/jinfengw03/rm_eng/tree/49c0d25fbb42562b9deac14090e5c509a7ce3bcf/src/rm_eng_action_server) | `FollowJointTrajectory` server and simulated `joint_states`; `trajectory_utils.hpp` checks and maps joints |
| [`src/serial_port/`](https://github.com/jinfengw03/rm_eng/tree/49c0d25fbb42562b9deac14090e5c509a7ce3bcf/src/serial_port) | Boost.Asio serial node; `RMEngJointState.hpp` has the packed structs, `serial_protocol.hpp` the scales and signs |
| [`src/robotic_arm/`](https://github.com/jinfengw03/rm_eng/tree/49c0d25fbb42562b9deac14090e5c509a7ce3bcf/src/robotic_arm) | Arm URDF, and `scripts/update_mine_urdf.py` to edit the cube joint from the command line |
| [`src/robotic_arm_moveit_config/`](https://github.com/jinfengw03/rm_eng/tree/49c0d25fbb42562b9deac14090e5c509a7ce3bcf/src/robotic_arm_moveit_config) | MoveIt setup: SRDF, KDL kinematics, OMPL planners, controllers, joint limits, `demo.launch.py` |
| [`tests/`](https://github.com/jinfengw03/rm_eng/tree/49c0d25fbb42562b9deac14090e5c509a7ce3bcf/tests) | `test_workspace_integrity.py` plus C++ tests for protocol, geometry and trajectory helpers |
| [`examples/bags/`](https://github.com/jinfengw03/rm_eng/tree/49c0d25fbb42562b9deac14090e5c509a7ce3bcf/examples/bags) | Recorded ROS 2 bags from February 2025, with `first_pose.sh` and `second_pose.sh` |
| [`src/experimental/`](https://github.com/jinfengw03/rm_eng/tree/49c0d25fbb42562b9deac14090e5c509a7ce3bcf/src/experimental) | Not built (`COLCON_IGNORE`): side sign detector with D435i depth, Python cube detector, T265 pose publisher, arm test |

## To run it on your robot

- Arm model: replace `src/robotic_arm/urdf/robotic_arm.urdf` and regenerate `src/robotic_arm_moveit_config`. Keep `roll_link_2`, `mine_link` and `mine_joint`, or change the parameters in `rm_eng_auto_control.cpp` and `attach_link` in `mine_detector.cpp`.
- Joint names: the six names are hard-coded as `kCanonicalJointNames` in both `serial_protocol.hpp` and `trajectory_utils.hpp`. Another joint count also needs new structs in `RMEngJointState.hpp`.
- Joint scale and sign: edit `encodeJointStatePacket` and `decodeJointStatePayload` in `serial_protocol.hpp`. The first four joints use 65536 counts per turn, `pitch_joint_3` and `roll_joint_2` use 8192.
- Serial device: set `port_names` (default `/dev/ttyACM0`, `/dev/ttyACM1`) and `baud_rate` (115200) for `SerialPort.cpp`. The launch files do not pass either one.
- Camera intrinsics: replace `config/camera.yaml` in both `front_sign_detector` and `mine_detector`. The two files hold the same calibration (fx 936.80, fy 943.94 pixels).
- Cube camera mount: set `camera_to_ee_xyz` (m) and `camera_to_ee_rpy_rad` for `mine_detector.cpp`. Both default to zero, and `global.launch.py` does not pass them. It also gives both detectors the same `image_topic`.
- Slot camera mount: the offsets 179.54, -290.66 and 68.47 are fixed members in `front_sign_detector.hpp`, not ROS parameters. The angles are parameters `camera_to_reference_roll`, `_pitch` and `_yaw`. The source marks them as unverified.
- Lighting and team color: tune `red_threshold` (100), `blue_threshold` (80), the contour area limits in pixels and `detect_blue_color` in `front_sign_detector.launch.py`. `global.launch.py` does not pass them.

## Worth reusing

- `serial_protocol.hpp` with `RMEngJointState.hpp`: joint angle packing by name with input checks. No ROS dependency; the packed structs need GCC or Clang. Tested with fixed byte frames in `test_serial_protocol.cpp`.
- `SerialPort.cpp`: serial node with a single I/O thread, a write queue capped at 64 frames and automatic reconnect. Needs Boost.Asio, `rclcpp` and `sensor_msgs`.
- `mine_pose_utils.hpp`: single-class YOLOv8 output decoding, NMS, quad corner ordering and rigid transforms. Standard C++ only.
- `payload_geometry.hpp` with `slot_geometry.hpp`: moves the end effector target to cancel the grip offset and decides when to replan. Standard C++ only.
- `slot.cpp` with `slot.hpp`: exchange slot and resource island as MoveIt collision boxes. Needs `moveit_msgs` and `slot_geometry.hpp`; check sizes against the current rules.
- `update_mine_urdf.py`: command-line tool that sets the origin of a named URDF joint and can replace the link shape with a cube. Python standard library only.

## Watch out

- `mine_detector.launch.py` passes empty `model_path` and `camera_config_path`, which override the package defaults: no model loads and intrinsics stay identity. `front_sign_detector.launch.py` has the same calibration problem. `global.launch.py` avoids it.
- The received frame is 15 bytes on the wire: a `0xFF` header plus a 14-byte payload. The README lists only the payload. There is no tail check or checksum, so a stray `0xFF` can cause a wrong decode.
- `trajectory_time_scale` defaults to 0.1 in `rm_eng_action_server.cpp`: waypoints go out 10 times faster than planned, with no interpolation. `joint_limits.yaml` sets no velocity or acceleration limits.
- The action server reports success after sending the last waypoint. It never compares with measured `joint_states`, and its feedback repeats the command.
- With real hardware set `use_serial_port:=true` and `publish_simulated_joint_states:=false`. Otherwise two nodes publish `joint_states`. `demo.launch.py` is not shown, so check what else it starts.
- `execute_trajectory` is false by default, so the arm only plans. Before enabling it, note that a cube offset change above 0.01 m or 0.05 rad triggers a new plan to the last goal without operator input.
- `auto_detach_on_loss` is false: once a cube is seen, it stays attached in the planning scene after it is dropped, unless another `/payload_state` message clears it.
- Original code is MIT, the MoveIt config is BSD. The Hikvision camera driver needs a separately installed MVS SDK. Read `THIRD_PARTY_NOTICES.md` (not shown here) before reusing third-party parts.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
