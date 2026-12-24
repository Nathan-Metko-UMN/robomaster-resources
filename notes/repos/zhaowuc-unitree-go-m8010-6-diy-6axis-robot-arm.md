# DIY 6-axis arm on Unitree GO-M8010-6 motors: CAD, MuJoCo model and MoveIt 2 config

<!-- source: https://github.com/zhaowuc/unitree-go-m8010-6-diy-6axis-robot-arm -->
<!-- section: mechanical/engineer -->
<!-- about: CAD, MuJoCo kinematic model and MoveIt 2 config for a DIY six-axis arm with GO-M8010-6 and DM-G6220 motors; dynamics values are placeholders and ROS 2 control is still planned. -->

Design and simulation files for a self-built six-axis arm with a gripper and camera, driven by GO-M8010-6 and DM-G6220 motors. Version V15.13 has full CAD and an unloaded kinematic simulation; dynamics and ROS 2 control are not finished. Not tied to a RoboMaster robot or team.

[Repository](https://github.com/zhaowuc/unitree-go-m8010-6-diy-6axis-robot-arm) · Python · license: MIT · last change 2026-10-04

## What you need

- Unitree GO-M8010-6 joint motors (two of them on J2)
- DM-G6220 motor (joint not stated in the README)
- FreeCAD for the .FCStd assemblies (version not stated)
- Python and MuJoCo for the kinematic model (versions not stated)
- ROS 2 and MoveIt 2 for the workspace (distribution not stated)
- Git LFS for CAD, mesh and video files

## Build and run

1. Install Git LFS, clone the repository, then run `git lfs install` and `git lfs pull` to get the real CAD and mesh files.
2. Open the V15.13 full-assembly `.FCStd` file in the top folder with FreeCAD to inspect the arm.
3. For the simulation, read `mujoco_kinematic_v1/README.md` first. The main README gives no launch command; the likely entry point, judging by its name, is `mujoco_kinematic_v1/launch_viewer.py`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/zhaowuc/unitree-go-m8010-6-diy-6axis-robot-arm/blob/main/README.md) | Overview, joint chain, tool center point, current limits and folder guide (Chinese) |
| [`mujoco_kinematic_v1/README.md`](https://github.com/zhaowuc/unitree-go-m8010-6-diy-6axis-robot-arm/blob/main/mujoco_kinematic_v1/README.md) | Notes for the MuJoCo kinematic version |
| [`mujoco_kinematic_v1/go_m8010_arm_v15_13_kinematic.xml`](https://github.com/zhaowuc/unitree-go-m8010-6-diy-6axis-robot-arm/blob/main/mujoco_kinematic_v1/go_m8010_arm_v15_13_kinematic.xml) | MuJoCo model of the arm |
| [`mujoco_kinematic_v1/launch_viewer.py`](https://github.com/zhaowuc/unitree-go-m8010-6-diy-6axis-robot-arm/blob/main/mujoco_kinematic_v1/launch_viewer.py) | Viewer script, by its name |
| [`mujoco_kinematic_v1/kinematic_guard.py`](https://github.com/zhaowuc/unitree-go-m8010-6-diy-6axis-robot-arm/blob/main/mujoco_kinematic_v1/kinematic_guard.py) | Self-collision guard, by its name |
| [`mujoco_kinematic_v1/build_model.py`](https://github.com/zhaowuc/unitree-go-m8010-6-diy-6axis-robot-arm/blob/main/mujoco_kinematic_v1/build_model.py) | Model build script, by its name |
| [`mujoco_kinematic_v1/VM_ENVIRONMENT_VERIFICATION.md`](https://github.com/zhaowuc/unitree-go-m8010-6-diy-6axis-robot-arm/blob/main/mujoco_kinematic_v1/VM_ENVIRONMENT_VERIFICATION.md) | Environment check notes, by its name |
| [`mujoco_kinematic_v1/meshes/collision_convex_m/`](https://github.com/zhaowuc/unitree-go-m8010-6-diy-6axis-robot-arm/tree/main/mujoco_kinematic_v1/meshes/collision_convex_m) | Convex collision meshes (STL), sorted by link |
| [`rigid_links_v15_13/`](https://github.com/zhaowuc/unitree-go-m8010-6-diy-6axis-robot-arm/tree/main/rigid_links_v15_13) | Rigid link meshes and export definitions for ROS 2 and MuJoCo |
| [`evidence/`](https://github.com/zhaowuc/unitree-go-m8010-6-diy-6axis-robot-arm/tree/main/evidence) | Motion evidence for the physical arm, including an MP4 video |

## Good to know

- Mass, center of mass, inertia, speed, torque, damping, friction and payload values still need measured data. The README warns against using the placeholders for final dynamics or torque control on the real arm.
- J2 is one joint driven by two mirrored GO-M8010-6 motors. Software must treat it as a single joint, so the arm has six degrees of freedom, J1 to J6.
- The MuJoCo model covers shape, dimensions, joint motion, mechanical limits and self-collision without load. It includes a physical grid floor and a temporary joint control window.
- The nominal tool center point is about (-1.19, 0.06, 92.49) mm in the gripper frame, midway between the silicone grip pads at ClosureAngle 0 degrees. It exists only in MuJoCo, not in ROS TF or MoveIt.
- Still planned: gravity compensation, a moving tool center point, the ROS 2 control chain, fuller MoveIt 2 planning and vision-based grasping with "Gemini Pro" (the README does not explain this name).
- The ROS 2 workspace (`ros2_ws/`), with URDF/Xacro and MoveIt 2 config, is inside the V15.13 delivery folder, which has a Chinese name. So are the gripper and camera source models.
- The README gives no parts list, wiring, motor firmware, assembly guide, payload or reach. Joint limits and collision checks are in separate JSON and Markdown files, not summarized there.
- For a RoboMaster engineer robot, treat it as a reference for joint layout and simulation setup. The README does not mention RoboMaster rules, size limits or ore handling.
- The project uses the MIT license. Third-party models, dependencies and media keep their own licenses.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
