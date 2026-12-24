# xeno-ros2: ROS 2 and MoveIt arm control for the C.ONE 2024 engineer robot

<!-- source: https://github.com/RoboMaster-DLMU-CONE/xeno-ros2 -->
<!-- section: embedded/engineer-control -->
<!-- about: ROS 2 workspace from C.ONE (Dalian Minzu University) that plans and drives a 2024 engineer robot arm with MoveIt and ros2_control; real-robot tuning is unfinished. -->

ROS 2 workspace that plans motion for an engineer robot's arm with MoveIt and drives its motors through ros2_control. Written by team C.ONE of Dalian Minzu University for the 2024 engineer. It can be built for simulation; tuning on the real robot is still an open to-do.

[Repository](https://github.com/RoboMaster-DLMU-CONE/xeno-ros2) · C++ · C ONE (Dalian Minzu University) · 2024 · license: MIT · last change 2025-08-28

## What you need

- DJI Manifold 2-G onboard computer (the team's platform)
- Ubuntu 22.04 or newer
- ROS 2 Humble (Ubuntu 22.04) or Jazzy (Ubuntu 24.04), desktop install
- rosdep (`python3-rosdep2`) for the remaining dependencies
- MoveIt and ros2_control
- The team's own Linux motor driver, Linux-Motor-Drivers (gitee.com/dlmu-cone/rm-linux-motor-driver)
- OneMotor library, whose MotorGuard class is used by the guard node
- Motors on a CAN bus (models not stated)

## Build and run

1. Install ROS 2: `sudo apt install ros-jazzy-desktop` on Ubuntu 24.04 or `sudo apt install ros-humble-desktop` on 22.04. Install `python3-rosdep2`, then run rosdep init and update.
2. In the repository root, fetch dependencies: `rosdep install --from-paths src --ignore-src -r -y`
3. Build with `colcon build`. For the simulated version use `colcon build --cmake-args -DXENO_CONTROL_SIMULATE=ON`.
4. Load the workspace: `source install/setup.bash` (or `setup.zsh`, `setup.sh`).
5. Test with a GUI: `ros2 launch xeno_control moveit_control.gui.launch.py`, then in a second terminal `ros2 launch xeno_moveit demo.launch.py` and plan in RViz. Optional external planning node: `ros2 run xeno_simple_move xeno_simple_move`.
6. Keyboard joint control: `ros2 launch xeno_control keyboard_control.gui.launch.py`, then `ros2 run xeno_keyboard xeno_keyboard_node`.
7. Real robot without a GUI: `ros2 launch xeno_control moveit_control.launch.py` and `ros2 launch xeno_moveit move_group.launch.py`.
8. Motor guard: `ros2 launch xeno_control_guard xeno_control_guard.launch.py`. Guard plus control: `ros2 launch xeno_control_guard xeno_control_guard_with_control.launch.py start_control:=true`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/RoboMaster-DLMU-CONE/xeno-ros2/blob/master/README.md) | Install, build, launch and keyboard instructions, in Chinese |
| [`src/`](https://github.com/RoboMaster-DLMU-CONE/xeno-ros2/tree/master/src) | ROS 2 source. The README names the packages xeno_control, xeno_moveit, xeno_simple_move, xeno_keyboard and xeno_control_guard; their exact paths were not listed |
| [`.github/`](https://github.com/RoboMaster-DLMU-CONE/xeno-ros2/tree/master/.github) | GitHub configuration; contents not listed |
| [`LICENSE`](https://github.com/RoboMaster-DLMU-CONE/xeno-ros2/blob/master/LICENSE) | MIT license text |

## Good to know

- Real-robot tuning is the only item on the to-do list and is unchecked, so do not expect ready-to-use gains.
- The `XenoHardware` class in `xeno_control` turns joint position targets, including those from the keyboard node, into motor output through position PID.
- The keyboard node covers six joints: extend (up/down arrows), sideways (left/right arrows), lift (`[` and `]`), and three forearm motors (`z`/`c`, `a`/`d`, `q`/`e`). Numpad 8/2/4/6, `{`/`}` and capital letters give the fast speed.
- The guard node sends safe frames that stop the CAN motors when communication is lost. It has its own launch file, separate from the normal control launch.
- The README does not explain how to install the motor driver or OneMotor, or how to set up the CAN interface. Check this before building for real hardware.
- Motor models, arm dimensions, wiring, CAN IDs and measured performance are not given. The development guide section is empty, and a code structure diagram is mentioned but absent from the README text.
- Another arm would need its own robot model, MoveIt configuration, motor mapping and PID gains. The README gives no porting steps.
- The clone command in the README points to a Gitee copy (gitee.com/dlmu-cone/xeno-ros2). The GitHub repository was created 2025-08-25 and last changed 2025-08-28.
- MIT license: reuse and modification are allowed if the copyright and license notice are kept.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
