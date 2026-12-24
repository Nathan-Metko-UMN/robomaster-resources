# ddt_ros2_control: ROS 2 simulation and RL deployment for DDT D1 and Tita robots

<!-- source: https://github.com/DDTRobot/ddt_ros2_control -->
<!-- section: autonomy/simulation -->
<!-- about: DDT's ROS 2 Humble packages for running ONNX reinforcement learning policies on D1 and Tita robots in Webots, Gazebo or MuJoCo and on hardware. -->

Vendor code from Direct Drive Technology (DDT) that runs trained reinforcement learning policies on its D1, D1H and Tita robots, first in Webots, Gazebo or MuJoCo, then on D1 and Tita hardware. It has 15 ROS 2 packages, with keyboard and radio control. It is not RoboMaster code.

[Repository](https://github.com/DDTRobot/ddt_ros2_control) · C++ · Direct Drive Technology (company) · license: Varies by package, see each package.xml · last change 2026-10-30

## What you need

- Ubuntu 22.04, or the Docker image described in `docker/README.md`
- ROS 2 Humble with `ros-humble-ros2-control` and `ros-humble-ros2-controllers`
- ONNX Runtime 1.10.0 (x64 or aarch64) for the RL controller
- Webots option: `ros-humble-webots-ros2`, `ros-humble-webots-ros2-control`
- Gazebo option: `ros-humble-gazebo-ros`, `ros-humble-gazebo-ros2-control`
- MuJoCo option: MuJoCo 3.3.0 source cloned into the workspace
- For hardware: a DDT D1 (with its `d1-ros2` software) or Tita robot
- Optional: ELRS radio remote for teleoperation

## Build and run

1. Install the ROS 2 packages and one simulator. Unpack ONNX Runtime 1.10.0, then copy its `include` files to `/usr/include` and its `lib` files to `/usr/lib`.
2. Create `~/ddt_ros2_ws` and place this repository there as `src`. For MuJoCo, also run `git clone -b 3.3.0 https://github.com/google-deepmind/mujoco.git` in the workspace.
3. In the workspace, build the controller and a simulator: `colcon build --symlink-install --packages-up-to rl_controller webots_bridge` (or `gazebo_bridge`, `mujoco_bridge`).
4. Build robot models and input tools: `colcon build --symlink-install --packages-up-to d1_description d1h_description teleop_command keyboard_controller`.
5. Run `source install/setup.bash`, then `ros2 launch rl_controller sim_webots.launch.py robot:=d1 terrain:=empty_world` (or `stairs`, `uneven`). Gazebo: `sim_gazebo.launch.py robot:=d1h`. MuJoCo: `sim_mujoco.launch.py robot:=d1`.
6. Run `ros2 run keyboard_controller keyboard_controller_node`. Press `7` to stand up, wait about 2 s, then press `0` for the RL controller. For ELRS: `ros2 launch teleop_command teleop_command.launch.py`.
7. On a real D1, run `dpkg -l d1-ros2` first to choose the branch (see the safety note). Copy the code to the robot and build `rl_controller hardware_bridge` with `colcon build --symlink-install --packages-up-to`.
8. Stop the stock service with `sudo systemctl stop d1_bringup.service`, check that no other ROS 2 nodes are running, then run `ros2 launch rl_controller hw.launch.py robot:=d1`.

## Where things are

| Path | What is there |
|---|---|
| `controller/rl_controller/` | RL controller package built on ros2_control |
| `controller/rl_controller/config/` | Per-robot folders with `controllers.yaml` and ONNX policies |
| `controller/rl_controller/config/d1/` | D1 policies, including `flat.onnx` and `stairs.onnx` |
| `controller/rl_controller/config/tita/stand.onnx` | Tita standing policy |
| `controller/rl_controller/include/rl_controller/fsm/` | State machine interfaces; implementations are under `src/fsm/` |
| [`hardware/`](https://github.com/DDTRobot/ddt_ros2_control/tree/main/hardware) | `hardware_bridge` node and launch files, and the `tita_robot` driver |
| `hardware/tita_robot/docs/` | Tita hardware deployment guide |
| [`interaction/`](https://github.com/DDTRobot/ddt_ros2_control/tree/main/interaction) | Gazebo, Webots and MuJoCo bridges, plus keyboard and radio teleoperation |
| [`urdfs/`](https://github.com/DDTRobot/ddt_ros2_control/tree/main/urdfs) | URDF, XACRO and MuJoCo models: d1, d1h, tita, titatit |
| [`ros_utils/`](https://github.com/DDTRobot/ddt_ros2_control/tree/main/ros_utils) | Shared ROS topic utilities |
| `docker/README.md` | Instructions for the provided Docker image |

## Good to know

- Safety: if the installed `d1-ros2` version is dated April 1, use the `compress_v1` branch. The README warns that using `main` with that version makes the robot lose control.
- For `compress_v1`, source the robot's D1 ROS 2 setup file before building `hardware_bridge`. The README spells its folder both `/opt/d1-ros2` and `/opt/d1_ros2`, so check which exists.
- The README's `git clone` command for `compress_v1` uses a GitHub web page address, which git cannot clone. Clone the repository normally and check out that branch.
- The D1 model does not currently load in Gazebo; the README's Gazebo example uses `robot:=d1h`.
- MuJoCo with D1 needs a manual fix: copy `meshes` from `d1h_description` to `d1_description`, uncomment the meshes entry in its `CMakeLists.txt`, and rebuild that package.
- To change policy, edit the robot's `controllers.yaml` and its ONNX file path. The README describes no training code and gives no steps for adding another robot.
- Troubleshooting: set `WEBOTS_HOME` (for example `/usr/lib/webots`) if Webots is not found, and `MUJOCO_DIR` if MuJoCo is not found. If a Tita build fails, include `rl_controller_parameters.hpp` without the `rl_controller/` prefix.
- No repository-wide license is stated. The README says licenses may differ by package, so check the `license` field in each `package.xml` before reusing code.
- The README gives no measured results, such as walking speed, control rate or sim-to-real error.

## Known problems and fixes

- **TITA cannot crouch in transform_up and jumps and falls on entering RL mode after the PR #13 gains.** In controllers.yaml set ff_torque to all 0.0, joint_kp: [350.0, 200.0, 120.0, 5.0] and joint_kd: [4.0, 2.0, 2.0, 0.5], each repeated for the second leg. Too much feedforward torque pulled the ankles together. Reporter says it seems better. ([issue 14](https://github.com/DDTRobot/ddt_ros2_control/issues/14))
- **TITA URDF from the robot (/opt/tita/ros/tita_description) differs from the repo. Which one is right?** Use the repo's URDF or xacro (same data) for simulation, control and training; the rl_0 policy was trained with it. PR #17 aligns the MuJoCo xml. The robot's old URDF has the same geometry, and no firmware change is planned. ([issue 12](https://github.com/DDTRobot/ddt_ros2_control/issues/12))
- **TITA stands very low in rl_0 and its height cannot be changed with keyboard_controller.** Expected. The public policy is only trained to follow velocity in the XY plane and ignores height commands. Training code is public in DDTRobot/ddt_rl_isaacgym. ([issue 12](https://github.com/DDTRobot/ddt_ros2_control/issues/12))
- **SSH and SDK over Wi-Fi to TITA are slow, with ping up to 130 ms.** Reporter's fix: sudo iw dev wlan0 set power_save off (making it permanent not answered). Maintainer suggests a shared Wi-Fi: USB to DBG port, ssh robot@192.168.42.1, sudo wifi-app -ap_off, then sudo wifi-app -on (not confirmed). ([issue 18](https://github.com/DDTRobot/ddt_ros2_control/issues/18))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
