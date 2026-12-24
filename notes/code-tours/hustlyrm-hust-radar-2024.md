# Code tour: Hust-Radar-2024: camera and LiDAR radar station code, HUST Langya, season 2024

<!-- source: https://github.com/HUSTLYRM/Hust-Radar-2024 -->
<!-- section: vision/radar -->
<!-- about: HUST Langya's 2024 radar station code in Python: YOLO and ByteTrack detection, robot number voting, Livox Mid-70 positioning, and serial cues to teammates. -->

Python radar station program for a Linux PC with an NVIDIA GPU, ROS Noetic, a Hikrobot USB camera and a Livox Mid-70. It detects and identifies robots, locates them on the field and sends positions and cues over serial. The README reports use at a regional and the national finals.

[Repository](https://github.com/HUSTLYRM/Hust-Radar-2024) · LANGYA (Huazhong University of Science and Technology) · 2024 · license: not stated · commit `8e6a832` of 2026-11-27 · [README notes](../repos/hustlyrm-hust-radar-2024.md)

## How it runs

1. `main.py` loads `configs/main_config.yaml`, creates the video folder, then builds `Detector`, `Lidar`, `Converter`, `CarList` and `Messager`. `mode` picks `Video` (file) or `Capture` (camera).
2. `converter.camera_to_field_init(capture)` (`Lidar/Converter.py`) sets the field frame. Per the README, you click four known field points in the image and solvePnP gives the camera-to-field transform.
3. `main.py` starts the detector, LiDAR and messager threads. Per the README, `Lidar/Lidar.py` subscribes to `/livox/lidar`, keeps points from 1 to 40 m and queues up to 10 frames.
4. `Detector.detect_thread` in `detect/Detector.py` grabs frames. `track_infer` runs `stage_one.pt` with ByteTrack, giving boxes and track IDs.
5. `classify_infer` (`detect/Detector.py`) runs `stage_two.pt` (robot number and color) and `stage_three.pt` (gray, dead robots) on each cropped box, plus brightness checks.
6. `Detector.infer` adds `0.5 + conf * 0.5` per frame to a score per track and class, divides scores by 10 every `life_time` (90) frames, and sets the weaker of two tracks with the same label to `NULL`.
7. `main.py` skips `NULL` labels and friendly robots except the sentry. It moves the merged cloud to the camera frame and takes the points inside each box with `converter.get_points_in_box`.
8. `converter.filter` and `converter.cluster` (DBSCAN) give the target center, with `get_center_mid_distance` as fallback. `camera_to_field` converts it to field coordinates in meters. Called from `main.py`.
9. `carList.update_car_info` (`Car/Car.py`) stores results per robot. `main.py` passes enemies to `messager.update_enemy_car_infos`, and the nearest enemy in the friendly sentry's alert range (ID, distance, quadrant) to `update_sentinel_alert_info`.
10. `communication/Messager.py` runs the serial link. Per the README, the program cues the sentry and infantry and triggers double vulnerability. `send_double_threshold` (10) in `configs/main_config.yaml` sets how many frames the enemy hero must be seen first.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/HUSTLYRM/Hust-Radar-2024/blob/8e6a832e34984bdd3fd2b9944f2914a4d3974eb3/README.md) | Chinese README: hardware list, setup, three ways to run, folder layout and algorithm notes |
| [`main.py`](https://github.com/HUSTLYRM/Hust-Radar-2024/blob/8e6a832e34984bdd3fd2b9944f2914a4d3974eb3/main.py) | Entry point and main loop: fuses boxes with points, computes the sentry alert, draws debug output, shuts down threads |
| [`configs/main_config.yaml`](https://github.com/HUSTLYRM/Hust-Radar-2024/blob/8e6a832e34984bdd3fd2b9944f2914a4d3974eb3/configs/main_config.yaml) | Team color, debug flag, LiDAR topic and range, serial port, and the hero zones `area0` to `area4` for each color |
| [`configs/converter_config.yaml`](https://github.com/HUSTLYRM/Hust-Radar-2024/blob/8e6a832e34984bdd3fd2b9944f2914a4d3974eb3/configs/converter_config.yaml) | Camera intrinsics, LiDAR-to-camera `R` and `T`, DBSCAN and voxel settings, field reference points in mm |
| [`configs/detector_config.yaml`](https://github.com/HUSTLYRM/Hust-Radar-2024/blob/8e6a832e34984bdd3fd2b9944f2914a4d3974eb3/configs/detector_config.yaml) | Paths of the three weight files, class labels, confidence values, `life_time`, raw recording switch |
| [`configs/bin_cam_config.yaml`](https://github.com/HUSTLYRM/Hust-Radar-2024/blob/8e6a832e34984bdd3fd2b9944f2914a4d3974eb3/configs/bin_cam_config.yaml) | Camera serial numbers, image size, exposure, gain, gamma, white balance |
| [`configs/bytetrack.yaml`](https://github.com/HUSTLYRM/Hust-Radar-2024/blob/8e6a832e34984bdd3fd2b9944f2914a4d3974eb3/configs/bytetrack.yaml) | ByteTrack thresholds used by `Detector` |
| [`detect/Detector.py`](https://github.com/HUSTLYRM/Hust-Radar-2024/blob/8e6a832e34984bdd3fd2b9944f2914a4d3974eb3/detect/Detector.py) | `Detector` class: tracking, two classification stages, score voting, duplicate handling, detection thread |
| [`detect/Capture.py`](https://github.com/HUSTLYRM/Hust-Radar-2024/blob/8e6a832e34984bdd3fd2b9944f2914a4d3974eb3/detect/Capture.py) | `Capture` class: opens and configures the Hikrobot USB camera and returns BGR frames |
| [`detect/Video.py`](https://github.com/HUSTLYRM/Hust-Radar-2024/blob/8e6a832e34984bdd3fd2b9944f2914a4d3974eb3/detect/Video.py) | `Video` class: reads a video file through the same `get_frame()` call as `Capture` |
| [`Lidar/`](https://github.com/HUSTLYRM/Hust-Radar-2024/tree/8e6a832e34984bdd3fd2b9944f2914a4d3974eb3/Lidar) | `Lidar.py` (ROS point cloud input), `Converter.py` (projection, clustering, frame transforms), `PointCloud.py` (point queue). Python source not shown for this tour |
| [`Car/Car.py`](https://github.com/HUSTLYRM/Hust-Radar-2024/blob/8e6a832e34984bdd3fd2b9944f2914a4d3974eb3/Car/Car.py) | `CarList` and robot records: IDs, positions, validity lifetime. Source not shown for this tour |
| [`communication/`](https://github.com/HUSTLYRM/Hust-Radar-2024/tree/8e6a832e34984bdd3fd2b9944f2914a4d3974eb3/communication) | `Messager.py`, `Sender.py`, `Receiver.py` for the serial link, plus `Messager_test.py`. Source not shown for this tour |
| [`camera_locator/`](https://github.com/HUSTLYRM/Hust-Radar-2024/tree/8e6a832e34984bdd3fd2b9944f2914a4d3974eb3/camera_locator) | Tool for picking four field points by hand. `coord_solver.py` holds `CameraPoseSolver`, with its own hard-coded field points |
| [`stereo_camera/MvImport/`](https://github.com/HUSTLYRM/Hust-Radar-2024/tree/8e6a832e34984bdd3fd2b9944f2914a4d3974eb3/stereo_camera/MvImport) | Hikrobot Python SDK bindings that `Capture.py` imports. `camera/Python/` holds a second copy with vendor samples |
| [`ultralytics/`](https://github.com/HUSTLYRM/Hust-Radar-2024/tree/8e6a832e34984bdd3fd2b9944f2914a4d3974eb3/ultralytics) | Modified copy of the Ultralytics YOLO package with many extra backbones and modules. Skip it unless you train or change models |

## To run it on your robot

- `configs/bin_cam_config.yaml`: set `new_cam` to your camera serial number, then `Width`, `Height`, `ExposureTime` (25000.0) and `Gain` (22.0, below the camera's maximum). Turn off auto exposure in MVS first, or setting the exposure fails.
- `configs/converter_config.yaml`: replace `fx`, `fy`, `cx`, `cy`, distortion, and the LiDAR-to-camera `R` and `T` with your own calibration. Set `width` and `height` to your image size (now 4024x3036).
- `configs/converter_config.yaml`: check the four `field` points for `Red` and `Blue` (mm) against the current field drawings. They fix the camera-to-field transform.
- `configs/main_config.yaml`: set `my_color` to `"Red"` or `"Blue"` before each match, and set `lidar_topic_name` if your driver does not publish `/livox/lidar`.
- `configs/main_config.yaml`: set the serial `port` (`/dev/ttyUSB0`) and `bps` (115200). The README says a USB-to-TTL adapter must be plugged in even for the recorded demo.
- `configs/main_config.yaml`: redraw the `area` polygons (meters, red corner at 0,0, blue corner at 28,15) if the field changes. They mark the enemy hero's route for one season's map.
- `main.py`: set `mode` to `"camera"` for live use (default is `"video"`), set `video_path`, and change `save_video_folder_path`, which points to `/home/nvidia/...`.
- `configs/detector_config.yaml`: point the three `stage_*_path` entries at your weights. `labels` must match the stage two class order. `Detector.py` also hard-codes class numbers in `Gray2Blue`, `Gray2Red` and `gray2gray`.

## Worth reusing

- `detect/Detector.py`: tracking plus number voting. The README runs it alone with `detect_thread_test.py`. Needs the three weight files, a CUDA GPU, the local `ultralytics/` and any object with `get_frame()`.
- Score voting and duplicate removal in `Detector.infer`: a simple way to steady robot labels across frames. Needs only track IDs, class labels and confidences.
- `detect/Capture.py`: compact Hikrobot USB camera wrapper. Needs the MVS SDK, `stereo_camera/MvImport` and a YAML file like `bin_cam_config.yaml`.
- Box-to-point-cloud steps in `main.py` with `Lidar/Converter.py`: locate a detected robot in 3D. Needs Open3D, camera intrinsics and LiDAR-to-camera calibration.
- `CameraPoseSolver` in `camera_locator/coord_solver.py`: camera pose from four clicked points with `cv2.solvePnP`. Needs `global_variables.py` and new field points.

## Watch out

- `Detector.infer` unpacks boxes as `x,y,h,w` in its second loop, but the data is x, y, w, h. The boxes it returns have width and height swapped, and `main.py` uses them to select LiDAR points.
- `main.py` creates the `/home/nvidia/...` video folder even when `save_video` is `False`, so the README's advice to turn saving off does not avoid a permission error. Change the path.
- With `is_debug` off, `main.py` does not resize frames to 1920x1080, but the video writer expects that size. Saved video will likely be empty or broken.
- `weights/` is not in the file listing used for this tour, and the README's download step names only the video and rosbag. Confirm you can get `stage_one.pt`, `stage_two.pt` and `stage_three.pt`.
- `stage_one_conf` and `stage_three_conf` are read from the config but never passed to the models, so changing them does nothing. Only `stage_two_conf` (0.6) is used.
- `Capture.camera_init` matches only the last two characters of the serial number. With several Hikrobot cameras connected, it can open the wrong one.
- Camera and LiDAR are not time-synchronized in the code shown, and the README says there is no motion compensation. Up to 10 LiDAR frames are merged, so expect lag on fast robots.
- No license is stated for the repository, and files in `ultralytics/` carry AGPL-3.0 headers. Check the terms before you publish or reuse code.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
