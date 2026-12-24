# robomaster-pick-place-sim: RoboMaster EP arm pick and place in ROS 2 and Gazebo

<!-- source: https://github.com/X-u-e-B-a-o/robomaster-pick-place-sim -->
<!-- section: s1-ep/projects -->
<!-- about: ROS 2 Humble and Gazebo Fortress course project for fixed-point pick and place with a RoboMaster EP arm, with a real-robot branch but no verified trial results. -->

A course project that moves a 7 cm cube between two fixed points with a simulated RoboMaster EP/Core arm, using MoveIt 2 and analytical inverse kinematics. A separate branch adapts it to a real EP. The code is described as complete, but no verified five-run result exists for simulation or hardware.

[Repository](https://github.com/X-u-e-B-a-o/robomaster-pick-place-sim) · C++ · license: not stated · last change 2026-09-22

## What you need

- Ubuntu 22.04
- ROS 2 Humble
- Gazebo Fortress (Ignition Gazebo)
- MoveIt 2 with OMPL
- ros2_control, ros2_controllers and gz_ros2_control
- Python 3
- For hardware: a RoboMaster EP and the RoboMaster SDK

## Build and run

1. Install packages: `sudo apt install ros-humble-moveit ros-humble-ros-gz ros-humble-ros2-control ros-humble-ros2-controllers ros-humble-controller-manager`
2. Clone the repository into `~/colcon_ws/src`. For the real EP, also run `git checkout real-ep-arm` inside it.
3. In `~/colcon_ws`: `source /opt/ros/humble/setup.bash`, then `rosdep install --from-paths src --ignore-src -r -y`, then `colcon build --symlink-install`
4. `source install/setup.bash` and `export GZ_VERSION=fortress`
5. Check the nodes with `ros2 pkg executables robomaster_pick_place_sim`. Expect `pick_place_moveit`, `calibrate_pose` and `test_joints`.
6. Start the simulation: `ros2 launch robomaster_pick_place_sim pick_place_moveit.launch.py use_rviz:=true`
7. Real EP: calibrate with `ros2 run robomaster_ep_driver calibrate_real`, then test with `ros2 launch robomaster_ep_driver pick_place_real.launch.py dry_run:=true`
8. Real EP motion: run the same launch file without `dry_run`. Software freeze: `ros2 service call /ep_arm/freeze std_srvs/srv/SetBool "{data: true}"`. It does not replace a power cut or emergency stop.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/X-u-e-B-a-o/robomaster-pick-place-sim/blob/main/README.md) | Full project description in Chinese: parameters, kinematics, launch steps, known inconsistencies |
| [`robomaster_pick_place_sim/`](https://github.com/X-u-e-B-a-o/robomaster-pick-place-sim/tree/main/robomaster_pick_place_sim) | Root version of the Python ROS 2 package |
| [`lpx/`](https://github.com/X-u-e-B-a-o/robomaster-pick-place-sim/tree/main/lpx) | Later, fuller implementation: task node, kinematics, pose calibration, joint test and `robomaster_ep_driver/` |
| [`config/`](https://github.com/X-u-e-B-a-o/robomaster-pick-place-sim/tree/main/config) | Controller and pick-and-place parameters |
| [`launch/`](https://github.com/X-u-e-B-a-o/robomaster-pick-place-sim/tree/main/launch) | Launch files for Gazebo alone and for the full MoveIt task |
| [`robomaster_ep_moveit_config/`](https://github.com/X-u-e-B-a-o/robomaster-pick-place-sim/tree/main/robomaster_ep_moveit_config) | MoveIt 2 configuration for the EP arm |
| [`urdf/`](https://github.com/X-u-e-B-a-o/robomaster-pick-place-sim/tree/main/urdf) | Robot model of the EP/Core for Gazebo |
| [`meshes/`](https://github.com/X-u-e-B-a-o/robomaster-pick-place-sim/tree/main/meshes) | Mesh files for the robot model |
| [`worlds/`](https://github.com/X-u-e-B-a-o/robomaster-pick-place-sim/tree/main/worlds) | Gazebo world with the table, object and points A and B |
| [`snapshots/`](https://github.com/X-u-e-B-a-o/robomaster-pick-place-sim/tree/main/snapshots) | Static snapshots of the model |
| [`setup.py`](https://github.com/X-u-e-B-a-o/robomaster-pick-place-sim/blob/main/setup.py) | Node registration; the root and `lpx/` versions have differed |

## Good to know

- No saved log, CSV or JSON proves a five-trial run. The README marks all five simulation and all five hardware trials "Not verified"; the course target was at least 4 of 5.
- The README reports that the pick, place and two approach points have valid analytical solutions within joint limits. This is a static calculation, not a grasp success rate.
- The root folder and `lpx/` hold different versions of the code, and the README does not name one as final. Compare both, including `setup.py`, before building.
- Known mismatches in some versions: the green B marker in Gazebo is not at the `place_point` parameter, and the table size and position differ between Gazebo and MoveIt. Fix both before trusting collision checks.
- The simulated arm is a 3-joint model (yaw, lift, wrist) with links of 0.28 m and 0.22 m. The real EP arm is built differently, so the driver converts trajectories to 2D coordinates for `robotic_arm.moveto(x, y)`.
- The real-arm mapping uses two calibration anchors. Default values are examples and must be measured again on your robot. Default workspace limits are x 0 to 220 mm and y 0 to 150 mm.
- There is no vision: object and target positions are fixed parameters. Before moving, the task checks inverse kinematics against MoveIt with about 5 mm tolerance and plans all 7 path segments.
- The course specified a mechArm 270 with a Jetson Orin, but the hardware branch targets the RoboMaster EP. The README warns against presenting EP work as mechArm results.
- No license is stated. This is course work on the RoboMaster EP/Core, not code for a competition engineer robot.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
