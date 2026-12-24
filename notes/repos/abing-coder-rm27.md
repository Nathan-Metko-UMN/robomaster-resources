# RM27: infantry auto-aim forked from sp_vision_25, Uprising (Zhuhai), season 2027

<!-- source: https://github.com/abing-coder/RM27 -->
<!-- section: vision/auto-aim -->
<!-- about: C++17 infantry auto-aim forked from Tongji's sp_vision_25, adding Damiao CAN and USB IMU support, chessboard calibration, revised fire control and an RViz2 view. -->

C++17 auto-aim for RoboMaster, forked from Tongji SuperPower's sp_vision_25 by team Uprising (Zhuhai College of Science and Technology). It adds Damiao CAN and USB IMU support, revised fire control, chessboard calibration and RViz2 tools. Changes center on the infantry entry `src/standard.cpp`; not all other entries are adapted.

[Repository](https://github.com/abing-coder/RM27) · C++ · Uprising (Zhuhai College of Science and Technology) · 2027 · license: MIT · last change 2026-12-22

## What you need

- Ubuntu 22.04, C++17, CMake 3.16.3 or newer; x86_64, or ARM64 with your own Damiao library
- OpenVINO (build files reference 2025.4.0 and 2024.6.0; use one version)
- Hikrobot or MindVision industrial camera with vendor SDK and driver
- Damiao USB IMU on a serial port such as `/dev/ttyACM0`
- Damiao DM-USB2FDCAN adapter, or a SocketCAN interface such as `can0`
- OpenCV, Eigen3, fmt, spdlog, yaml-cpp, nlohmann-json, libusb-1.0
- Ceres Solver (used by the power rune module, but the top-level build looks for it)
- Optional: ROS2 Humble and RViz2 for 3D display; `sp_msgs` for sentry navigation targets
- Chessboard target for the new calibration tool

## Build and run

1. Install the apt packages listed in the README, OpenVINO and the camera SDKs. Then `git clone --branch linux https://github.com/abing-coder/RM27.git`.
2. Set `OpenVINO_DIR` to your install's `runtime/cmake` in `CMakeLists.txt`, `tasks/auto_aim/CMakeLists.txt` and `tasks/auto_buff/CMakeLists.txt`, and source its `setupvars.sh`.
3. Build from the repository root: `cmake -S . -B build -DVIDEO_ONLY=OFF`, then `cmake --build build -j"$(nproc)"`. `-DVIDEO_ONLY=ON` skips only the Damiao CAN SDK.
4. Test without hardware: `./build/auto_aim_test assets/demo/demo -c=configs/demo.yaml`. The first argument is a path prefix with no extension; press `q` to quit.
5. Check devices: `./build/dm_test /dev/ttyACM0` for the IMU. After creating `configs/local.yaml` (step 7), `./build/camera_test -c=configs/local.yaml -d` for the camera.
6. Edit `calib_chessboard/config.yaml`. Run `./calib_chessboard/run.sh intra` (move the board), then `./calib_chessboard/run.sh hand` (board fixed, turn the gimbal).
7. `cp configs/demo.yaml configs/local.yaml`. Copy in the four calibration results, then set camera, `enemy_color`, `R_gimbal2imubody`, `dm_imu_port`, `can_interface` and `send_canid`. `can_disabled: true` turns CAN off.
8. Run `./build/standard configs/local.yaml -d`. For RViz2: source ROS2, rerun `cmake -S . -B build`, build targets `rviz_bridge standard`, then run `./scripts/run_rviz.sh configs/local.yaml`.

## Where things are

| Path | What is there |
|---|---|
| `src/standard.cpp` | Main infantry program, where most of the team's changes are |
| `configs/demo.yaml` | Example robot configuration with the new fields; copy this one |
| `io/cboard.cpp` | CAN link to the embedded controller, including the 8-byte command |
| `io/damiao_can.cpp` | DM-USB2FDCAN backend; the shared interface is in `io/can_backend.hpp` |
| `io/dm_imu/` | Damiao USB IMU driver |
| `tasks/auto_aim/` | Armor plate detection, pose solving, EKF tracking, aiming, fire control and MPC planner |
| `tasks/auto_buff/` | Power rune module kept from upstream |
| [`calib_chessboard/`](https://github.com/abing-coder/RM27/tree/main/calib_chessboard) | New chessboard tool for camera intrinsics and hand-eye calibration, with sample data |
| `src/rviz_bridge.cpp` | UDP JSON to ROS2 markers and TF bridge; launch script is in `scripts/` |
| [`assets/`](https://github.com/abing-coder/RM27/tree/main/assets) | Model files and the demo video with its pose file |
| [`tests/`](https://github.com/abing-coder/RM27/tree/main/tests) | Standalone test and debug programs; many need hardware, a display or recordings |
| `docs/handeye_guide.md` | Guide for the original circle-grid calibration in `calibration/` |

## Good to know

- The CAN command differs from upstream: four big-endian 16-bit fields for yaw difference, pitch difference, control and shoot. Angles are degrees x 10; right and up are positive. Embedded control code must match.
- No hit rate, time-to-kill or frame rate comparison is published. The README says upstream's competition results do not apply to this version.
- Other robot types, MPC and power rune entries need separate checks. Several keep their own serial and angle conventions, and MPC and power rune do not use the new muzzle position model.
- `aim_mode: absolute` uses world-frame prediction and trajectory; `delta` uses the predicted image point for yaw. Both send angle differences. A nonzero `t_barrel2gimbal` requires `absolute`, or startup fails.
- Calibration, angle offsets and IMU mounting values in `configs/demo.yaml` belong to an existing robot. The calibration tool does not write results into the robot configuration.
- `small_gyro_fire_yaw_thresh`, `fire_window_yaw_thresh_deg` and `fire_window_pitch_thresh_deg` are read but do not affect the firing decision.
- The bundled Damiao CAN library is x86_64 only. ARM64 needs `io/damiao/lib/linux_arm64/libdm_device.so`. macOS supports video debugging only, with no industrial camera or CAN.
- The demo video came from upstream's hardware. With `camera_name: video`, use `configs/demo_video_calibration.yaml`; mixing in another robot's calibration gives false roll and wrong reprojection.
- Project code is MIT and the copyright notice must be kept. Vendor SDKs, models and other third-party assets have their own terms. TinyMPC and the serial library come through upstream.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
