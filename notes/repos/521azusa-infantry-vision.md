# infantry_vision: ROS 2 infantry auto-aim template, team not stated, 2027 season

<!-- source: https://github.com/521Azusa/infantry_vision -->
<!-- section: vision/auto-aim -->
<!-- about: ROS 2 Humble infantry auto-aim template with Hikvision camera driver, YOLO plus light-bar detection, EKF tracking, fire control and simulator bridge; power rune code is a placeholder. -->

ROS 2 Humble auto-aim template for an infantry robot: Hikvision camera driver, armor detection, EKF tracking, fire control and serial link. The author's team is not stated. The README covers setup, simulation and tuning. Power rune aiming is a placeholder, and you must train the YOLO model yourself.

[Repository](https://github.com/521Azusa/infantry_vision) · C++ · 2027 · license: not stated · last change 2026-12-21

## What you need

- ROS 2 Humble
- Hikvision MV-CS016-10UC camera (USB3, 1440x1080)
- MVL-MF0824M-5MPE lens, 8 mm fixed focus
- Hikvision MVS SDK in /opt/MVS
- OpenCV 4.5.4
- Eigen and Ceres (versions not stated)
- Main controller firmware that speaks the repository's serial protocol v1.0
- Your own YOLO model exported to ONNX (optional)
- rm_aim_sim simulator for simulation (stored outside this repository)

## Build and run

1. Build: `source /opt/ros/humble/setup.bash`, then `colcon build --symlink-install`, then `source install/setup.bash`.
2. With the camera running, calibrate it using `ros2 run camera_calibration cameracalibrator` (full command in README; 8x6 board, 25 mm squares, 20+ views). Replace the placeholder `src/mv_camera/config/camera_info.yaml`.
3. Set the camera mounting offset in `vision.launch.py` (`camera_offset_x/y/z/roll/pitch/yaw`, default 0.06/0/0.05/0/0/0).
4. Implement `docs/serial_protocol.md` on the main controller. In `serial.yaml` check `port` (/dev/ttyACM0), `baud` (115200), `flip_yaw`, `flip_pitch` and `timestamp_offset` (0.004 s).
5. Optional: train YOLO with the 10-class map in `src/armor_detector/config/models/README.md`, export ONNX and set `model_path` in `detector.yaml`. Without a model the classic light-bar detector runs.
6. Start on the robot: `ros2 launch infantry_bringup vision.launch.py`. Add `use_rviz:=true` for RViz.
7. Replay recorded images without hardware: `ros2 launch infantry_bringup no_hardware.launch.py use_sim_time:=true`.
8. Simulate: start rm_aim_sim with `./run.sh -- --remote`, then `ros2 launch infantry_bringup sim.launch.py`. To test only tracking and fire control, add `ideal_armors:=true use_detector:=false`.

## Where things are

| Path | What is there |
|---|---|
| `docs/architecture.md` | Workspace layout, package types and conventions |
| `docs/serial_protocol.md` | Serial protocol to hand to the embedded control group |
| `docs/simulation.md` | Full workflow with the rm_aim_sim simulator |
| `src/infantry_bringup/` | Launch files, static transforms, RViz setup and the main parameter files in config/ |
| `src/armor_detector/` | YOLO plus light-bar detection, classic fallback and IPPE PnP pose solving |
| `src/armor_tracker/` | 9-state EKF, tracking state machine and armor plate switching |
| `src/fire_control/` | Latency compensation, trajectory solver and firing strategy |
| `src/serial_driver/` | Serial link to the main controller and the odom to gimbal transform |
| `src/mv_camera/` | Hikvision camera driver and calibration file |
| `src/energy_buff/` | Power rune detection, simplified placeholder |
| `src/sim_bridge/` | Simulator bridge, with frame grabber and fake state source in tools/ |
| `src/infantry_interfaces/` | ROS message definitions shared by the packages |

## Good to know

- Detection: YOLO (ONNX through OpenCV DNN) finds the armor plate, then light-bar corners are refined to sub-pixel level for PnP. `use_yolo=false` forces the classic path. OpenVINO and TensorRT are only suggested extensions.
- Tracking estimates the target robot's center, velocity, heading, spin rate and armor radius. The radius starts at 0.26 m and is clamped to 0.12-0.40 m; the README says to adjust this to your chassis dimensions.
- Fire control has separate modes for translation (below 7 RPM), following (7-60 RPM) and spinning (60 RPM and above). In spinning mode it fires only when the armor phase error is under 0.02 rad.
- The trajectory solver ignores air drag. Default muzzle speed is 23 m/s until the main controller reports a measured value.
- The four latency defaults (0.02, 0.005, 0.015 and 0.01 s) are estimates. Measure them on your robot, because target lead depends on them. The README also has tuning tables by parameter and by symptom.
- Power rune code needs its core rewritten: the hit point is only an offset from the bright area, and depth is assumed to be 3.5 m instead of solved by PnP.
- PnP uses armor plates of 135x55 mm (small) and 225x55 mm (large). The README says to check these against the 2027 rules.
- The README gives no measured hit rate, detection accuracy or processing speed. It also does not name the onboard computer.
- No license is stated, so reuse terms are unclear. The repository is new: created 2026-12-09, last changed 2026-12-21, 0 stars.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
