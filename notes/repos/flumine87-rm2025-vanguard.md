# RM2025_VANGUARD: ROS 2 vision and fire control workspace, Vanguard (SCNU), 2025

<!-- source: https://github.com/FLumine87/RM2025_VANGUARD -->
<!-- section: vision/auto-aim -->
<!-- about: ROS 2 Humble workspace from VANGUARD (South China Normal University, Foshan Campus), 2025 season, with auto-aim, power rune detection, fire control, serial and Hikvision camera packages. -->

ROS 2 Humble vision workspace for the 2025 season by team Vanguard of South China Normal University. It holds packages for auto-aim, power rune detection, fire control, serial link and a Hikvision camera. The README does not say which robot it targets and gives no test results.

[Repository](https://github.com/FLumine87/RM2025_VANGUARD) · C · VANGUARD (South China Normal University, Foshan Campus) · 2025 · license: MIT (stated in README) · last change 2026-05-18

## What you need

- ROS 2 Humble
- OpenCV 4.5+
- CMake 3.16+
- C++17 compiler
- Hikvision camera (model not stated)
- Serial link to an embedded controller (board and protocol not stated)

## Build and run

1. Clone the repository, then pick a version: `git checkout release/v1.0` (2025 season base), `git checkout release/v2.0` (new fire control system) or `git checkout develop` (unstable).
2. Build: `cd ros_ws`, then `colcon build --symlink-install`.
3. Load the workspace: `source install/setup.bash`.
4. Start: launch commands appear only in a hidden README comment, so check the files exist: `ros2 launch rm_vision vision.launch.py`, `ros2 launch rm_fire_control fire_control.launch.py`, `ros2 launch rm_auto_aim auto_aim.launch.py`.

## Where things are

| Path | What is there |
|---|---|
| `ros_ws/src/rm_auto_aim/` | Auto-aim module |
| `ros_ws/src/rm_buff/` | Power rune detection |
| `ros_ws/src/rm_fire_control/` | Fire control system; v2.0 is the branch with the new version |
| `ros_ws/src/rm_gimbal_description/` | Gimbal description package |
| `ros_ws/src/rm_serial_driver/` | Serial port driver |
| `ros_ws/src/rm_vision/` | Vision processing; the hidden README commands start `vision.launch.py` from here |
| `ros_ws/src/ros2_hik_camera/` | Hikvision camera driver |

## Good to know

- The folder map comes from the README's own diagram. The file list seen for this note shows only `README.md` and `ros_ws/` at the top level, so package contents were not checked.
- The README marks v1.0 and v2.0 as stable, permanently archived branches. `develop` is the unstable branch for new work.
- License is unclear: the README says MIT and points to a LICENSE file, but no such file is in the top-level list and GitHub reports no license. Ask the team before reusing code.
- The README also lists a `docs/` folder, but it is not in the top-level file list.
- Not documented: camera setup and calibration, serial protocol, parameter tuning, onboard computer model, and how to install dependencies.
- No accuracy, frame rate, latency or hit rate figures are given.
- Open to-do items: closed-loop trajectory control, PnP optimization with fewer degrees of freedom (possibly per robot type), an extended Kalman filter in spherical coordinates, and a vision UI showing trajectory correction and predictions for all armor plates.
- The development log is an empty placeholder, so the README does not explain what changed in the v2.0 fire control beyond calling it new.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
