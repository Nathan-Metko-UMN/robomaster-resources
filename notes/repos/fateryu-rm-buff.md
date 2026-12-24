# rm_buff: ROS 2 power rune auto-aim module for rm_vision (season 2024, team not stated)

<!-- source: https://github.com/FaterYU/rm_buff -->
<!-- section: vision/energy-rune -->
<!-- about: ROS 2 module for the 2024 power rune: detects blades with a YOLOv8 pose model, tracks the rune in 3D and fits big rune speed; works with rm_vision or alone. -->

ROS 2 module by GitHub user FaterYU that detects power rune blades, tracks the rune in 3D and outputs its state, including fitted speed parameters for the big rune. It plugs into the author's rm_vision framework or launches alone. The robot type is not stated, and the demo section is still marked TBD.

[Repository](https://github.com/FaterYU/rm_buff) · C++ · 2024 · license: MIT · last change 2024-06-16 · **[Code tour](../code-tours/fateryu-rm-buff.md)**

## What you need

- ROS 2 with `colcon` (distribution not named in the README)
- OpenVINO, for the YOLOv8 pose model (per the library index)
- Camera node that publishes images and camera parameters (model not stated)
- Gimbal pose as ROS coordinate transforms, with an IMU-based yaw reference
- For the full system: FaterYU's `rm_vision`, `rm_serial_driver` and `rm_gimbal_description`
- Docker, if using the image `ghcr.io/fateryu/rm_vision:latest`
- Optional: `foxglove-bridge` ROS package for visualization

## Build and run

1. Docker route: `docker pull ghcr.io/fateryu/rm_vision:latest`, then create a container with the README's `docker run` command. It uses `--privileged`, host networking and mounts `/dev`.
2. The README's runtime container starts `ros2 launch rm_vision_bringup vision_bringup.launch.py` and uses `--restart always`.
3. Source route: put the `main` branch of this repository in `ros_ws/src/`. For the full system, add the rm_vision, `rm_serial_driver` and `rm_gimbal_description` packages.
4. Build from the workspace: `colcon build --symlink-install`
5. Load the workspace: `source ./install/setup.zsh`
6. Start the full system: `ros2 launch rm_vision_bringup vision_bringup.launch.py`
7. Or start only this module: `ros2 launch rm_buff_bringup rm_buff_bringup.launch.py`
8. To visualize: `sudo apt install ros-$ROS_DISTRO-foxglove-bridge`, then `ros2 launch foxglove_bridge foxglove_bridge_launch.xml`

## Where things are

| Path | What is there |
|---|---|
| `docs/2024EnergyGain.md` | Long design document: 2024 power rune rules, coordinate frames and math |
| [`buff_detector/`](https://github.com/FaterYU/rm_buff/tree/main/buff_detector) | Detection node: finds blades in the camera image and solves their 3D position in the camera frame |
| [`buff_tracker/`](https://github.com/FaterYU/rm_buff/tree/main/buff_tracker) | Tracking node: moves detections to an inertial frame, tracks the rune and fits big rune speed |
| [`buff_interfaces/`](https://github.com/FaterYU/rm_buff/tree/main/buff_interfaces) | Message definitions shared by the two nodes, plus debug messages |
| [`rm_buff_bringup/`](https://github.com/FaterYU/rm_buff/tree/main/rm_buff_bringup) | Default parameter files and launch files for both nodes |
| `example/buff_calculate.c` | C example of the calculation done on the embedded controller |
| [`rm_buff/`](https://github.com/FaterYU/rm_buff/tree/main/rm_buff) | Listed at top level but not described in the README |
| [`README.md`](https://github.com/FaterYU/rm_buff/blob/main/README.md) | Docker commands, build steps and package overview, in Chinese |

## Good to know

- The tracker follows the whole rune, not single blades. The index describes an extended Kalman filter for tracking and Gauss-Newton fitting for speed.
- The task type selects small or big rune. Small rune state is output directly; for the big rune, the sequence of angular speeds is also fitted to get the parameters of the speed equation.
- The tracking frame is normally centered on the gimbal, with the X axis along the yaw heading at IMU power-on. Your robot must supply matching transforms.
- The tracker outputs rune state. The final calculation is shown as a C example for the embedded controller, so plan to port `example/buff_calculate.c` to your own firmware.
- It can run alongside the author's armor plate auto-aim package, FaterYU/rm_auto_aim. Serial communication uses FaterYU/rm_serial_driver.
- Model training material is on the separate `train` branch, not on `main`.
- The README gives no accuracy, frame rate or hit rate figures, and names no camera, computer or ROS 2 distribution.
- It was written for the 2024 rules and last changed on 2024-06-16. Check rune geometry, appearance and speed rules against the current season before use.
- MIT license: reuse and modification are allowed if the copyright and license notice are kept.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
