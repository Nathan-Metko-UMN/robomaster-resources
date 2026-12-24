# radar_fast_livo2: FAST-LIVO2 odometry on ROS 2 Jazzy, Alliance (NJUST), 2026

<!-- source: https://github.com/Alliance-Algorithm/radar_fast_livo2 -->
<!-- section: autonomy/localization-mapping -->
<!-- about: ROS 2 Jazzy C++ port of FAST-LIVO2 odometry for solid-state LiDAR; LiDAR-IMU mode closed a 40 m loop within 19.4 mm, visual mode is untested on a real camera. -->

C++ port of HKU's FAST-LIVO2 LiDAR-inertial-visual odometry to ROS 2 Jazzy, for a global-shutter solid-state LiDAR, an IMU and a HIK camera. It runs separately from the team's main radar station localization and tracking. LiDAR-IMU mode is tested on hardware; the visual part has not been run with a real camera.

[Repository](https://github.com/Alliance-Algorithm/radar_fast_livo2) · C++ · Alliance (Nanjing University of Science and Technology) · 2026 · license: not stated · last change 2026-08-04

## What you need

- ROS 2 Jazzy with colcon
- Global-shutter solid-state LiDAR publishing `sensor_msgs/PointCloud2` (config is named for Odin)
- IMU publishing `sensor_msgs/Imu`, 200 Hz or more advised
- hikcamera SDK, expected at `third-party/hikcamera_sdk`, built before this package
- Rolling-shutter HIK camera, 5472x3648 BGR8 (visual mode only)
- `hikcamera_ros_driver` or another process that writes frames to shared memory (visual mode only)
- PCL, Eigen

## Build and run

1. Build and install the hikcamera SDK first (`third-party/hikcamera_sdk`).
2. Build: `colcon build --packages-select radar_fast_livo2`, then `source install/setup.bash`.
3. In `config/odin_livo2.yaml`, set `lidar_topic` and `imu_topic`, and set `slam_mode: 1` (LiDAR-IMU only) for the first test.
4. Start: `ros2 run radar_fast_livo2 radar_fast_livo2_node --ros-args --params-file src/radar_fast_livo2/config/odin_livo2.yaml`
5. Keep the sensors still at startup, because the IMU bias is estimated at rest. The README does not say how long this takes.
6. Check the output on `/fast_livo2/odom`, `/fast_livo2/cloud_world` and `/fast_livo2/path`.
7. For visual mode, start `hikcamera_ros_driver` or another writer first so the shared memory segment exists (default name `/hikcamera_shm`).
8. Set `cam_fx/fy/cx/cy` for 2736x1824 images (or full-resolution values x 0.5), measure and set `img_time_offset`, then switch to `slam_mode: 2`.

## Where things are

| Path | What is there |
|---|---|
| `config/odin_livo2.yaml` | All parameters, with comments: topics, `slam_mode`, camera settings |
| `src/livmapper_node.cpp` | ROS 2 node entry point; runs the pipeline and owns the filter state |
| `src/preprocess.cpp` | Point cloud preprocessing with one branch per sensor type; add a new LiDAR here |
| `src/imu_processing.cpp` | Static IMU initialization, forward propagation, point cloud undistortion |
| `src/voxel_map.cpp` | Error-state Kalman filter update and incremental voxel map |
| `src/vio.cpp` | Direct visual method: patch projection, affine warp, NCC, photometric error |
| `src/shm_camera.cpp` | Reads HIK frames from shared memory and converts BGR8 to gray |
| `src/camera_frame_queue.cpp` | Length-limited camera frame queue with nearest-time matching |
| `include/radar_fast_livo2/esikf_state.hpp` | 18-dimension state: rotation, position, velocity, gyro and accelerometer bias, gravity |
| `include/radar_fast_livo2/common_lib.hpp` | Shared types, including point, measurement group and LiDAR type |
| `test/test_shm_camera.cpp` | Unit tests for the camera adapter: geometry, gray conversion, timestamps, queue |

## Good to know

- Reported LiDAR-IMU hardware result: 2.3 mm drift over 10 s at rest, and 19.4 mm loop closure error over a 40.754 m walk (0.05%). No results are given for other sites, faster motion or computing load.
- Camera frames use the host `steady_clock`, while LiDAR and IMU use the Odin device clock. `img_time_offset` maps between them; its default of 0.0 is only a placeholder and must be measured before visual mode is used.
- For another sensor set, add a handler in `Preprocess` and edit the YAML. Check the LiDAR exposure type first: false per-point times on a global-shutter sensor twist the cloud during motion, but the fault is hidden at rest.
- IMU integration starts where the previous one ended (`last_prop_end_time_`), not at a fixed window. This stops skipped frames from leaving 100-200 ms gaps, which caused 5-10 degrees of attitude error.
- A rule that skipped filter updates below 500 matched features was removed. It forced pure IMU drift in corridors and open areas; the covariance already weakens updates when information is low.
- Static map export skips about the first 3 s while the filter converges, then removes duplicates and outliers. A save is triggered by a file polled at 1 Hz, but the README does not give the file's name or path.
- `pcl::VoxelGrid` was replaced by a hand-written hash version to avoid memory allocator crashes. It keeps the first point in each voxel instead of the centroid.
- No license is stated. The code is based on hku-mars/FAST-LIVO2, so check the terms of both repositories before reuse.
- The README does not give the exact LiDAR, IMU or camera models, the onboard computer, a full dependency list, a download link for the hikcamera SDK, or a sample dataset.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
