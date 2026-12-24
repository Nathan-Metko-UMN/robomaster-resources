# RM_PRIME_Engine_ROS2: ROS 2 engineer arm control, PRIME (Wuhan Univ. of Technology), 2026

<!-- source: https://github.com/PP-Algernon/RM_PRIME_Engine_ROS2 -->
<!-- section: embedded/engineer-control -->
<!-- about: ROS 2 control code for PRIME's 2026 engineer robot arm, with MoveIt planning and direct drive modes; the control scripts its README names are missing. -->

Onboard computer code for the 7-joint arm of PRIME's 2026 engineer robot. The arm is driven either by MoveIt trajectory planning or by direct pose/joint commands with inverse kinematics, and output goes to simulation or a serial port. It looks unfinished: control scripts named in the README are not in the file list.

[Repository](https://github.com/PP-Algernon/RM_PRIME_Engine_ROS2) · C++ · PRIME (Wuhan University of Technology) · 2026 · license: not stated · last change 2026-08-31

## What you need

- ROS 2 Humble, Iron or Rolling on a system with `apt`
- MoveIt for the same ROS 2 distribution
- `kdl-parser`, `orocos-kdl` and `control-msgs` ROS packages
- `libeigen3-dev` and `libserial-dev`
- Embedded controller on a serial port, default `/dev/ttyACM0` at 115200 baud
- Gazebo or MuJoCo for the simulation launch files (versions not stated)

## Build and run

1. Install dependencies: `sudo apt install ros-${ROS_DISTRO}-moveit ros-${ROS_DISTRO}-kdl-parser ros-${ROS_DISTRO}-orocos-kdl ros-${ROS_DISTRO}-control-msgs libeigen3-dev libserial-dev`
2. In the repository root, run `colcon build --symlink-install`, then `source install/setup.bash`.
3. For real hardware, run `sudo usermod -aG dialout $USER`, log in again, and check the port with `ls -l /dev/ttyACM*`.
4. Start with the defaults (MoveIt mode, simulation output, PD control): `ros2 launch arm_control arm_controller.launch.py`. Check first that the PD script exists; see the notes.
5. For direct drive on the robot, add `control_mode:=direct_drive output_mode:=real_hardware use_hardware:=true` to that launch command.
6. Switch while running by publishing a `std_msgs/msg/String`: `moveit` or `direct_drive` to `/arm_control/switch_mode`, `simulation` or `real_hardware` to `/arm_control/switch_output`.
7. In direct drive mode, send a `PoseStamped` to `/arm_control/target_pose` or a 7-value `JointState` to `/arm_control/target_joints`.
8. Watch `/arm_control/status`, `/joint_states` and `/simulation/joint_commands` with `ros2 topic echo`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/PP-Algernon/RM_PRIME_Engine_ROS2/blob/main/README.md) | Partly bilingual overview: architecture, topics, parameters, commands |
| [`.docs/`](https://github.com/PP-Algernon/RM_PRIME_Engine_ROS2/tree/main/.docs) | 13 design and status documents, including quick starts, the arm controller architecture, and Gazebo and MuJoCo plans |
| [`src/arm_control/src/arm_controller.cpp`](https://github.com/PP-Algernon/RM_PRIME_Engine_ROS2/blob/main/src/arm_control/src/arm_controller.cpp) | Unified controller: state machine that selects the command source and the output |
| [`src/arm_control/src/direct_drive_node.cpp`](https://github.com/PP-Algernon/RM_PRIME_Engine_ROS2/blob/main/src/arm_control/src/direct_drive_node.cpp) | Command source for direct pose or joint targets |
| [`src/arm_control/src/moveit_control_node.cpp`](https://github.com/PP-Algernon/RM_PRIME_Engine_ROS2/blob/main/src/arm_control/src/moveit_control_node.cpp) | Command source for MoveIt trajectories |
| [`src/arm_control/config/arm_controller.yaml`](https://github.com/PP-Algernon/RM_PRIME_Engine_ROS2/blob/main/src/arm_control/config/arm_controller.yaml) | Arm controller configuration |
| [`src/arm_hardware_sdk/src/serial_driver.cpp`](https://github.com/PP-Algernon/RM_PRIME_Engine_ROS2/blob/main/src/arm_hardware_sdk/src/serial_driver.cpp) | Serial link to the embedded controller: protocol parsing and calibration |
| [`src/arm_hardware_sdk/src/delta_kinematics.cpp`](https://github.com/PP-Algernon/RM_PRIME_Engine_ROS2/blob/main/src/arm_hardware_sdk/src/delta_kinematics.cpp) | Forward kinematics for a delta mechanism |
| [`src/arm_simulation/`](https://github.com/PP-Algernon/RM_PRIME_Engine_ROS2/tree/main/src/arm_simulation) | Gazebo and MuJoCo launch files, MJCF models, a world file and the simulation adapter node |
| [`src/moveit_config/`](https://github.com/PP-Algernon/RM_PRIME_Engine_ROS2/tree/main/src/moveit_config) | MoveIt setup: SRDF, joint limits, kinematics and launch files |
| [`src/moveit_resource/`](https://github.com/PP-Algernon/RM_PRIME_Engine_ROS2/tree/main/src/moveit_resource) | URDF and STL meshes of the arm |
| [`archive/`](https://github.com/PP-Algernon/RM_PRIME_Engine_ROS2/tree/main/archive) | Older dynamics, kinematics and MoveIt packages, with a `COLCON_IGNORE` file so colcon skips them |

## Good to know

- The README describes `pd_control.py`, `impedance_control.py` and `control_algorithm_base.py`, but none is in the file list. The README places this control step between the arm controller and its output, so expect to write or obtain the scripts.
- The README calls the simulation package a placeholder with its design undecided, and the interface package still to be refined. Simulation launch files and models are present, but the README does not explain how to run them.
- The README gives no measured results: no arm accuracy, control latency, payload or match record.
- Gravity compensation and KDL dynamics source files appear only in `archive/`. The active `arm_control` package lists the headers `kdl_dynamics.h` and `force_control.h` without matching source files.
- For another arm, replace the URDF, meshes and MoveIt configuration, then set joint names, zero positions, conversion rates, joint offsets and the four delta mechanism dimensions.
- Listed parameters: 100 Hz loop and publish rates, torque limit 10.0, impedance stiffness 100.0 and damping 20.0 on all 7 joints. Zeros and offsets are all 0.0 and conversion rates all 1.0, so calibrate before driving hardware.
- The serial protocol is not documented in the README; read `serial_driver.cpp` and the two message files. The STM32H723 firmware is in a separate repository that the README does not link.
- No license is stated, so reuse terms are unknown. Ask the authors before copying code.
- The README uses `~/RoboMaster/engine_robot/RM_Engine_ROS2` as the workspace path, which differs from the repository name. It also links `ROS2_MIGRATION.md`, which is not in the file list.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
