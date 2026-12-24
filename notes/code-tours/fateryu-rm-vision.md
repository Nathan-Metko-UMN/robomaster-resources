# Code tour: rm_vision: ROS 2 launch and config for auto-aim and power rune, PIONEER, season 2024

<!-- source: https://github.com/FaterYU/rm_vision -->
<!-- section: vision/auto-aim -->
<!-- about: ROS 2 launch files, parameters and Docker setup that start PIONEER's 2024 armor plate auto-aim and power rune stack; the algorithms are in linked repositories. -->

Launch files, parameters and Docker setup that start a ROS 2 armor plate auto-aim and power rune stack on the onboard computer. The detectors, trackers, camera and serial drivers live in separate repositories linked in the README. The README leaves rune fire control and two tracker upgrades unchecked.

[Repository](https://github.com/FaterYU/rm_vision) · PIONEER (South China Normal University) · 2024 · license: MIT · commit `ac54f9d` of 2024-06-19 · [README notes](../repos/fateryu-rm-vision.md)

## How it runs

1. `rm_vision_bringup/launch/vision_bringup.launch.py` is the full start-up. It adds the package's `launch` folder to `sys.path` and imports shared nodes and settings from `common.py`.
2. `launch/common.py` loads `config/launch_params.yaml` (camera choice, camera offset, log levels) and passes the path of `config/node_params.yaml` to the nodes as their parameters.
3. `launch/common.py` runs `xacro` on `rm_gimbal.urdf.xacro` from `rm_gimbal_description` with the `odom2camera` offset. `robot_state_publisher` publishes the result at 1000 Hz.
4. `vision_bringup.launch.py` picks `hik_camera::HikCameraNode` or `mindvision_camera::MVCameraNode` from the `camera` setting (`hik` or `mv`) and names it `camera_node`.
5. The same file loads the camera, `rm_auto_aim::ArmorDetectorNode` and `rm_buff::BuffDetectorNode` into one process, `camera_detector_container`, with intra-process communication on.
6. After 1.5 s, `vision_bringup.launch.py` starts `rm_serial_driver_node`, the link to the embedded controller. `config/node_params.yaml` sets `/dev/ttyACM0` at 115200 baud.
7. After 2.0 s it starts `armor_tracker_node` and `buff_tracker_node`, both defined in `common.py`. Both use `odom` as `target_frame` and take their Kalman filter settings from `node_params.yaml`.
8. After 2.5 s it starts `rm_auto_record_node`, set in `node_params.yaml` to record `/image_raw/compressed`, `/camera_info` and `/detector/armors` with `uri` `/ros_ws/`.
9. If the camera container or the serial driver exits, `on_exit=Shutdown()` in `vision_bringup.launch.py` stops the whole launch. The trackers and the recorder have no such rule.
10. `launch/no_hardware.launch.py` is the alternative without devices: it starts `robot_state_publisher`, both detectors and both trackers, but no camera, serial driver or recorder.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/FaterYU/rm_vision/blob/ac54f9d39dba5ffce2a415dfb3d41508f9d742a5/README.md) | Feature checklist, links to the module repositories, Docker commands. The source build section says only TBD. |
| [`rm_vision_bringup/launch/vision_bringup.launch.py`](https://github.com/FaterYU/rm_vision/blob/ac54f9d39dba5ffce2a415dfb3d41508f9d742a5/rm_vision_bringup/launch/vision_bringup.launch.py) | Full launch: camera and detector container, then serial driver, trackers and recorder on timers. |
| [`rm_vision_bringup/launch/common.py`](https://github.com/FaterYU/rm_vision/blob/ac54f9d39dba5ffce2a415dfb3d41508f9d742a5/rm_vision_bringup/launch/common.py) | Shared definitions: settings loading, robot description, both tracker nodes, recorder node. |
| [`rm_vision_bringup/config/launch_params.yaml`](https://github.com/FaterYU/rm_vision/blob/ac54f9d39dba5ffce2a415dfb3d41508f9d742a5/rm_vision_bringup/config/launch_params.yaml) | Camera choice, camera position and rotation (`odom2camera`), log levels for detectors, trackers, serial driver and recorder. |
| [`rm_vision_bringup/config/node_params.yaml`](https://github.com/FaterYU/rm_vision/blob/ac54f9d39dba5ffce2a415dfb3d41508f9d742a5/rm_vision_bringup/config/node_params.yaml) | Parameters for the camera, serial driver, detectors, trackers and recorder. Most tuning happens here. |
| [`rm_vision_bringup/config/camera_info.yaml`](https://github.com/FaterYU/rm_vision/blob/ac54f9d39dba5ffce2a415dfb3d41508f9d742a5/rm_vision_bringup/config/camera_info.yaml) | Camera calibration for a 1440 x 1080 image: camera matrix, distortion, projection matrix. |
| [`rm_vision_bringup/launch/no_hardware.launch.py`](https://github.com/FaterYU/rm_vision/blob/ac54f9d39dba5ffce2a415dfb3d41508f9d742a5/rm_vision_bringup/launch/no_hardware.launch.py) | Launch without camera, serial driver or recorder. |
| [`Dockerfile`](https://github.com/FaterYU/rm_vision/blob/ac54f9d39dba5ffce2a415dfb3d41508f9d742a5/Dockerfile) | Image build file. Its content was not shown for this tour. |
| [`.github/workflows/ci.yml`](https://github.com/FaterYU/rm_vision/blob/ac54f9d39dba5ffce2a415dfb3d41508f9d742a5/.github/workflows/ci.yml) | Builds the Docker image and publishes it to GitHub's registry on every push to `main`. |
| [`rm_vision_bringup/package.xml`](https://github.com/FaterYU/rm_vision/blob/ac54f9d39dba5ffce2a415dfb3d41508f9d742a5/rm_vision_bringup/package.xml) | ROS package manifest. Its content was not shown for this tour. |
| [`rm_vision_bringup/CMakeLists.txt`](https://github.com/FaterYU/rm_vision/blob/ac54f9d39dba5ffce2a415dfb3d41508f9d742a5/rm_vision_bringup/CMakeLists.txt) | Package build file. Its content was not shown for this tour. |

## To run it on your robot

- `config/camera_info.yaml`: replace with your own calibration. The current values are for one 1440 x 1080 camera, with focal lengths of about 1807 px and 1806 px.
- `config/launch_params.yaml`: set `odom2camera` `xyz` (now 0.10 0.0 0.05) and `rpy` (now all 0) to your camera mounting. Keep the nested quotes, since the values go into a `xacro` command.
- `config/launch_params.yaml`: set `camera` to `hik` or `mv`. Any other camera needs a new `get_camera_node(...)` line and branch in `vision_bringup.launch.py`.
- `config/node_params.yaml`, `/serial_driver`: set `device_name` and `baud_rate`, and measure your own `timestamp_offset` (now 0.006). The packet format is in the separate `rm_serial_driver` repository.
- `config/node_params.yaml`, camera and detectors: retune `exposure_time` (3000), `gain` (12.0), armor `binary_thres` (78) and rune `bin_threshold` (95.0) together for your lens and lighting.
- `config/node_params.yaml`, `/armor_tracker`: retune the `ekf` noise values, `max_match_distance` (0.5), `max_match_yaw_diff` (0.8), `tracking_thres` (5) and `lost_time_thres` (1.0).
- `config/node_params.yaml`, `/buff_tracker`: check `robot_z_ground` (416.0), `blade_z_ground` (1603.0) and `distance` (6626.0) against your robot and field. The file gives no units; the sizes suggest mm.
- `config/node_params.yaml`, `/rm_auto_record`: change `uri` if you do not use the `/ros_ws` Docker path, and edit `topic_name` and `topic_type` as matching lists.

## Worth reusing

- `get_camera_detector_container` in `vision_bringup.launch.py`: pattern for running a camera and several detectors in one process. Needs `rclcpp_components` and nodes built as components.
- `launch/common.py`: one place for nodes shared by the real and no-hardware launches. Needs `xacro` and the `rm_gimbal_description` package.
- `TimerAction` start order in `vision_bringup.launch.py` (1.5 s, 2.0 s, 2.5 s): simple staggered start-up that depends only on ROS 2 launch.
- `/rm_auto_record` settings in `node_params.yaml`: a short topic list for collecting match data. Needs the separate `rm_auto_record` repository.
- `.github/workflows/ci.yml`: short workflow that publishes a Docker image on each push to `main`. Needs a `HUB_GITHUB_TOKEN` secret.

## Watch out

- No detection, tracking or serial code is in this repository. To change an algorithm, open the linked repositories such as `rm_auto_aim`, `rm_buff` and `rm_serial_driver`.
- A `camera` value other than `hik` or `mv` leaves `cam_detector` undefined, so `vision_bringup.launch.py` fails with a Python error. The README also strikes out the MindVision (`mv`) camera module.
- `/armor_detector` ships with `debug: true` and `detect_color: 0`. Check which color 0 means in `rm_auto_aim`, and whether anything changes it at run time.
- The rune detector is set to use `buff_quantized.xml`, but that model is not in this file tree. Look for it in the `rm_buff` repository.
- The README leaves rune fire control unchecked, along with rune tracker logic for the large power rune and better corner detection by the neural network.
- The recorder starts on every full launch, and no size or time limit is set in `node_params.yaml`. Check free disk space on the onboard computer.
- The README's Docker commands use `--privileged`, host networking and the `latest` image tag, so the container has wide access and the version is not pinned.
- `no_hardware.launch.py` starts no image source and no serial driver. You must supply images and camera info yourself, for example from a recording, plus any serial driver data the nodes need.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
