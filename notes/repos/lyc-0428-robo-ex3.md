# robo_ex3: RoboMaster EP tennis ball and bottle sorting, course experiment 3, group 21

<!-- source: https://github.com/lyc-0428/robo_ex3 -->
<!-- section: s1-ep/projects -->
<!-- about: Course project that uses YOLO to find, grasp and sort tennis balls and bottles with a RoboMaster EP, in Gazebo simulation and on the real robot. -->

Course project by group 21 that makes a RoboMaster EP find, grasp and sort tennis balls and water bottles using YOLO. It has a ROS 2 / Gazebo simulation and a separate real-robot program (V10) for a Jetson. Both have run instructions; no verified real-robot success rate is given.

[Repository](https://github.com/lyc-0428/robo_ex3) · Python · license: MIT · last change 2026-09-20

## What you need

- RoboMaster EP with robotic arm, gripper and camera
- NVIDIA Jetson on the same network as the EP
- Simulation: Ubuntu 22.04, ROS 2 Humble, Gazebo Fortress
- Simulation: `ros_gz_bridge` or `ros_ign_bridge`, `ros2_control`, `gz_ros2_control`
- Simulation: Python 3, PyTorch, Ultralytics, OpenCV, NumPy below 2
- Simulation: local graphical desktop on the Jetson for the Gazebo and detection windows
- Real robot: Python 3, RoboMaster Python SDK, `torch`, `ultralytics`, `opencv-python`, `numpy`
- Real robot: black tape marking the edge of the drop zones

## Build and run

1. Install the common ROS packages: `sudo apt install ros-humble-ros-gz-bridge ros-humble-cv-bridge ros-humble-rqt-image-view`. Keep NVIDIA's own PyTorch build on the Jetson.
2. Build the simulation: in `digital/`, run `source ./activate_team21.sh`, then `colcon build --symlink-install --packages-select robomaster_pick_place_sim`.
3. Start the six-object scene: `bash ./run_vision_sorting_improved.sh 21 nominal`. 21 is the random seed. Replace `nominal` with `unknown` or `empty` for the fault scenes.
4. Deploy to the Jetson from a Mac: in `real/minified`, run `JETSON_HOST=adam@<JETSON_IP> bash ./install_mac.sh`. It installs to `/home/adam/Team21/yjh/real_grid_sorting_v10`.
5. Lift the wheels or clear the area, join the EP Wi-Fi from the Jetson, and go to the install folder.
6. Test detection and approach without grasping: `python3 ./vision/grasp_v10.py --target auto --sort-mode --nav-only`.
7. Run the full real-robot task: `bash ./run_grasp_v10.sh`. The log should show `BUILD: RESTORED-MOTION-COUNT-ONLY`. Stop with `Q`, `Esc` or `Ctrl+C`.
8. Run the simulation unit tests from the repository root: `python3 -m unittest discover -s digital/tests -p 'test_*.py' -v`.

## Where things are

| Path | What is there |
|---|---|
| [`ACTIVE_VERSION.md`](https://github.com/lyc-0428/robo_ex3/blob/main/ACTIVE_VERSION.md) | States which real-robot version is current |
| `real/minified/vision/grasp_v10.py` | Main real-robot program: vision, navigation, grasping and sorting |
| `real/minified/real/pick_place_lua_params.py` | Gripper and arm logic carried over from experiment 2 |
| `real/minified/` | Current V10 release: YOLO weights, `grasp_profile_*.json` grasp calibration, run and install scripts |
| `digital/actions/` | Simulation detection, grasping, state machine and scene logic |
| `digital/src/robomaster_pick_place_sim/` | ROS 2 package with launch files, URDF and parameters |
| `digital/src/robomaster_pick_place_sim/config/vision_sorting_improved.yaml` | Main simulation parameters |
| `digital/tests/` | Pure Python tests for the simulation logic |
| [`bottle_tennisball_best.pt`](https://github.com/lyc-0428/robo_ex3/blob/main/bottle_tennisball_best.pt) | Copy of the trained two-class YOLO weights |
| [`0919real_sorting_ROS2.log`](https://github.com/lyc-0428/robo_ex3/blob/main/0919real_sorting_ROS2.log) | Log at the top level, named as a real-robot sorting run |
| [`0919_gazebo_sorting.log`](https://github.com/lyc-0428/robo_ex3/blob/main/0919_gazebo_sorting.log) | Log at the top level, named as a Gazebo sorting run |
| test/, try/, new_lpx/ | Development history, not the current entry points |

## Good to know

- This is coursework on the RoboMaster EP, not a competition robot. The README describes no armor plate detection, shooter or referee system code.
- The course target is at least 5 of 6 objects sorted correctly. The README reports no real-robot score, and says results must be judged from video, manual checks and logs.
- On the real robot, `sorted_count` counts completed pick-and-place actions, not confirmed objects. No camera check follows a drop, so a logged placement does not prove the object landed in the right zone.
- The real robot looks only at the middle 50% of the 640 x 360 image and picks the lowest box as the nearest target. Confidence thresholds are 0.35 for tennis balls and 0.25 for bottles.
- Tennis balls go left and bottles go right. The robot strafes until the black tape stays out of view, then drops the object. Tape detection uses a gray threshold of 60 and an area of 250 to 6500, so expect to retune it for your lighting.
- If the tape image goes stale or the tape edge is not confirmed, the robot stops and keeps holding the object. After a failed grasp it opens the gripper, backs up and searches again.
- The real robot stops after one full back-and-forth search with no usable target. `--max-items 6` does not force it to exit.
- The two halves start differently: the simulation uses one ROS 2 launch file, while the real robot runs a Python SDK script. The documented install path is specific to this team's Jetson account.
- Deploy the YOLO weights, grasp calibration files and main program together as one version, or they may not match. The README reports 68 passing simulation tests, which do not replace a full Gazebo or robot run. It describes no training steps or dataset. The license is MIT.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
