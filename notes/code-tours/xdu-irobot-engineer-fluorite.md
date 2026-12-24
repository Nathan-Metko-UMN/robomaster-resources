# Code tour: fluorite: ROS 2 control stack for an engineer robot, IRobot (Xidian University), 2025

<!-- source: https://github.com/XDU-IRobot/engineer-fluorite -->
<!-- section: embedded/engineer-control -->
<!-- about: ROS 2 C++ control stack for a 2025 engineer robot: swerve chassis, 6-joint arm with MoveIt and behavior trees, vacuum system, operator UI and custom controller. -->

ROS 2 C++ code that drives a swerve chassis, large yaw base, 6-joint arm and vacuum system from an Orange Pi 5. A Jetson Xavier NX is listed for vision and an ESP32-S3 runs the custom controller. Manual control and arm action groups are the developed parts; navigation is a stub and vision stops at pixel points.

[Repository](https://github.com/XDU-IRobot/engineer-fluorite) · IRobot (Xidian University) · 2025 · license: not stated · commit `80d26b8` of 2025-06-16 · [README notes](../repos/xdu-irobot-engineer-fluorite.md)

## How it runs

1. `src/common/fluorite_bringup/launch/control.launch.py` starts the IMU driver, `sbus_bridge_node`, `referee_node`, `fluorite_control_chassis` and `fluorite_control_arm`. MoveIt, behavior tree and camera have separate launch files.
2. `src/opi/fluorite_control/src/chassis/node.cc`: callbacks on `/sbus`, `/rm2_referee/remote_control`, `/keydown` and `/keyup` fill one `Control` event. A 2.5 ms timer copies motor feedback, dispatches the event and sends the DJI motor commands.
3. `src/opi/fluorite_control/src/chassis/fsm.cc`: switch SA picks `Spin`, `FollowGimbal` or `NoForce`. Input is rotated by the base yaw angle, `chassis_solver.Forward` gives wheel and steer targets, and PID loops set M3508 and GM6020 currents.
4. `src/opi/fluorite_control/src/arm/node.cc`: `InitializeShit()` builds motors, PIDs, valves and pumps from parameters. A 3.0 ms timer runs `ProcessSensorData()`, dispatches `Control` to three state machines and sends the motor commands.
5. `src/opi/fluorite_control/src/arm/fsm.cc`: SD, SF and SC select `NoForce`, `Debug`, `KeyboardManual`, `BehaviourTreeIdle` or `Retracted`; key G toggles `CustomCtrlManual`. In `KeyboardManual`, a one-thread pool runs `CalculateIK` outside the loop.
6. `Arm::CalcPidAndExecute()` in `src/opi/fluorite_control/src/arm/fsm.cc` sends the trajectory point to five DM motors in MIT mode, with `DynamicModel` torque added on pitch 1 and pitch 2. The last joint, a GM6020, gets a PID current.
7. `src/opi/fluorite_behaviour_tree/include/nodes/action_command_arm_joint_trajectory.hpp` rescales a trajectory by `playback_speed` and sends it to the action `fluorite/arm/trajectory_command`. The arm accepts it only in `BehaviourTreeIdle`.
8. `src/custom_controller/mimic/src/main.cc`: the ESP32-S3 reads six AS5600 encoders, applies offsets and limits, and writes a `0x0302` packet (an `ok` flag and six floats) to RS232 at 115200 baud every 33 ms.
9. `src/opi/fluorite_client_ui/src/node.cc` draws the arm from `/joint_states` and shows pump, storage and mode from `/fluorite/blackbox/arm_state`. It checks for changes every 200 ms and sends one queued packet to `/rm2_referee/tx` every 45 ms.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/XDU-IRobot/engineer-fluorite/blob/80d26b83051ed7b5b37a92b8ae7870cb209eea54/README.md) | Operator manual: transmitter switches, key bindings, action group hotkeys, motor list, computers, PCB list, setup steps |
| [`src/common/fluorite_bringup/launch/`](https://github.com/XDU-IRobot/engineer-fluorite/tree/80d26b83051ed7b5b37a92b8ae7870cb209eea54/src/common/fluorite_bringup/launch) | Launch files; begin with `control.launch.py`, then `moveit.launch.py` and `behaviour_tree.launch.py` |
| [`src/opi/fluorite_control/config/settings.yaml`](https://github.com/XDU-IRobot/engineer-fluorite/blob/80d26b83051ed7b5b37a92b8ae7870cb209eea54/src/opi/fluorite_control/config/settings.yaml) | CAN ports, motor IDs, gains, encoder offsets, reverse flags, GPIO pins; `zero.yaml` is a variant with all PID gains at 0 |
| [`src/common/fluorite_msgs/`](https://github.com/XDU-IRobot/engineer-fluorite/tree/80d26b83051ed7b5b37a92b8ae7870cb209eea54/src/common/fluorite_msgs) | Custom messages, services and actions shared by the control, behavior tree and UI nodes |
| [`src/opi/fluorite_control/include/arm/fsm.hpp`](https://github.com/XDU-IRobot/engineer-fluorite/blob/80d26b83051ed7b5b37a92b8ae7870cb209eea54/src/opi/fluorite_control/include/arm/fsm.hpp) | Arm, `GimbalBase` and `PneumaticSystem` state machines, their events and all state names |
| [`src/opi/fluorite_control/src/arm/fsm.cc`](https://github.com/XDU-IRobot/engineer-fluorite/blob/80d26b83051ed7b5b37a92b8ae7870cb209eea54/src/opi/fluorite_control/src/arm/fsm.cc) | What each arm and vacuum state does, key handling, and the motor output function |
| [`src/opi/fluorite_control/src/arm/node.cc`](https://github.com/XDU-IRobot/engineer-fluorite/blob/80d26b83051ed7b5b37a92b8ae7870cb209eea54/src/opi/fluorite_control/src/arm/node.cc) | Arm ROS node: object construction, joint limits, subscriptions, action and service servers, 3.0 ms loop |
| [`src/opi/fluorite_control/include/arm/global.hpp`](https://github.com/XDU-IRobot/engineer-fluorite/blob/80d26b83051ed7b5b37a92b8ae7870cb209eea54/src/opi/fluorite_control/include/arm/global.hpp) | Globals that link the ROS node to the state machines: `actuator`, `controller`, `state_msg`, `ros_params` |
| [`src/opi/fluorite_control/src/arm/dynamics.cc`](https://github.com/XDU-IRobot/engineer-fluorite/blob/80d26b83051ed7b5b37a92b8ae7870cb209eea54/src/opi/fluorite_control/src/arm/dynamics.cc) | Inverse dynamics for the first three joints; constants are in `include/arm/dynamics.hpp`, the derivation in `MATLAB/dynamic_model.m` |
| [`src/opi/fluorite_control/src/chassis/`](https://github.com/XDU-IRobot/engineer-fluorite/tree/80d26b83051ed7b5b37a92b8ae7870cb209eea54/src/opi/fluorite_control/src/chassis) | Swerve chassis node (`node.cc`) and its modes (`fsm.cc`) |
| [`src/opi/fluorite_behaviour_tree/`](https://github.com/XDU-IRobot/engineer-fluorite/tree/80d26b83051ed7b5b37a92b8ae7870cb209eea54/src/opi/fluorite_behaviour_tree) | Behavior tree executor, tree nodes in `include/nodes/`, action groups such as `take_silver.xml` in `xml/trees/` |
| [`src/opi/fluorite_arm_description/`](https://github.com/XDU-IRobot/engineer-fluorite/tree/80d26b83051ed7b5b37a92b8ae7870cb209eea54/src/opi/fluorite_arm_description) | Arm URDF, SolidWorks links and an RViz display launch file |
| [`src/opi/fluorite_arm_moveit_config/`](https://github.com/XDU-IRobot/engineer-fluorite/tree/80d26b83051ed7b5b37a92b8ae7870cb209eea54/src/opi/fluorite_arm_moveit_config) | MoveIt setup: SRDF, velocity and acceleration limits, TRAC-IK solver, planner settings |
| [`src/custom_controller/`](https://github.com/XDU-IRobot/engineer-fluorite/tree/80d26b83051ed7b5b37a92b8ae7870cb209eea54/src/custom_controller) | Two custom controllers: `mimic` (ESP32-S3 with six encoders) and `t265` (RealSense T265 pose sender) |
| [`src/opi/fluorite_client_ui/`](https://github.com/XDU-IRobot/engineer-fluorite/tree/80d26b83051ed7b5b37a92b8ae7870cb209eea54/src/opi/fluorite_client_ui) | Operator client UI node, generated drawing code and `ArmRenderer`; `fluorite_vt_servo` next to it drives a PWM servo from joint angles |
| [`src/jetson/`](https://github.com/XDU-IRobot/engineer-fluorite/tree/80d26b83051ed7b5b37a92b8ae7870cb209eea54/src/jetson) | `rmos_cam` (Daheng and virtual camera nodes) and `ore_detector` (HSV color detector) |

## To run it on your robot

- CAN, `fluorite_control/config/settings.yaml`: `can0` has M3508 IDs 1 to 4 and GM6020 IDs 1 to 4. `can1` has base yaw ID 1, DM motors on master/slave IDs 0xc1 to 0xca, and the end yaw 2 GM6020 with ID 1. `chassis/node.cc` hard-codes base yaw ID 1.
- Serial ports, `control.launch.py`: SBUS on `/dev/ttyS0`, IMU on `/dev/ttyS4` at 921600 baud, referee system on `/dev/ttyUSB0`, video link on `/dev/ttyS1`. Also set the SBUS raw range, 353 to 1695.
- Zero positions and directions, `settings.yaml`: replace every `*_encoder_zero_offset`, `*_steer_front_encoder` (radians) and `*_reverse` value. They belong to this one robot.
- Arm geometry: replace the URDF and MoveIt config, the masses, lengths and inertias in `include/arm/dynamics.hpp` (such as `l2` = 0.34), the 160 degree angle offsets in `src/arm/dynamics.cc`, and the joint limits typed into `src/arm/node.cc`.
- Transmission: `CalcPidAndExecute()` in `src/arm/fsm.cc` multiplies the pitch 1 target by 1.5 for a 2:3 chain drive. Change it there; it is not a parameter. Motor ranges `p_max`, `v_max` and `t_max` are in `src/arm/node.cc`.
- Gains, `settings.yaml`: retune `pd_*` for the DM joints, `pid_end_yaw_2_*` for the last joint, `pid_base_yaw_*`, all chassis PIDs and `dynamic_model_feedforward_multiplier` (0.67).
- Vacuum and servo pins: valve and pump GPIO numbers are in `settings.yaml`. The servo pin is fixed at 13 in `fluorite_vt_servo/src/node.cc`.
- Custom controller, `src/custom_controller/mimic/include/settings.hpp`: set `kJointMapping`, `kEncoderOffsets`, `kEncoderReverse` and `kJointLimits` for your own controller and arm.

## Worth reusing

- `mimic` custom controller firmware: complete six-encoder reader and `0x0302` packet sender. Needs an ESP32-S3, PlatformIO, a TCA9548 I2C multiplexer and AS5600 encoders.
- `common/ros_params_manager.hpp`: loads ROS parameters into a plain struct by field name, with no per-parameter code. Needs `boost::pfr` with field name support.
- `DynamicModel` in `arm/dynamics.hpp` and `dynamics.cc`: inverse dynamics torque for a yaw-pitch-pitch arm. Needs Eigen, librm, rclcpp, `common/logger.hpp` and your own mass data.
- `packet_builder.hpp`: builds custom controller packets with CRC8 and CRC16. The `mimic` version needs only its local `utils.hpp`, `utils.cc` and `typedefs.hpp`; the `t265` version needs librm.
- `ArmRenderer` in `fluorite_client_ui/include/arm_renderer.hpp`: turns three joint angles into three screen lines for the operator UI. Uses only the C++ standard library.
- `action_client.hpp` and `ros_node.hpp`: pattern for calling ROS 2 actions and services from BehaviorTree.CPP v3 nodes through one shared ROS node.

## Watch out

- Navigation is not implemented: `Navigation()` only logs a line. `ActionSetNavigationTarget`, `ActionCommandChassis`, `ActionCommandArmJointPosition` and `ActionCommandArmEndEffectorPose` are placeholders.
- The chassis offline check in `DeviceMonitor()` is commented out, so the SBUS failsafe flag is the only automatic power cut there. The shown chassis code has no power limit, and the supercapacitor object is commented out.
- The check that rejects a trajectory starting more than 25 degrees from the current joint position is commented out in `arm/node.cc`. Test new action groups at low `playback_speed`.
- Chassis speeds are fixed in `chassis/fsm.cc`, not read from `settings.yaml`: 4300 and 4500 normal, 1000 slow, boost 2.1 and 1.9. Its slow mode for the custom controller reads the arm state in-process, but `control.launch.py` starts two processes.
- The PID block marked DEPRECATED in `settings.yaml` still holds live gains: `pid_end_yaw_2_*` drives the last arm joint. Do not delete the block.
- `ore_detector` only publishes pixel centers on `pnp_points`; no pose solving or ore exchange step appears in it. It also calls `cv::imshow`, so it needs a display. Camera calibration is 1280x1080 but capture is set to 1280x720.
- Both build workflows run `scripts/build.py --debug`, but the script accepts only `--jetson`, `--orangepi`, `--customctrl` and `--development`. Clone with submodules, and run `git lfs pull` for the PCB files.
- No license is stated for the repository. Only some files carry their own notice, such as `typedefs.hpp` (MIT text) and `t265.hpp` (Apache 2.0). This tour saw 85 of 139 text files; `arm/node.cc` and `arm/fsm.cc` were cut.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
