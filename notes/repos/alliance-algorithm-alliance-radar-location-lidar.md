# Alliance radar station LiDAR and camera localization stack (NJUST, 2026)

<!-- source: https://github.com/Alliance-Algorithm/alliance_radar_location_lidar -->
<!-- section: vision/radar -->
<!-- about: ROS 2 Jazzy radar station stack from NJUST Alliance: LiDAR scan-to-map registration, camera detection, sensor fusion, automatic camera calibration and a Docker setup. -->

ROS 2 Jazzy workspace from team Alliance (Nanjing University of Science and Technology) for the radar station. It registers LiDAR scans to a field map, detects with a camera, fuses both, and sends results over ZMQ. It has a competition launch file, but the README gives no accuracy or match results.

[Repository](https://github.com/Alliance-Algorithm/alliance_radar_location_lidar) · C++ · Alliance (Nanjing University of Science and Technology) · 2026 · license: not stated · last change 2026-08-05

## What you need

- Docker, plus VSCode with the Dev Containers extension for the recommended setup
- Container based on `ros:jazzy` with GCC 14, Clang 22, CMake 4.2
- One LiDAR: Livox Mid-70, HAP or MID360; Odin1; or WS_30PCD_ET3
- Hikrobot (Hik) camera with the MVS SDK
- CUDA and TensorRT runtime plus a loadable TensorRT model
- NVIDIA GPU with `h264_nvenc` encoder if raw recording is on
- Livox SDK2, GTSAM 4.2a9, Iridescence (installed in the container)
- small_gicp, hikcamera_sdk, direct_visual_lidar_calibration (in `ros_ws/third-party/`)
- Foxglove for viewing topics (bridge on port 8765)

## Build and run

1. Clone with submodules: `git clone --recurse-submodules https://github.com/Alliance-Algorithm/alliance_radar_location_lidar.git`
2. Open the folder in VSCode and run `Dev Containers: Reopen in Container`. Manual option: `docker pull yukikaze2233/alliance_radar_location_lidar:master`, tag it `radar:develop`, then use the README's `docker run` command.
3. Build everything with `build-all Release`, or use `build-radar Release` to skip the camera calibration package.
4. Build and start your LiDAR driver in `lidar_ros_driver/`. For Livox, copy `package_ROS2.xml` to `package.xml` and `launch_ROS2/` to `launch/`, then run `./build.sh humble` (the script does not support `jazzy`).
5. Test registration offline: `offline-test /path/to/scan.pcd --map /path/to/map.pcd`, then view the `/offline/*` topics in Foxglove.
6. Calibrate the camera: `calibrate-camera photo.jpg --camera_model plumb_bob --camera_intrinsics fx,fy,cx,cy --camera_distortion_coeffs k1,k2,p1,p2,k3`
7. Export the result: `ros2 run radar_calibration radar_calibration_node extract-result <calib.json> <extrinsic.yaml>`. The README's target is `ros_ws/src/radar_camera/config/extrinsic.yaml`.
8. Start the match stack: `ros2 launch radar_bringup competition.launch.py side:=red map_path:=/workspace/model/generated/jinan_field_map_reg.pcd enable_raw_recording:=false`

## Where things are

| Path | What is there |
|---|---|
| `ros_ws/src/radar_bringup/` | Launch files and YAML configuration; start here |
| `ros_ws/src/radar_lidar/` | LiDAR scan-to-map registration and localization |
| `ros_ws/src/radar_camera/` | Camera-based pose observation |
| `ros_ws/src/radar_fusion/` | Multi-sensor fusion localization |
| `ros_ws/src/radar_bridge/` | ROS 2 to ZMQ bridge and shared-memory video streaming |
| `ros_ws/src/radar_calibration/` | Camera extrinsic calibration, including `config/initial_guess.yaml` |
| `ros_ws/third-party/` | small_gicp, hikcamera_sdk, direct_visual_lidar_calibration |
| [`lidar_ros_driver/`](https://github.com/Alliance-Algorithm/alliance_radar_location_lidar/tree/master/lidar_ros_driver) | LiDAR drivers as git submodules, including a Livox fork with Mid-70 support |
| [`model/`](https://github.com/Alliance-Algorithm/alliance_radar_location_lidar/tree/master/model) | Offline assets: FBX, ONNX and PCD files |
| [`.script/`](https://github.com/Alliance-Algorithm/alliance_radar_location_lidar/tree/master/.script) | Helper commands such as `build-all`, `build-radar`, `calibrate-camera`, `run-radar` |
| [`Dockerfile`](https://github.com/Alliance-Algorithm/alliance_radar_location_lidar/blob/master/Dockerfile) | Development image based on `ros:jazzy` |
| [`docs/`](https://github.com/Alliance-Algorithm/alliance_radar_location_lidar/tree/master/docs) | SLAM study material |

## Good to know

- No license is stated, so reuse terms are unclear. Ask the team before copying code.
- The README gives no localization accuracy, processing speed, detection performance or GPU model, and does not document the ZMQ message format.
- For another site, supply your own field map through `map_path` and edit the rough camera pose in `initial_guess.yaml`. The example map is named for Jinan.
- Camera extrinsic calibration is offline and automatic: it needs one photo, the field map and known intrinsics, and refines the initial guess with NID direct registration. It requires `build-all`.
- GICP is the default pose source. With an Odin1 `.bin` map, Odin1 relocalization becomes primary and GICP takes over automatically while relocalization has not converged.
- For Odin1 relocalization, set `custom_init_pos` for the red or blue mounting position in `odin_driver_relocalization.yaml`. The default is all zeros and only a placeholder.
- Raw recording defaults to 5472x3648, 20 FPS, 40 Mbps H.264 in 60 s segments under `/model/devio`. Without NVENC the node fails its startup check.
- `odin_tune_node` finds moving points without a map using a sliding-window background model and Euclidean clustering. It is only for tuning; the match stack does not use it, so copy the values into the match YAML.
- The manual container runs with `--privileged` and host networking. The setup also mounts AI coding tool folders such as `~/.codex` and `~/.opencode` from the host; remove these mounts if unwanted.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
