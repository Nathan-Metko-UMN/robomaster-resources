# PnX Dart Vision: guide light detection with Livox range fusion, HKUST Guangzhou (ROS 2)

<!-- source: https://github.com/PnX-HKUSTGZ/rmvision_dart -->
<!-- section: vision/dart-drone-vision -->
<!-- about: ROS 2 dart vision from PnX (HKUST Guangzhou) that finds the green guide light with two cameras, adds Livox range, and sends angle and distance over serial. -->

ROS 2 vision stack for the dart system of team PnX, HKUST (Guangzhou). Two cameras find the green guide light on the base or outpost, a Livox lidar adds range, and angle and distance go to the embedded controller over serial. It covers launch, match recording and replay; no accuracy results are given.

[Repository](https://github.com/PnX-HKUSTGZ/rmvision_dart) · C++ · PnX (Hong Kong University of Science and Technology, Guangzhou) · license: MIT · last change 2026-10-12 · **[Code tour](../code-tours/pnx-hkustgz-rmvision-dart.md)**

## What you need

- ROS 2 Humble (the export steps source `/opt/ros/humble`)
- Two cameras, one for base and one for outpost (model not stated in the README)
- Livox lidar publishing `/livox/lidar` (model not stated)
- Onboard computer running Linux (model not stated)
- Serial link to the embedded controller; `/dev/ttyACM0` and `/dev/ttyUSB0` are the ports named
- Optional barcode scanner for dart ID and offset
- `rosdep` and `colcon`
- Disk space for recordings: default cap 80 GB

## Build and run

1. Clone with submodules: `git clone --recursive https://github.com/PnX-HKUSTGZ/rmvision_dart.git`, then `cd rmvision_dart`.
2. Install dependencies: `rosdep install --from-paths src --ignore-src -r -y`.
3. Build: `colcon build --symlink-install --packages-up-to rm_vision_bringup`, then `source install/setup.bash`.
4. Set camera serial numbers, calibration files, detection radius and camera-to-Livox extrinsics in `src/rm_vision_bringup/config/launch_params.yaml`.
5. Set thresholds, `pnp_circle_radius_mm`, `valid_range_min`, `valid_range_max` and `dart_input_mode` in `src/rm_vision_bringup/config/node_params.yaml`. Keep `debug=false` in matches to avoid detection delay.
6. Test without hardware, using a video file or offline data: `ros2 launch rm_vision_bringup no_hardware.launch.py`.
7. On the robot, open the serial ports (`sudo chmod 777 /dev/ttyACM0`, same for `/dev/ttyUSB0`), then run `./dart.sh`. For vision without recording: `ros2 launch rm_vision_bringup vision_bringup.launch.py`.
8. After a match, export videos and logs with `./RECORD/extract_all_bags.sh`, or one recording with `python3 RECORD/extract_bag.py <bag_dir>`.

## Where things are

| Path | What is there |
|---|---|
| `src/rm_vision_bringup/config/launch_params.yaml` | Camera serials, extrinsics, detection radii, recorder switch and mode, Livox settings |
| `src/rm_vision_bringup/config/node_params.yaml` | Detection, fusion, filter, barcode scanner and debug parameters |
| `src/rm_vision_bringup/launch/vision_bringup.launch.py` | Main launch file for the real robot |
| `src/auto_aim/light_detector/` | Green light detection, PnP, angle filter, debug images |
| `src/rm_livox_fusion/` | Point cloud accumulation, point selection and range fusion |
| `src/rm_serial_driver/include/packet.hpp` | Layout of the serial packet sent to the embedded controller |
| `src/auto_aim/auto_aim_interfaces/msg/Send.msg` | Main output message from vision to serial |
| `src/video_reader/` | Video playback for runs without hardware |
| `RECORD/selective_rosbag_recorder.py` | Current recorder, writes only selected topics |
| `RECORD/extract_bag.py` | Exports raw, annotated and point cloud videos plus logs from a recording |
| `RECORD/clean_space.sh` | Recording folder, size limit and oldest-first deletion |
| [`dart.sh`](https://github.com/PnX-HKUSTGZ/rmvision_dart/blob/main/dart.sh) | Match entry point: starts vision and, if enabled, background recording |

## Good to know

- Detection is rule-based, not a neural network: HSV green range, a 2G-R-B green dominance test, morphology and circle checks, then PnP and a first-order Kalman filter on angle.
- Range is the median of selected Livox points with MAD outlier rejection. Points come from the projected light circle, or from a yaw window around the pixel angle if there is no image region.
- Serial output has distance, pixel angle, fused angle, longitudinal and lateral distance, and a stability flag. The controller sends back target ID (0 outpost, 1 base), dart ID, offset and match state.
- Long-range results depend heavily on camera-to-Livox extrinsic calibration. The authors advise limiting the valid range and turning off `fallback_to_pnp` so false PnP distances are not sent.
- `pnp_circle_radius_mm` must match the real radius of the lit circle, or PnP distance will be biased.
- Known gap: `dart_id_change_flag` is a fixed value, so the controller cannot use it to detect a dart change.
- Barcode mode stores offsets for 4 darts scanned in order before the match, in the format `D{id},O{deg}`. A fifth scan starts overwriting from slot 1.
- Recordings default to a folder under `/home/pnx`, and the oldest are deleted above 80 GB. Check the paths in `dart.sh`, `dart.service` and `RECORD/` before use. Power loss can corrupt the file being written.
- MIT license. The README gives no hit rate, range accuracy, latency figures, camera or lidar models, or calibration procedure. The contents of `docs/` and `docx/` were not reviewed.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
