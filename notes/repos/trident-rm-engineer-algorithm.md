# Trident engineer-algorithm: ROS 2 arm planning for an engineer robot

<!-- source: https://github.com/trident-rm/engineer-algorithm -->
<!-- section: embedded/engineer-control -->
<!-- about: ROS 2 Jazzy workspace that plans and drives an engineer robot arm with MoveIt and PyRoki, with keyboard control, a serial link and light-marker vision for energy units. -->

ROS 2 Jazzy workspace from team Trident that plans and drives an engineer robot's arm with MoveIt and PyRoki inverse kinematics, in simulation or over serial, plus a vision node that finds light markers for picking up energy units. Work in progress: deployment of the merged functions to the real arm is still a TODO.

[Repository](https://github.com/trident-rm/engineer-algorithm) · Python · Trident RoboMaster · license: not stated · last change 2026-10-21

## What you need

- ROS 2 Jazzy
- MoveIt, built from source in a separate `ws_moveit` workspace on the authors' machine
- PyRoki (Python inverse kinematics)
- Python packages in `requirements.txt`
- RViz 2
- Intel RealSense camera with librealsense; the L515 is mentioned and needs an older driver than the one in ROS Jazzy
- USB serial link to the arm (`/dev/ttyUSB*` or `/dev/ttyACM*`)

## Build and run

1. If the workspace is not at `/home/hku/robo_arm`, first change the absolute paths in `plan/CMakeLists.txt`.
2. In a new terminal, source in this order: `/opt/ros/jazzy/setup.bash`, then `~/ws_moveit/install/setup.bash`. Run `colcon build`, then `source ./install/setup.bash`.
3. Simulation demo: `ros2 launch plan plan_movegroup_robo_arm.launch.py`, wait for RViz to load, then follow the terminal prompts.
4. Keyboard jogging in 1 cm steps: `ros2 launch plan key_step_control.launch.py` (W/S up/down, A/D left/right, Q/E back/forward, I/K along the end-effector Z axis).
5. Serial access: `sudo usermod -aG dialout $USER`, log in again, then run `ros2 run plan read_data` to print received bytes in hex.
6. Real arm: `ros2 launch plan real_world.launch.py` moves the end effector up 10 cm; `real_world_new.launch.py` keeps its motion within a plane.
7. Full flow, separate terminals: `python3 ./src/plan/scripts/pyroki_ik_node.py`; `ros2 launch plan flow_with_pyroki.launch.py`; `ros2 run plan keyboard_input`; `ros2 run pose_gen marker_reco_node`.
8. Full flow keys: G follow the PyRoki controller, W/S/A/D/E/Q and I/K incremental moves, R restrain one direction, T turn about the P axis, 1-6 fetch an energy unit, X exit.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/trident-rm/engineer-algorithm/blob/main/README.md) | Launch commands, key bindings, topics, serial troubleshooting, dated debug log |
| `src/arms/robo_arm10/` | Current arm description, 7 links; the seventh is a virtual link at the gripper center |
| `src/arms/robo_arm10_moveit_config/` | MoveIt configuration; planning group `arm`, end effector `gripper` |
| `src/plan/` | Planning and control nodes and launch files |
| `src/plan/scripts/pyroki_ik_node.py` | PyRoki inverse kinematics node, started first in the full flow |
| `src/tools/` | Communication library |
| `src/app/` | Application layer package, reserved for later |
| [`debug_serial.py`](https://github.com/trident-rm/engineer-algorithm/blob/main/debug_serial.py) | Serial debug script that prints data in hex |
| [`requirements.txt`](https://github.com/trident-rm/engineer-algorithm/blob/main/requirements.txt) | Python dependencies |

## Good to know

- No license is stated, so ask the team before reusing the code.
- The arm model is specific to `robo_arm10`; another arm needs its own URDF and MoveIt configuration (the README points to MoveIt Setup Assistant for the SRDF). Keep inertia off `base_link`: KDL does not support it on the root link.
- Open TODOs: automatic serial port detection, testing the plane constraint algorithm, merging basic functions and deploying them to the real arm, and moving all arm files to `robo_arm10`.
- Target offsets noted in the README: subtract the chassis height from the height, add the distance from the arm base to the front of the wheels in x, and leave y unchanged.
- The README ends with an unexplained MoveIt error: `Unknown planner: 'geometric::BITstar'`. Check the OMPL planner settings if you see it.
- The log changes the camera extrinsics twice, once after finding the camera frame was upside down. It says the camera link still has to be added to the URDF so its pose follows the arm.
- Planning once failed on paths that had worked; the authors traced it to a deleted SRDF line about link2 and link3 collision checking. They also advise checking joint limits and `kinematics.yaml`.
- If RViz 2 fails on dynamic linking, the log advises deleting `build`, `install` and `log`, then rebuilding in a clean shell.
- The README gives no success rate, cycle time or accuracy, does not document the serial protocol, and leaves the `pose_gen` how-to section empty.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
