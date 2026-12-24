# Code tour: PnX (HKUST Guangzhou) dart vision: guide light detection with Livox range fusion

<!-- source: https://github.com/PnX-HKUSTGZ/rmvision_dart -->
<!-- section: vision/dart-drone-vision -->
<!-- about: ROS 2 dart vision that finds the green guide light with two cameras, refines range with a Livox lidar, and sends distance and angle to the embedded controller over serial. -->

ROS 2 C++ stack for the onboard computer of a dart launcher. Two Hikvision cameras find the green guide light on the base or outpost, a Livox lidar refines the range, and the result goes to the embedded controller over serial. It looks complete and used on real hardware, with match recording tools.

[Repository](https://github.com/PnX-HKUSTGZ/rmvision_dart) · PnX (Hong Kong University of Science and Technology, Guangzhou) · license: MIT · commit `e54c4ae` of 2026-07-22 · [README notes](../repos/pnx-hkustgz-rmvision-dart.md)

## How it runs

1. Start: `dart.sh` starts the vision launch and, if enabled, the recorder (per README). `vision_bringup.launch.py` reads `launch_params.yaml` and `node_params.yaml`, publishes static transforms, and starts nodes in stages over about 2.2 s.
2. Input: `RMSerialDriver::receiveData()` in `rm_serial_driver.cpp` parses the 9-byte `ReceivePacket` (header 0x5A) and publishes `target_id` (0 outpost, 1 base), `current_dart_id` and `offset`.
3. Images: a `hik_camera` node and a `LightDetectorNode` share one container per role, `base` and `outpost`. In dual mode `enable_target_gate` makes the camera that is not the current target skip detection (`vision_bringup.launch.py`).
4. Detection: `Detector::binary()` in `detector.cpp` builds a green mask from HSV and 2G-R-B, then filters by radius, circularity, aspect and fill. `find_lights()` fits circles by least squares and keeps the single best one.
5. Pose: `pnp_solver.cpp` estimates distance from the light radius (30 mm) and computes the horizontal angle in degrees. `detector_node.cpp` applies a Kalman filter and the dart's angle offset (per README), and publishes `Send_pnp`.
6. Point cloud: `CloudAccumulatorNode` in `rm_livox_fusion_node.cpp` moves `/livox/lidar` into `odom`, keeps 2 to 40 m, applies a 0.03 m voxel filter, and publishes a 3 s sliding window on `/livox/accum_points` at up to 10 Hz.
7. Fusion: `RangeFusionNode` in `range_fusion_node.cpp` takes a median range from lidar points around the light, smooths it, falls back to PnP distance if needed, and publishes `Send_fused`. With no light, it checks raw lidar points for the door state.
8. Selection: `send_mux_node.cpp` forwards the base or outpost `Send_fused` to `/Send` according to `/target_id`. If the selected source is older than 0.2 s it sends a no-target message.
9. Output: `RMSerialDriver::sendData()` in `rm_serial_driver.cpp` packs `/Send` into the 22-byte `SendPacket` (header 0xA5, CRC16), writes it to the port, and publishes the total delay in ms on `/latency`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/PnX-HKUSTGZ/rmvision_dart/blob/e54c4aee0d7ec41e0f6ada57472acabb1f4cac08/README.md) | Chinese overview: node chain, topics, parameters, run commands, recording |
| [`src/rm_vision_bringup/config/launch_params.yaml`](https://github.com/PnX-HKUSTGZ/rmvision_dart/blob/e54c4aee0d7ec41e0f6ada57472acabb1f4cac08/src/rm_vision_bringup/config/launch_params.yaml) | Camera serial numbers, camera-to-lidar transforms, radius limits in pixels, camera mode, recorder switch |
| [`src/rm_vision_bringup/config/node_params.yaml`](https://github.com/PnX-HKUSTGZ/rmvision_dart/blob/e54c4aee0d7ec41e0f6ada57472acabb1f4cac08/src/rm_vision_bringup/config/node_params.yaml) | Settings for every node: exposure, serial ports, detection, accumulation, fusion, door check, mux |
| [`src/rm_vision_bringup/launch/vision_bringup.launch.py`](https://github.com/PnX-HKUSTGZ/rmvision_dart/blob/e54c4aee0d7ec41e0f6ada57472acabb1f4cac08/src/rm_vision_bringup/launch/vision_bringup.launch.py) | Main launch for real hardware; overrides many node parameters per camera role |
| [`src/rm_vision_bringup/launch/common.py`](https://github.com/PnX-HKUSTGZ/rmvision_dart/blob/e54c4aee0d7ec41e0f6ada57472acabb1f4cac08/src/rm_vision_bringup/launch/common.py) | Shared launch code: loads the YAML files, fixed `odom` to `gimbal_link` transform, barcode switch |
| [`src/auto_aim/auto_aim_interfaces/msg/`](https://github.com/PnX-HKUSTGZ/rmvision_dart/tree/e54c4aee0d7ec41e0f6ada57472acabb1f4cac08/src/auto_aim/auto_aim_interfaces/msg) | Message definitions: `Send`, `DartProfile`, `SerialLogger`, `Light` and debug types |
| [`src/auto_aim/light_detector/src/detector.cpp`](https://github.com/PnX-HKUSTGZ/rmvision_dart/blob/e54c4aee0d7ec41e0f6ada57472acabb1f4cac08/src/auto_aim/light_detector/src/detector.cpp) | Image processing: green mask, contour filters, circle fit, brightness check |
| [`src/auto_aim/light_detector/src/detector_node.cpp`](https://github.com/PnX-HKUSTGZ/rmvision_dart/blob/e54c4aee0d7ec41e0f6ada57472acabb1f4cac08/src/auto_aim/light_detector/src/detector_node.cpp) | ROS node around the detector: parameters, dart offset, barcode slots, debug images |
| [`src/auto_aim/light_detector/src/pnp_solver.cpp`](https://github.com/PnX-HKUSTGZ/rmvision_dart/blob/e54c4aee0d7ec41e0f6ada57472acabb1f4cac08/src/auto_aim/light_detector/src/pnp_solver.cpp) | PnP distance and horizontal angle from the fitted circle |
| [`src/rm_livox_fusion/src/rm_livox_fusion_node.cpp`](https://github.com/PnX-HKUSTGZ/rmvision_dart/blob/e54c4aee0d7ec41e0f6ada57472acabb1f4cac08/src/rm_livox_fusion/src/rm_livox_fusion_node.cpp) | `CloudAccumulatorNode`, despite the file name |
| [`src/rm_livox_fusion/src/range_fusion_node.cpp`](https://github.com/PnX-HKUSTGZ/rmvision_dart/blob/e54c4aee0d7ec41e0f6ada57472acabb1f4cac08/src/rm_livox_fusion/src/range_fusion_node.cpp) | `RangeFusionNode`: lidar range, PnP fallback, range filter, door state |
| [`src/rm_livox_fusion/src/send_mux_node.cpp`](https://github.com/PnX-HKUSTGZ/rmvision_dart/blob/e54c4aee0d7ec41e0f6ada57472acabb1f4cac08/src/rm_livox_fusion/src/send_mux_node.cpp) | `SendMuxNode`: chooses base or outpost output |
| [`src/rm_serial_driver/include/packet.hpp`](https://github.com/PnX-HKUSTGZ/rmvision_dart/blob/e54c4aee0d7ec41e0f6ada57472acabb1f4cac08/src/rm_serial_driver/include/packet.hpp) | Byte layout of `ReceivePacket`, `SendPacket` and `LoggerPacket`, with size checks |
| [`src/rm_serial_driver/src/rm_serial_driver.cpp`](https://github.com/PnX-HKUSTGZ/rmvision_dart/blob/e54c4aee0d7ec41e0f6ada57472acabb1f4cac08/src/rm_serial_driver/src/rm_serial_driver.cpp) | Serial receive thread, packet sending, delay measurement, port reopening |
| [`src/rm_serial_driver/src/barcode_scanner.cpp`](https://github.com/PnX-HKUSTGZ/rmvision_dart/blob/e54c4aee0d7ec41e0f6ada57472acabb1f4cac08/src/rm_serial_driver/src/barcode_scanner.cpp) | Optional barcode scanner input for dart ID and angle offset |
| [`RECORD/`](https://github.com/PnX-HKUSTGZ/rmvision_dart/tree/e54c4aee0d7ec41e0f6ada57472acabb1f4cac08/RECORD) | Rosbag recorder (`selective_rosbag_recorder.py`), video export (`extract_bag.py`) and disk cleanup script |

## To run it on your robot

- Cameras: replace both `serial_number` values (`00DA1923275`, `00DA1923282`) under `cameras` in `launch_params.yaml`. Set `camera_start_mode` to `base` or `outpost` if you have one camera.
- Calibration: replace `camera_info_base.yaml` (a copy of the generic 35 mm file) and `camera_info_outpost.yaml`, both 1440x1080. Edit each `cameras` entry for a new lens; `active_lens_profile` has no effect while those entries are complete.
- Transforms: measure `camera_to_livox` for each camera and `odom2camera` in `launch_params.yaml`. The `odom` to `gimbal_link` offset (0.12, 0.06, 0.04 m) is typed separately in `common.py` and `RECORD/extract_bag.py`.
- Lidar: put your unit's `broadcast_code` in `livox_lidar_config.json` in place of `3GGDL4M0017P701`. The second entry there is disabled.
- Serial: set `device_name` (`/dev/ttyACM0`, scanner `/dev/ttyUSB0`) and `baud_rate` (115200) in `node_params.yaml`. Your embedded controller must match the packed structs and CRC16 in `packet.hpp` and `crc.cpp`.
- Detection: tune `cameras.<role>.radius` (base 4 to 20 px, outpost 10 to 30 px) in `launch_params.yaml`, and `exposure_time`, `gain`, `binary_threshold` and `pnp_circle_radius_mm` in `node_params.yaml`.
- Range: set `valid_range_min` and `valid_range_max` (5 to 30 m), `pnp_range_gate` (3.5 m) and the `pnp_fallback_lidar_min` / `max` band (24 to 26 m) in `node_params.yaml` for your target distances.
- Door check: set the `door_*` values in `node_params.yaml` for your launcher: opening 0.3 x 0.3 m, center offsets, 1.0 m open threshold, and lidar axes. Turn it off with `door_state_enable: false`.

## Worth reusing

- `detector.cpp` / `detector.hpp`: green light detector with circle fit. Needs OpenCV, plus `rclcpp` and the `DebugLights` message, which are easy to remove.
- `rm_livox_fusion_node.cpp`: sliding-window point cloud accumulator with range and voxel filters. Needs ROS 2, PCL and tf2, and no team messages.
- `packet_parser.hpp` with `crc.cpp`: serial stream parser that resynchronizes after a CRC error. Plain C++; change the headers and structs in `packet.hpp`.
- `selective_rosbag_recorder.py`: records only the active camera and limits the point cloud rate. Needs `rosbag2_py` and this repository's `Send` and `SerialLogger` messages.
- `barcode_scanner.cpp`: reads lines such as `D3,O-1.5` from a serial scanner and checks ID and offset limits. Needs the ROS 2 `serial_driver` package and `DartProfile`.
- `kalman_filter.hpp`: header-only one-state Kalman filter with adjustable noise values. No dependencies.

## Watch out

- `sendData()` puts `pixel_angle` in the packet's `angle` field. The fused lidar angle is only logged, although the README lists both angles as sent.
- `dart_id_change_flag` is always sent as 1. The driver tracks dart ID changes in `dart_id_changed_pending_`, but `sendData()` never reads it.
- Per the config comments, a lidar range outside 24 to 26 m is replaced by the PnP distance and still counts as success. The README advises turning wrong PnP fallback off, but `fallback_to_pnp` is true.
- `no_hardware.launch.py` still starts the serial driver. If the port cannot open, the node throws and `on_exit=Shutdown()` stops the whole launch. This launch also starts no lidar or fusion nodes.
- `src/hik-driver`, `livox_ros2_driver`, `rm_gimbal_description`, `topic_recorder` and `video_reader` have no files in the listing. Clone with `--recursive` and check that each one downloads.
- The README says the serial link receives `competition_mode`, but `ReceivePacket` has no such field. `timestamp_offset` is read by the serial driver but not used in its source.
- Recording is off by default (`enable_rosbag_recorder: false`), and the README uses fixed `/home/pnx/...` paths. The main launch passes only the frame and config file to the Livox driver, not the other `livox` values.
- The index lists the repository as MIT, but the `rm_serial_driver` source files have Apache-2.0 headers. Parts of `detector_node.cpp`, `range_fusion_node.cpp` and `extract_bag.py` were cut from the text read for this tour.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
