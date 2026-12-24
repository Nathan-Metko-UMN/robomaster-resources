# Robotic-Arm-Precision-Gripping: RoboMaster EP pick-and-place, ROS 2 sim and SDK script

<!-- source: https://github.com/Jay-shao/Robotic-Arm-Precision-Gripping -->
<!-- section: s1-ep/projects -->
<!-- about: ROS 2 Humble and Gazebo pick-and-place demo for the RoboMaster EP arm, plus a separate Python SDK script for the real robot; the simulated block is moved by script, not gripped. -->

Moves a block from point A to point B and returns home, for the RoboMaster EP education robot. It has a ROS 2 Gazebo demo and a separate Python SDK script for the real arm. It looks like coursework (one archive is named "19 groups, Experiment 2"). Grasping physics is not simulated.

[Repository](https://github.com/Jay-shao/Robotic-Arm-Precision-Gripping) · Python · license: not stated · last change 2026-09-14

## What you need

- RoboMaster EP with arm and gripper (real-robot script only)
- Ubuntu 22.04 (simulation)
- ROS 2 Humble
- Gazebo Fortress
- `ros-humble-ros-gz` and `ros-humble-gz-ros2-control`
- `ros-humble-ros2-control` and `ros-humble-ros2-controllers`
- `python3-colcon-common-extensions` and `python3-rosdep`
- RoboMaster Python SDK (`robomaster` from pip, version not pinned)

## Build and run

1. Install ROS 2 Humble on Ubuntu 22.04, then use apt to install the ROS, colcon and rosdep packages listed under needs. Run `sudo rosdep init` once if never done, then `rosdep update`.
2. Create `~/robomaster_ep_ws/src` and copy `robomaster_description/` and `robomaster_ep_sim/` into it.
3. In `~/robomaster_ep_ws`, run `source /opt/ros/humble/setup.bash`, then `rosdep install --from-paths src --ignore-src -r -y --rosdistro humble`.
4. Build with `colcon build --symlink-install --executor sequential --base-paths src --packages-select robomaster_description robomaster_ep_sim`, then `source install/setup.bash`.
5. Terminal 1: `ros2 launch robomaster_ep_sim sim.launch.py`.
6. Terminal 2: source both setup files, check that `ros2 control list_controllers` shows both controllers `active`, then run `ros2 run robomaster_ep_sim test_motion.py` (always 5 rounds).
7. Real robot setup: `python -m pip install robomaster`, join the robot's Wi-Fi access point, calibrate the A and B coordinates at the top of `robot_control.py`, and clear the arm's workspace.
8. Real robot test: `python robot_control.py --conn ap --loops 1`. The arm moves to home at start and exit. Put the object back at A by hand before the next run.

## Where things are

| Path | What is there |
|---|---|
| [`robot_control.py`](https://github.com/Jay-shao/Robotic-Arm-Precision-Gripping/blob/main/robot_control.py) | Standalone Python SDK program for the real EP; coordinates and gripper power are set at the top |
| `robomaster_ep_sim/scripts/test_motion.py` | Inverse kinematics, motion sequence, motion parameters and CSV logging for the simulation |
| `robomaster_ep_sim/launch/sim.launch.py` | Starts the scene, robot, controllers and clock bridge |
| `robomaster_ep_sim/config/controllers.yaml` | Joint list, interfaces and update rate |
| `robomaster_ep_sim/worlds/pick_place.sdf` | Table, A and B markers, and target block |
| `robomaster_ep_sim/urdf/robomaster_ep.urdf.xacro` | Robot model entry point and ros2_control setup |
| [`robomaster_description/`](https://github.com/Jay-shao/Robotic-Arm-Precision-Gripping/tree/main/robomaster_description) | Community EP model: Xacro files, meshes, launch files and MIT license |
| [`logs/`](https://github.com/Jay-shao/Robotic-Arm-Precision-Gripping/tree/main/logs) | Saved run records, including a simulation run dated 2026-09-14 |

## Good to know

- The simulated block is static with gravity off. The script moves it through the Gazebo `/world/default/set_pose` service after each arm segment, so the simulation says nothing about grip force, friction or accuracy.
- The script computes 3 main joint angles from the target position and derives the other 5 arm joints by formula. `ep_arm_controller` drives 21 arm and gripper joints at 100 Hz. The script does not read back actual joint states.
- Simulation defaults in world x/z: A (0.23, 0.135) m, B (0.34, 0.135) m, travel height 0.185 m, 40 mm cube. If you move A or B, also move the scene markers and check the joint limits.
- Real-robot defaults: A (130, 30) mm, B (200, 50) mm, travel height 100 mm, gripper power 50. Here x is reach and y is height, so simulation values cannot be reused directly.
- The saved simulation log shows 5 of 5 rounds completed. `success` only means no exception was raised; placement error and grip were not measured.
- Real-robot screenshots show 5 of 5 successes, with gripper closing times of 0.96 to 1.11 s against a 1.4 s threshold. A 1.91 s close was flagged as a missed grasp. The original CSV is not included.
- The README says the missed-grasp detection in the screenshots differs from the current `robot_control.py`, so do not assume the current script has that tested behavior.
- The real-robot script defaults to 5 rounds with no pause to reload. If a motion wait fails, it falls back to a fixed delay, so its log does not prove that the arm reached each target.
- The model comes from jeguzzi/robomaster_ros and is MIT licensed. `robomaster_ep_sim/package.xml` declares Apache-2.0 without the license text. `robot_control.py` has no stated license.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
