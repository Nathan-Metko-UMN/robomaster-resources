# TARS_Alignment: ROS 2 start pose by point cloud matching, TARS_Go (Jilin University)

<!-- source: https://github.com/TARS-Go-Nav/tars_alignment -->
<!-- section: autonomy/localization-mapping -->
<!-- about: ROS 2 Humble package from TARS_Go (Jilin University) that finds a robot's starting pose by matching a live point cloud to a PCD map with NDT, optional ICP and GICP. -->

ROS 2 Humble package that finds a robot's starting pose on a known field by matching a live point cloud to a saved PCD map, then publishes the map-to-odom transform. Written by the AI group of TARS_Go, Jilin University. The README names no robot type and shows RMUL and RMUC maps.

[Repository](https://github.com/TARS-Go-Nav/tars_alignment) · C++ · TARS Go (Jilin University) · license: MIT · last change 2025-06-11

## What you need

- Ubuntu 22.04
- ROS 2 Humble
- Eigen3
- PCL (Point Cloud Library)
- A source of `sensor_msgs/msg/PointCloud2` on `/livox/pointcloud` (topic name suggests a Livox lidar; no model stated)
- A PCD map of the field, made beforehand

## Build and run

1. Clone into your workspace: `cd ~/your_ws/src`, then `git clone https://github.com/TARS-Go-Nav/tars_alignment.git`
2. Build: `cd ~/your_ws`, then `colcon build --symlink-install`
3. Prepare the PCD map. The README advises downsampling and denoising it first to shorten matching time.
4. In `config/config.yaml`, set the path to your PCD file and adjust parameters if needed.
5. Check that the live cloud is being published on `/livox/pointcloud`.
6. Start: `. install/setup.bash`, then `ros2 launch alignment alignment.launch.py`
7. Optional: send an initial pose guess from RViz on `/initialpose`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/TARS-Go-Nav/tars_alignment/blob/main/README.md) | Chinese overview: topics, dependencies, build and launch commands, algorithm steps |
| `config/config.yaml` | Parameters, including the PCD map path |
| `init_pose_alignment/init_pose_alignment.cpp` | Matching node that computes the transform; optional LIO start at lines 479-480 |
| `init_pose_alignment/init_pose_alignment.hpp` | Header for the matching node |
| `init_tf_publisher/init_tf_publisher.cpp` | Node that takes the result from `/tf_map_to_odom` and publishes it as a static TF |
| `launch/alignment.launch.py` | Launch file for the package |
| `utils/command_launcher.hpp` | Helper that starts other launch files or scripts from inside the program |

## Good to know

- Heading search: it tests rotations about the Z axis over 360 degrees, every 20 degrees by default, and keeps the best-scoring direction.
- Multi-resolution refinement then runs NDT (default leaf_size 0.5), optional ICP (0.25) and GICP (0.1). The best-scoring stage result is published.
- If multi-resolution matching is off, the node instead runs several matches with random disturbances around the initial guess.
- The matching node publishes the PCD map on `/livox/map` and the resulting transform on `/tf_map_to_odom`.
- It provides the initial pose only. Continuous localization needs a separate LIO (lidar-inertial odometry) package, which the node can start after a successful match.
- For another robot or field, change the PCD map path and supply your cloud on `/livox/pointcloud`. Check the optional LIO start in the code, since it would need to point to your own package.
- The README gives no matching time, accuracy, success rate or computer specification.
- The README does not explain how to record the PCD map or list the individual parameters in `config.yaml`.
- MIT license. The repository was created and last changed on 2025-06-11, so no later maintenance is visible.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
