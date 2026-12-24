# Hust-Radar-2024: camera and LiDAR radar station code, Langya (HUST), season 2024

<!-- source: https://github.com/HUSTLYRM/Hust-Radar-2024 -->
<!-- section: vision/radar -->
<!-- about: HUST Langya's 2024 radar station code in Python: YOLO and ByteTrack detection, Livox Mid-70 positioning, minimap output, allied robot cues and double vulnerability requests. -->

Python radar station software by team Langya of Huazhong University of Science and Technology. It detects and identifies robots by camera, locates them with a Livox LiDAR, sends positions to the referee system minimap, cues allied robots and requests double vulnerability. Used at the 2024 regional and national finals.

[Repository](https://github.com/HUSTLYRM/Hust-Radar-2024) · Python · LANGYA (Huazhong University of Science and Technology) · 2024 · license: not stated · last change 2026-11-27 · **[Code tour](../code-tours/hustlyrm-hust-radar-2024.md)**

## What you need

- Camera: Hikrobot MV-CU120-10UC, 4024x3036 at 29.2 fps, with 8 mm lens MVL-HF0824M-10MP
- LiDAR: Livox Mid-70
- Regional computer: Intel 11th gen NUC, i7-1165G7, RTX 2060 Max-P 6 GB
- National finals computer: custom PC, i7-14700KF, RTX 4090 D
- USB to TTL serial adapter, required even for the full video demo
- ROS Noetic with rospy, Livox-SDK, livox-ros-driver
- Hikrobot MVS and MVS SDK for live camera use
- Python: torch, ultralytics (modified copy in repository), open3d, timm, efficientnet_pytorch, cupy, opencv-python, pyserial (no versions given)

## Build and run

1. Install the listed software. The team's detailed setup guide is an external Tencent Docs page linked in the README.
2. For the demos, download `video.avi` and `rosbag.avi` from the Baidu Netdisk link in the README (password HUST). Rename the second to `rosbag.bag` and put both in a `data/` folder you create.
3. Detection only, no hardware: in `detect_thread_test.py` set `mode = "video"` (line 12) and `video_path` (line 16), then run `python detect_thread_test.py`.
4. Full demo (marked as still being tested): plug in the USB to TTL adapter. In `main.py` set `mode = "video"` (line 18) and `video_path` (line 22), and set `save_video = False` or change `save_video_folder_path`.
5. Start `roscore`, then `rosbag play path/to/rosbag.bag`, and quickly run `python main.py` in another terminal, because video and LiDAR data are not synchronized.
6. Live, camera: set camera id, image size, gain and display size in `configs/bin_cam_config.yaml`. Set image size, intrinsics and LiDAR-to-camera extrinsics in `configs/converter_config.yaml`.
7. Live, match settings: set `my_color` ("Blue" or "Red") and `lidar_topic_name` in `configs/main_config.yaml`, and `mode = "camera"` in `main.py`.
8. Live, start: run `roslaunch livox_ros_driver livox_lidar_rviz.launch`, then `python main.py`. At startup, click the four known field points in the image to calibrate the camera to the field.

## Where things are

| Path | What is there |
|---|---|
| [`main.py`](https://github.com/HUSTLYRM/Hust-Radar-2024/blob/main/main.py) | Main thread: input mode, video recording settings, overall loop |
| [`detect_thread_test.py`](https://github.com/HUSTLYRM/Hust-Radar-2024/blob/main/detect_thread_test.py) | Runs only the detection thread, the easiest first test |
| [`detect/`](https://github.com/HUSTLYRM/Hust-Radar-2024/tree/main/detect) | `Detector.py` (detection, tracking, classification), `Capture.py` (camera), `Video.py` (video source) |
| [`Lidar/`](https://github.com/HUSTLYRM/Hust-Radar-2024/tree/main/Lidar) | `Lidar.py` (LiDAR input), `PointCloud.py` (data structure), `Converter.py` (coordinate transforms) |
| [`communication/`](https://github.com/HUSTLYRM/Hust-Radar-2024/tree/main/communication) | `Messager.py`, `Sender.py`, `Receiver.py` for the referee system link, plus `Messager_test.py` |
| [`Car/`](https://github.com/HUSTLYRM/Hust-Radar-2024/tree/main/Car) | `Car.py`: state and list of tracked robots |
| [`configs/`](https://github.com/HUSTLYRM/Hust-Radar-2024/tree/main/configs) | YAML files for camera, ByteTrack, calibration, detector and global settings |
| [`camera_locator/`](https://github.com/HUSTLYRM/Hust-Radar-2024/tree/main/camera_locator) | Tool for clicking the four field calibration points |
| [`weights/`](https://github.com/HUSTLYRM/Hust-Radar-2024/tree/main/weights) | Model weights folder; the first stage uses `stage_one.pt` |
| [`ultralytics/`](https://github.com/HUSTLYRM/Hust-Radar-2024/tree/main/ultralytics) | Team-modified copy of the ultralytics package |
| [`camera_test.py`](https://github.com/HUSTLYRM/Hust-Radar-2024/blob/main/camera_test.py) | Runs only the camera |
| [`stereo_camera/`](https://github.com/HUSTLYRM/Hust-Radar-2024/tree/main/stereo_camera) | Camera driver dependency kept from the previous season |

## Good to know

- Reported speed: on the RTX 4090 D, main loop about 60 Hz, detection thread about 25 Hz (camera limited), detection alone about 200 Hz. On the RTX 2060, about 8, 20 and 60 Hz. No detection or position accuracy figures are given.
- Detection has three stages: YOLO with ByteTrack, a robot number classifier on each cropped box, and a check for grey (destroyed) robots. Class scores accumulate per track and decay over time, and duplicate numbers go to the higher score.
- Position comes from LiDAR points projected into each detection box, downsampled at 0.035 m and clustered with DBSCAN (0.40 m radius, 10 points minimum). The center of the largest cluster is used, with the median-distance point as fallback.
- Up to 10 LiDAR frames are queued and merged without motion compensation. Points are kept from 1 to 40 m, but maximum projection depth is 20 m. A robot not refreshed for 20 frames is marked unreliable.
- Units differ: field points in `converter_config.yaml` are in mm, LiDAR, camera and field coordinates are in m, and minimap messages are in cm.
- The public version has packet code for the sentry warning angle and all-enemy positions, but the main communication loop does not send them. The hero warning to the sentry relies on preset field polygons and repeated detections.
- Double vulnerability triggers use hero zone, mark status, repeated detections, number of marked robots and the dart target, which lets the drone operator request it. Available uses are sent to infantry for the operator UI. Enemy health is parsed but not used in the decision.
- Calibration is manual: LiDAR-to-camera extrinsics must be measured, and four field points clicked at each startup. The team suggests automatic calibration and registration to a prebuilt field map as improvements.
- No license is stated, so reuse terms are unclear; ask the team. The field zones, robot numbers and messages were made for 2024, so check them against current rules. Demo data and the setup guide are hosted on Chinese services.

## Known problems and fixes

- **Do the camera and Livox LiDAR need joint calibration before running the radar code?** Yes, extrinsic calibration is required. Get an initial extrinsic matrix with an automatic tool such as koide3/direct_visual_lidar_calibration, then fine-tune it by hand. ([issue 2](https://github.com/HUSTLYRM/Hust-Radar-2024/issues/2))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
