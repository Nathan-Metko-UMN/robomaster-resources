# RM_BUFF_V2: ROS 2 power rune tracker with a shared armor/rune serial bridge (2026)

<!-- source: https://github.com/thekfjie/RM_BUFF_V2 -->
<!-- section: vision/energy-rune -->
<!-- about: ROS 2 Humble power rune detector and predictor for infantry, with one serial bridge that switches live between armor and rune targets; trajectory and fire control are unfinished. -->

Detects, tracks and predicts small and big power runes, and sends gimbal angles to an infantry robot over the same serial link as its armor auto-aim. Published by GitHub user thekfjie; team not stated. Muzzle offset, gravity trajectory and fire permission are unfinished.

[Repository](https://github.com/thekfjie/RM_BUFF_V2) · C++ · 2026 · license: MIT · last change 2026-09-23

## What you need

- Ubuntu 22.04 with ROS 2 Humble (recommended)
- C++17 toolchain, colcon, rosdep
- OpenCV
- ONNX Runtime C/C++ CPU SDK, located through `ONNXRUNTIME_DIR`
- ROS packages `serial_driver`, `std_srvs`, `visualization_msgs`
- `auto_aim_interfaces` message package from your armor auto-aim project (not included)
- Camera with ROS driver, intrinsic calibration and a measured `gimbal_link` to `camera_optical_frame` transform
- Infantry main controller running the matching patched firmware, built with Keil
- Serial link: `/dev/ttyACM0` at 115200 8N1 by default, USART1 on the robot side

## Build and run

1. Put `rm_buff_tracker` (this repository) and `auto_aim_interfaces` in `~/rm_ws/src`, source ROS 2 Humble, then run `rosdep install --from-paths src --ignore-src --rosdistro humble -r -y`.
2. Build: `colcon build --packages-up-to rm_buff_tracker --cmake-args -DCMAKE_BUILD_TYPE=Release -DONNXRUNTIME_DIR="$ONNXRUNTIME_DIR"`, then `source install/setup.bash`.
3. Run `ros2 pkg executables rm_buff_tracker`. Expect `buff_detector_node`, `buff_tracker_node` and `buff_serial_bridge`. A missing bridge points to a missing dependency.
4. Review and apply the patch in `integration/infantry/` to the An-OrangeMan/2026-RoboMaster-Infantry firmware. It has two Keil projects with separate sources, so check which one you flash.
5. Copy `buff_serial_bridge.yaml` and `buff_spatial_channel.yaml` from `config/lab/` to `config/match/` as `buff_serial_local.yaml` and `buff_spatial_local.yaml`. Set color, rune type, PnP points and serial device.
6. Start the camera, stop the old `rm_serial_driver`, then run `ros2 launch rm_buff_tracker buff_serial_bridge.launch.py params_file:=<serial yaml>`. By default it reads feedback, publishes `odom` to `gimbal_link`, and sends nothing.
7. Run `ros2 launch rm_buff_tracker buff_spatial_channel.launch.py params_file:=<spatial yaml> image_topic:=/camera/image_raw camera_info_topic:=/camera_info target_frame:=odom`.
8. With no projectiles and limited gimbal travel, check directions and remote takeover. Then set `enable_output: true` and restart the bridge. Switch with `ros2 param set /buff_serial_bridge active_mode buff` (or `armor`).

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/thekfjie/RM_BUFF_V2/blob/main/README.md) | Overview, bring-up order, launch commands (Chinese) |
| `docs/DEPLOYMENT_UBUNTU22_HUMBLE.md` | Full environment setup, CPU architecture notes and deployment commands |
| `docs/BUFF_INFANTRY_SERIAL.md` | Serial protocol, 48-byte 0xA6 layout, firmware patch steps, takeover conditions |
| `docs/VISUAL_INTERFACE.md` | Vision messages, coordinate frames, prediction horizon, parameters |
| `integration/infantry/` | Firmware patch that adds the guarded rune aim command |
| [`config/`](https://github.com/thekfjie/RM_BUFF_V2/tree/main/config) | Settings and their README; copy the examples in `config/lab/` before editing |
| [`models/`](https://github.com/thekfjie/RM_BUFF_V2/tree/main/models) | `best.onnx` detection model and a README on the weights |
| [`src/`](https://github.com/thekfjie/RM_BUFF_V2/tree/main/src) | Source code; the README names detector, tracker and serial bridge nodes |
| [`launch/`](https://github.com/thekfjie/RM_BUFF_V2/tree/main/launch) | Launch files for the serial bridge and the spatial channel |
| [`msg/`](https://github.com/thekfjie/RM_BUFF_V2/tree/main/msg) | ROS message definitions |
| [`tests/`](https://github.com/thekfjie/RM_BUFF_V2/tree/main/tests) | Test guide, including image and video scripts |
| [`CMakePresets.json`](https://github.com/thekfjie/RM_BUFF_V2/blob/main/CMakePresets.json) | Visual Studio 2022 presets for offline Windows work; edit paths for your PC |

## Good to know

- Default settings never produce a valid rune command: `enable_pnp: false` in the spatial config, `require_pnp: true` and `enable_output: false` in the bridge. The fixed 7.0 `target_distance` is only an example.
- To get real depth, measure the four fan-blade plane points that match this 5-keypoint model and verify intrinsics, distortion and extrinsics. Sizes or point order from other teams' 9-keypoint models do not apply.
- The bridge must be the only node that opens the vision serial port. Armor mode sends `0xA5` target state and the firmware extrapolates; rune mode sends `0xA6` absolute angles already predicted on the onboard computer.
- `active_mode` (`armor`/`buff`) switches live without a restart. The rune type (`small`/`big`) is a separate detector setting and needs a detector restart.
- Big rune prediction fits timestamped speed samples with a fixed angular-frequency search. Small rune prediction uses a phase Kalman filter.
- It never sends a fire command, and the remote control decides whether vision may take over the gimbal. The bridge rejects stale frames, stale feedback and targets outside the angle limits.
- The README gives no hit rate, frame rate or latency results. It says the Linux build, communication, on-robot tracking and hits must each be verified, and that prediction time needs measured muzzle speed and delays.
- For another robot, change the serial protocol or firmware patch, camera transform, topic names and `auto_aim_interfaces`. The supplied patch targets one specific infantry firmware.
- Source is MIT licensed; see `models/README.md` for the weights. The project is based on DH13768095744/RM_Buff_Tracker_GUT. On Windows it falls back to OpenCV DNN if ONNX Runtime is missing.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
