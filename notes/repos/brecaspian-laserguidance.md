# LaserGuidance: LiDAR and camera ranging to the base guide light, Horizon (NCST), 2026

<!-- source: https://github.com/BreCaspian/LaserGuidance -->
<!-- section: vision/dart-drone-vision -->
<!-- about: ROS 2 Humble node that measures the 3D position and distance of the base guide light with a Livox Mid-70 and a camera, for darts and hero lob shots; not proven at 28 m. -->

ROS 2 node that gives the 3D position and distance of the enemy base's green guide light, for dart guidance and hero lob shots. Made by team Horizon, North China University of Science and Technology. It is a second-generation experiment, tested indoors at short range.

[Repository](https://github.com/BreCaspian/LaserGuidance) · C++ · Horizon (North China University of Science and Technology) · 2026 · license: AGPL-3.0 · last change 2026-01-09

## What you need

- Livox Mid-70 LiDAR
- Daheng industrial camera MER-139-210U3C
- Ubuntu 22.04
- ROS 2 Humble
- Livox Mid-70 driver publishing `sensor_msgs/PointCloud2`, usually on `/livox/lidar`
- Camera driver publishing `sensor_msgs/Image`
- `ros-humble-pcl-ros` and `ros-humble-pcl-conversions`
- Camera intrinsics, distortion and LiDAR-to-camera extrinsics for your own mount

## Build and run

1. Install PCL packages: `sudo apt install ros-humble-pcl-ros ros-humble-pcl-conversions`
2. Run `source /opt/ros/humble/setup.bash`, create `~/laser_ws/src`, and clone the repository into it.
3. From `~/laser_ws`: `rosdep install --from-paths src --ignore-src -r -y`, then `colcon build --packages-select laser_guidance && source install/setup.bash`
4. Edit `LidarCamera.yaml` (calibration) and `params.yaml` (topics, HSV, depth, ROI) in the install folder, then restart the node; no rebuild. If you use the source `params.yaml`, also override `calib_file` with the source path.
5. Start the camera and LiDAR drivers, and provide a static TF from `livox_frame` to `camera_frame`.
6. Start: `ros2 run laser_guidance locator_node --ros-args --params-file install/laser_guidance/share/laser_guidance/config/params.yaml`
7. Check that `/debug_image` locks on the green light and the terminal prints `Target Localized!`. In RViz2, set Fixed Frame to `livox_frame` and view `/plane_marker`.
8. Read results from `/guide_light/position` (LiDAR frame) and `/guide_light/distance` (m). Quality is on `/guide_light/plane_cos` and `/guide_light/plane_inliers`.

## Where things are

| Path | What is there |
|---|---|
| `src/laser_guidance/src/locator_node.cpp` | Main ROS 2 node: point accumulation, ray-plane intersection, publishing |
| `src/laser_guidance/src/image_processor.cpp` | HSV detection of the green light and camera ray generation |
| `src/laser_guidance/src/plane_fitter.cpp` | Point selection in the ROI and RANSAC plane fit |
| `src/laser_guidance/src/kalman_3d.cpp` | Adaptive 3D Kalman filter |
| `src/laser_guidance/src/camera_model.cpp` | Calibration file loading |
| `src/laser_guidance/src/distance_plotter.cpp` | Live distance plot |
| `src/laser_guidance/config/params.yaml` | Runtime parameters: topics, HSV, depth, ROI, plane and filter settings |
| `src/laser_guidance/config/LidarCamera.yaml` | Camera intrinsics, distortion and LiDAR-to-camera extrinsics |
| [`reference/`](https://github.com/BreCaspian/LaserGuidance/tree/main/reference) | Reference folder; the README does not describe its contents |

## Good to know

- Main known fault: the light sits on an irregular, raised surface, so the fit (README says DBSCAN here, RANSAC elsewhere) can pick the larger flat wall behind it. The output is then stable but wrong, so low jitter does not prove a correct distance.
- The README reports about +/-1 cm variation after filtering in short indoor tests. Its sample log reads 6.718 to 6.720 m. This is stability, not error against a known distance, and no 28 m result is given.
- Why it uses a plane: beyond 20 m, the light itself often returned too few LiDAR points even after 1 to 3 s of accumulation. The node fits the denser surface around the light and intersects the camera ray with it.
- Suggested accumulation time (`accumulate_time_s`) is at least 0.7 s when time allows. Use a shorter window if the robot is moving.
- The author proposes a third-generation method: crop the cloud, register it to a base model template with ICP or GICP, and compute the light position from the base pose. The README presents this as later work, not part of this version.
- For another robot, redo the calibration and retune HSV limits, depth range and `roi_radius_px`. The example depth range of 2 to 12 m would exclude a target at 28 m.
- If the node reports that it is waiting for a point cloud, check the topic name and QoS; the node uses reliable QoS. Too few points in the ROI means the depth range or ROI radius is too small.
- The README does not explain how to calibrate the LiDAR to the camera, or how to send the distance to a dart launcher or hero controller. The author suggests a 520 nm narrow-band filter for difficult lighting.
- License is AGPL-3.0. The last change was on 2026-01-09. The author remains cautious about this method and says it needs more testing.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
