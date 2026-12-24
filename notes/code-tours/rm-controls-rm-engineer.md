# Code tour: rm_engineer: ROS 1 MoveIt arm control for engineer robots, DynamicX (GDUT)

<!-- source: https://github.com/rm-controls/rm_engineer -->
<!-- section: embedded/engineer-control -->
<!-- about: ROS 1 and MoveIt packages from DynamicX (GDUT) for engineer robot arms: YAML step sequences, custom planning, trajectory teaching, custom controller and XR control. -->

ROS 1 Noetic C++ packages that move engineer robot arms with MoveIt: named step lists, custom planning, trajectory record and playback, and teleoperation. Runs on a real robot or in Gazebo. The main paths are implemented, but the README is an unfilled template and key robot configuration lives in other repositories.

[Repository](https://github.com/rm-controls/rm_engineer) · DynamicX (Guangdong University of Technology) · license: BSD 3-Clause · commit `564e7b7` of 2026-10-06

## How it runs

1. Start-up: `engineer_middleware/launch/sim.launch` reads the `ROBOT_TYPE` environment variable (`engineer` or `engineer2`), then starts Gazebo, the controllers, MoveIt and the middleware.
2. Controllers: `load_controllers.launch` in each arm config package loads simulation gains from `engineer_middleware/config`, or hardware settings from the separate `rm_config` package. It also publishes a static `map` to `odom` transform.
3. Planning: `load_move_group.launch` loads the SRDF and YAML settings and starts `move_group` with trajectory execution enabled. By default it expects the URDF to be loaded already. `*_moveit_controllers.yaml` names the controllers that receive trajectories.
4. Middleware start: `engineer_middleware/src/middleware.cpp` reads `steps_list` and `scenes_list`, builds one `StepQueue` per named entry, and starts the `move_steps` action server (`rm_msgs/EngineerAction`).
5. Request: a client sends `step_queue_name`. `Middleware::executeCB` in `middleware.h` finds that queue and runs it. An unknown name or a failed queue aborts the goal.
6. Arm and tool steps, in `motion.h`: `JointMotion` and `ArmsMotion` take joint targets, `EndEffectorMotion` takes a pose or Cartesian path, `GripperMotion` and `LifterMotion` publish commands, `TrajectoryPlaybackMotion` calls the teaching server.
7. Chassis steps: while a queue is active, the 100 Hz loop in `engineer_middleware.cpp` calls `ChassisInterface::run` (`chassis_interface.h`). It runs PID on the x, y and yaw error to a goal stored in `map` and publishes `/cmd_vel`.
8. Teaching: `engineer_trajectory_teaching.cpp` serves `trajectory_server`. RECORD samples `/joint_states` until cancelled and writes YAML. PLAYBACK sends each point to `/controllers/arm_trajectory_controller/command`.
9. Custom controller: `custom_controller_data_sender.cpp` turns each `/joint_states` message into int16 positions plus button bits, and writes a CRC-checked serial frame with command ID `0x0302`.
10. XR control: a 1 s middle pinch on both hands toggles `XrController`. `update` in `xr_controller.cpp` adds hand displacement to the start tool position, keeps orientation fixed, solves IK from the last solution and sends one trajectory point per arm.

## Read in this order

| File | What is there |
|---|---|
| [`engineer_middleware/launch/`](https://github.com/rm-controls/rm_engineer/tree/564e7b7f1402a83bdb68071eeaefb1ad08a077b6/engineer_middleware/launch) | `sim.launch` for the whole simulation, `load.launch` for the middleware and its parameters |
| [`engineer_middleware/config/engineer2_steps_list.yaml`](https://github.com/rm-controls/rm_engineer/blob/564e7b7f1402a83bdb68071eeaefb1ad08a077b6/engineer_middleware/config/engineer2_steps_list.yaml) | Named action sequences for the single 7-joint arm: shared speeds, tolerances and poses first, then `steps_list` |
| [`engineer_middleware/config/engineer_steps_list.yaml`](https://github.com/rm-controls/rm_engineer/blob/564e7b7f1402a83bdb68071eeaefb1ad08a077b6/engineer_middleware/config/engineer_steps_list.yaml) | The same for the two-arm robot, with `left_arm`, `right_arm` and `gimbal_arm` groups |
| [`engineer_middleware/include/engineer_middleware/middleware.h`](https://github.com/rm-controls/rm_engineer/blob/564e7b7f1402a83bdb68071eeaefb1ad08a077b6/engineer_middleware/include/engineer_middleware/middleware.h) | `Middleware` class, the `move_steps` action callback and all output publishers |
| [`engineer_middleware/include/engineer_middleware/motion.h`](https://github.com/rm-controls/rm_engineer/blob/564e7b7f1402a83bdb68071eeaefb1ad08a077b6/engineer_middleware/include/engineer_middleware/motion.h) | One class per motion type, with `move`, `isFinish`, `stop` and timeout checks |
| [`engineer_middleware/include/engineer_middleware/step_queue.h`](https://github.com/rm-controls/rm_engineer/blob/564e7b7f1402a83bdb68071eeaefb1ad08a077b6/engineer_middleware/include/engineer_middleware/step_queue.h) | `StepQueue`, which runs a list of steps; it works with `step.h`. Neither file was visible for this tour |
| [`engineer_middleware/include/engineer_middleware/chassis_interface.h`](https://github.com/rm-controls/rm_engineer/blob/564e7b7f1402a83bdb68071eeaefb1ad08a077b6/engineer_middleware/include/engineer_middleware/chassis_interface.h) | PID position control of the chassis through `/cmd_vel` |
| [`engineer_middleware/include/engineer_middleware/auto_exchange.h`](https://github.com/rm-controls/rm_engineer/blob/564e7b7f1402a83bdb68071eeaefb1ad08a077b6/engineer_middleware/include/engineer_middleware/auto_exchange.h) | State machines for automatic ore exchange: `Find`, `ProAdjust`, `AutoServoMove`, `UnionMove`, `AutoExchange` |
| [`engineer_arm_config/`](https://github.com/rm-controls/rm_engineer/tree/564e7b7f1402a83bdb68071eeaefb1ad08a077b6/engineer_arm_config) | MoveIt configuration for the two-arm robot: two 7-joint arms and a 4-joint gimbal arm |
| [`engineer2_arm_config/`](https://github.com/rm-controls/rm_engineer/tree/564e7b7f1402a83bdb68071eeaefb1ad08a077b6/engineer2_arm_config) | MoveIt configuration for the single 7-joint arm, including the auto exchange planning pipeline |
| [`auto_exchange_planner/`](https://github.com/rm-controls/rm_engineer/tree/564e7b7f1402a83bdb68071eeaefb1ad08a077b6/auto_exchange_planner) | MoveIt planner plugin: straight joint interpolation, then an optional straight-line tool move |
| [`engineer_planning_adapters/`](https://github.com/rm-controls/rm_engineer/tree/564e7b7f1402a83bdb68071eeaefb1ad08a077b6/engineer_planning_adapters) | MoveIt adapter that rejects states where two chosen joints add up to less than a constant |
| [`engineer_arm_ikfast_plugin/`](https://github.com/rm-controls/rm_engineer/tree/564e7b7f1402a83bdb68071eeaefb1ad08a077b6/engineer_arm_ikfast_plugin) | Generated IKFast solver for the chain `base_link` to `link6`, plus an update script |
| [`engineer_trajectory_teaching/`](https://github.com/rm-controls/rm_engineer/tree/564e7b7f1402a83bdb68071eeaefb1ad08a077b6/engineer_trajectory_teaching) | Record and playback action server, with saved trajectories for a 6-joint arm |
| engineer_custom_controller/ and xr_controller_ros/ | Teleoperation: serial link for the custom controller, and hand tracking control for two arms |
| [`dist_sensor/`](https://github.com/rm-controls/rm_engineer/tree/564e7b7f1402a83bdb68071eeaefb1ad08a077b6/dist_sensor) | Reads two serial distance sensors and publishes a yaw angle from their difference |

## To run it on your robot

- Robot model: supply your URDF and regenerate the MoveIt package (SRDF, `joint_limits.yaml`, `kinematics.yaml`, controller lists). `empty_world.launch` takes the xacro model from `rm_description`; `gazebo.launch` uses a saved URDF in `config/`.
- Hardware controllers: write your own version of `rm_config/config/rm_controllers/<robot>.yaml`, which `load_controllers.launch` loads. For simulation, edit joints, PID gains and wheel geometry in `*_simulation_controllers.yaml`.
- Poses: replace every joint array in `engineer_steps_list.yaml` or `engineer2_steps_list.yaml`. `tolerance_joints` needs one value per joint: 18 for `engineer`, 7 for `engineer2`.
- MoveIt group: `middleware.cpp` hard-codes the group `engineer_arms` and the controller topics. Match them to your SRDF. `fake_controllers.yaml` for `engineer2` names the group `engineer_arm`, so check this before using that config.
- Inverse kinematics: the IKFast solver only fits the original arm geometry. Regenerate it for your arm and check `IKFAST_BASE_FRAME_` and `IKFAST_TIP_FRAME_` in `engineer_arm_ikfast_moveit_plugin.cpp`.
- Chassis: tune PID gains, start thresholds and `max_vel` in `engineer_middleware/config/<robot>.yaml`. Your TF tree must link `map` to `base_link`.
- Distance sensors: `dist_sensor.h` fixes the ports `/dev/usbDistSensorLeft` and `/dev/usbDistSensorRight`, and `data.h` fixes 115200 baud. Set the sensor spacing with `sensor_interval` (0.44) in `dist_sensor_config.yaml`.
- Teleoperation: set `joint_names` and the +/-12.56 range in `engineer_custom_controller.yaml`. For XR, change the tool links, arm groups and topics in `xr_controller.cpp`. That package has no node; your own node must call `update`.

## Worth reusing

- `SpecialJointConstraintAdapter`: a small MoveIt 1 plugin for a two-joint limit. Needs only MoveIt and four parameters: `enabled`, `joint_a`, `joint_b`, `constant`.
- `engineer_trajectory_teaching`: record and playback of arm motion as YAML. Needs `yaml-cpp`, a joint trajectory controller and action messages from `rm_msgs`.
- `XrController`: relative hand control with an IK jump check (`xr_max_joint_step`, default 0.3). Needs MoveIt, an IK solver for each arm and `rm_msgs/XrControllerData`.
- `ChassisInterface`: a header-only move-to-pose controller. Needs TF, `control_toolbox` and `rm_common`.
- `pack` and the CRC tables in `engineer_custom_controller`: framing for commands `0x0302` and `0x0306`. Needs the `Base` class in `common/data.h`.
- The YAML step list format: shared anchors for speed, tolerance and poses, and `KEEP` in place of a joint value. The parser is tied to `engineer_middleware`.

## Watch out

- Several dependencies are outside this repository: `rm_msgs`, `rm_common`, `rm_config`, `rm_description`, `rm_gazebo`, `rm_ecat_msgs`, and the chassis and gravity compensation controllers. The README does not list them.
- `AutoExchangePlanner` does no collision check itself. It skips waypoints without an IK solution and still reports success. In the straight-line part it keeps the middle pose orientation and ignores the final one.
- `ChassisInterface::setGoal` returns true even when the TF lookup fails, so an untransformed goal is then treated as a `map` goal. Yaw speed has no limit, and `max_vel` is 10 on both robots.
- `sendCustomControllerData` loops over every joint in `/joint_states` but indexes `joint_names_`. Joints outside the configured 14 cause out-of-range access and can overflow the 30-byte payload.
- In `engineer_custom_controller/src/main.cpp` the `read()` call is commented out, so robot-to-controller data (`0x0309`) is never received.
- The teaching package expects 6 joints and `arm_trajectory_controller`, but the `engineer2` MoveIt setup uses 7 joints and `gravity_compensation_controller`. `config.yaml` also records only one point every 5 s.
- `dist_sensor` publishes a yaw angle of 0 when a reading is invalid, which looks the same as perfectly aligned. A sensor that stops sending keeps its last distance, because `calculateYawAngle` does not check the online flag.
- Unfinished or inconsistent parts: `MoveitExchange` is an empty class, `load_controllers.launch` for `engineer2` loads controllers without starting them, and `left_joint6` in `engineer_simulation_controllers.yaml` contains a full-width colon.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
