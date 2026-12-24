# Manipulator: ROS/MoveIt control code for a 2023 engineer robot arm (ZJU HelloWorld)

<!-- source: https://github.com/MickyFlowers/Manipulator -->
<!-- section: embedded/engineer-control -->
<!-- about: ROS Noetic and MoveIt control code for HelloWorld's (Zhejiang University) 2023 engineer robot arm, with YAML motion groups, motor drivers, Gazebo simulation and a list of known faults. -->

ROS Noetic and MoveIt control code for the robot arm on HelloWorld's (Zhejiang University) 2023 RoboMaster engineer. It covers inverse kinematics, path planning, collision checking, Cartesian servoing and Gazebo simulation. The README lists several unsolved faults.

[Repository](https://github.com/MickyFlowers/Manipulator) · C · Hello World (Zhejiang University) · 2023 · license: not stated · last change 2025-01-09

## What you need

- Ubuntu 20.04
- ROS Noetic
- MoveIt 1, built from source
- wstool, catkin_tools, rosdep
- Intel NUC onboard computer
- STM32-based C board as serial link to the hardware
- Damiao and Unitree motors
- Remote controller, read through the C board
- Gazebo and RViz for simulation and display (optional)

## Build and run

1. Install tools: `sudo apt install python3-wstool python3-catkin-tools python3-rosdep`, then run `rosdep update`.
2. Create `~/moveit_ws/src`. From `~/moveit_ws`, run `wstool init src`, `wstool merge -t src <URL of moveit.rosinstall>` (full URL in the README) and `wstool update -t src`.
3. Install dependencies from `~/moveit_ws`: `rosdep install -y --from-paths src --ignore-src --rosdistro ${ROS_DISTRO}`
4. Configure: `catkin config --extend /opt/ros/${ROS_DISTRO} --cmake-args -DCMAKE_BUILD_TYPE=Release`, then run `catkin build` in `~/moveit_ws`.
5. Clone this repository into `~/moveit_ws/src` and run `catkin build` again from `~/moveit_ws`.
6. Load the workspace from `~/moveit_ws`: `source devel/setup.bash`
7. Start: `roslaunch engineer engineer.launch`
8. To open RViz or simulate in Gazebo, change the parameters in `engineer/launch/engineer.launch`.

## Where things are

| Path | What is there |
|---|---|
| `engineer/launch/engineer.launch` | Main launch file, with parameters for RViz and Gazebo |
| `engineer/src/algorithm` | PID control and the IIR filter used on motor feedback |
| `engineer/src/controller` | ros_control controllers for gimbal, suction cup (GPIO) and ore bin |
| `engineer/src/dev` | Drivers for C board serial link, Damiao motors, Unitree motors and remote controller |
| `engineer/src/engineer_hardware_interface` | Node that passes controller outputs to the hardware |
| `engineer/src/middleware` | Runs YAML motion groups, manages collision objects, does servoing |
| `engineer/src/task` | Overall control logic; sends action goals and Cartesian velocities to the middleware |
| `engineer/config/middleware/servo_config.yaml` | Servo settings |
| [`engineer_moveit_config/`](https://github.com/MickyFlowers/Manipulator/tree/main/engineer_moveit_config) | Generated MoveIt settings: kinematics, OMPL planning, joint limits |
| [`engineer_description/`](https://github.com/MickyFlowers/Manipulator/tree/main/engineer_description) | Arm URDF exported from SolidWorks |
| [`environment_description/`](https://github.com/MickyFlowers/Manipulator/tree/main/environment_description) | Collision models of the car body and the small and large resource islands |
| [`engineer_visual/`](https://github.com/MickyFlowers/Manipulator/tree/main/engineer_visual) | Vision group's package; a service call returns the exchange station pose |

## Good to know

- Arm and ore-bin motions are defined in YAML motion groups: target pose, tolerances, speed and acceleration scale, gripper state. New sequences need only a configuration change.
- Obstacles such as the small resource island are STL meshes listed in YAML with a reference frame and pose. They are added to or removed from the planning scene as motion groups run.
- Servo control often stops the arm near singularities; the README says the probability is fairly high.
- The arm needs a combined limit, theta2 + theta3 below a constant, to stay within the height limit. MoveIt reads only the URDF `limit` tags. Attempts with OMPL and height obstacles still sometimes planned past it.
- Camera-to-arm calibration has a large error, blamed on motor backlash and assembly error. The exchange station pose service works but was not carefully tested and was inaccurate in earlier tests.
- All device data passes through the STM32 board. Limited link capacity means the NUC cannot directly read several motors, including those of the gimbal, chassis and ore bin.
- The SolidWorks URDF export is inaccurate; its parameters must be corrected from SolidWorks measurements. MoveIt generates `engineer_moveit_config` from this URDF.
- Calibration of motors without encoders is unresolved. The README refers to `calibration_controller` in the `rm-control` project of Guangdong University of Technology.
- No license is stated. The README's clone command points to ZJU-HelloWorld/Manipulator, not this copy. The block diagram is still a TODO, and wiring and STM32 firmware are not described.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
