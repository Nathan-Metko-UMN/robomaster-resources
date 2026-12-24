# Code tour: small_gicp_relocalization: ROS 2 map-to-odom correction from lidar, Polar Bear (SMBU)

<!-- source: https://github.com/SMBU-PolarBear-Robotics-Team/small_gicp_relocalization -->
<!-- section: autonomy/localization-mapping -->
<!-- about: ROS 2 Humble C++ node that matches live registered lidar clouds to a prior PCD map with small_gicp and publishes the map-to-odom transform. -->

A single C++ node for a ROS 2 Humble computer. It aligns live registered lidar clouds to a prior PCD map with small_gicp and publishes the `map` to `odom` transform. The node logic is complete but small: one source file, one header, one launch file, and no test files in the tree.

[Repository](https://github.com/SMBU-PolarBear-Robotics-Team/small_gicp_relocalization) · Polar bear (Shenzhen MSU-BIT University) · license: Apache-2.0 · commit `907430f` of 2026-12-21 · [README notes](../repos/smbu-polarbear-robotics-team-small-gicp-relocalization.md)

## How it runs

1. `launch/small_gicp_relocalization_launch.py` starts `small_gicp_relocalization_node`, remaps `/tf` and `/tf_static` to relative names, and sets the parameters.
2. The `SmallGicpRelocalizationNode` constructor in `src/small_gicp_relocalization.cpp` reads the parameters, builds the starting transform from `init_pose` (x, y, z, roll, pitch, yaw), and creates the TF listener and broadcaster.
3. `loadGlobalMap()` in `src/small_gicp_relocalization.cpp` reads `prior_pcd_file`, looks up the `lidar_frame` to `base_frame` transform, retrying until it succeeds, and moves the map into the odom convention.
4. Still in the constructor (`src/small_gicp_relocalization.cpp`), the map is voxel-downsampled by `global_leaf_size`, point covariances are estimated, and a KdTree is built as the alignment target.
5. `registeredPcdCallback()` in `src/small_gicp_relocalization.cpp` receives `PointCloud2` on `input_cloud_topic`, stores its stamp and frame ID, and appends the points to `accumulated_cloud_`.
6. Every 500 ms `performRegistration()` in `src/small_gicp_relocalization.cpp` downsamples the accumulated cloud, runs GICP from the previous result, keeps the new result only if it converged, then clears the cloud.
7. Every 50 ms `publishTransform()` in `src/small_gicp_relocalization.cpp` broadcasts `map_frame` to `odom_frame`, stamped 0.1 s after the last scan.
8. `initialPoseCallback()` in `src/small_gicp_relocalization.cpp` listens on `initialpose`, combines that pose with the TF between `robot_base_frame` and the scan frame, and overwrites both the published transform and the next GICP starting guess.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/SMBU-PolarBear-Robotics-Team/small_gicp_relocalization/blob/907430f6a159bbd0f6227268cd76cd516be999d1/README.md) | English readme: purpose, dependencies, build commands, and why the map needs the base-to-lidar transform |
| [`launch/small_gicp_relocalization_launch.py`](https://github.com/SMBU-PolarBear-Robotics-Team/small_gicp_relocalization/blob/907430f6a159bbd0f6227268cd76cd516be999d1/launch/small_gicp_relocalization_launch.py) | Launch file with the parameters to edit: frames, map path, cloud topic, voxel sizes, threads |
| [`include/small_gicp_relocalization/small_gicp_relocalization.hpp`](https://github.com/SMBU-PolarBear-Robotics-Team/small_gicp_relocalization/blob/907430f6a159bbd0f6227268cd76cd516be999d1/include/small_gicp_relocalization/small_gicp_relocalization.hpp) | Class `SmallGicpRelocalizationNode`: callbacks, parameters, clouds, KdTrees, timers, TF objects |
| [`src/small_gicp_relocalization.cpp`](https://github.com/SMBU-PolarBear-Robotics-Team/small_gicp_relocalization/blob/907430f6a159bbd0f6227268cd76cd516be999d1/src/small_gicp_relocalization.cpp) | All of the logic: parameter defaults, map loading, scan accumulation, GICP, TF output, initial pose reset |
| [`CMakeLists.txt`](https://github.com/SMBU-PolarBear-Robotics-Team/small_gicp_relocalization/blob/907430f6a159bbd0f6227268cd76cd516be999d1/CMakeLists.txt) | Build file; its contents were not available for this tour |
| [`package.xml`](https://github.com/SMBU-PolarBear-Robotics-Team/small_gicp_relocalization/blob/907430f6a159bbd0f6227268cd76cd516be999d1/package.xml) | ROS package manifest; its contents were not available for this tour |
| [`.github/workflows/build_and_test.yml`](https://github.com/SMBU-PolarBear-Robotics-Team/small_gicp_relocalization/blob/907430f6a159bbd0f6227268cd76cd516be999d1/.github/workflows/build_and_test.yml) | Pull request build in a ROS 2 Humble container on Ubuntu Jammy |
| [`.pre-commit-config.yaml`](https://github.com/SMBU-PolarBear-Robotics-Team/small_gicp_relocalization/blob/907430f6a159bbd0f6227268cd76cd516be999d1/.pre-commit-config.yaml) | Formatting and lint hooks: clang-format, ruff, codespell, ament linters |

## To run it on your robot

- Map: set `prior_pcd_file` in `launch/small_gicp_relocalization_launch.py` to your own PCD. It ships empty. The README expects a map made with Point-LIO or a similar tool.
- Map frames: set `base_frame` and `lidar_frame` in the launch file. Your robot must publish TF between them, because `loadGlobalMap()` uses it to move the map from the lidar odometry frame to `odom`.
- Robot frame: add `robot_base_frame` to the launch file, which does not set it. `initialPoseCallback()` needs it. If it is unset, or no scan has arrived yet, a pose sent on `initialpose` is ignored with a warning.
- Cloud topic: set `input_cloud_topic` to your odometry output. The launch file uses `cloud_registered`; the code default is `registered_scan`. Points must already be in the odom frame.
- Start position: add `init_pose` as [x, y, z, roll, pitch, yaw] to the launch file if the robot does not start at the map origin. Distances follow the map units; angles are in radians.
- Tuning: `global_leaf_size` and `registered_leaf_size` (0.25 each), `max_dist_sq` (1.0, a squared distance), `num_neighbors` (10) and `num_threads` (4) are in the launch file. Fit them to your map and CPU.
- TF names: `map_frame` and `odom_frame` are launch parameters. The `/tf` remapping also matters if you run the node in a robot namespace; `namespace` is empty by default.

## Worth reusing

- `performRegistration()` in `src/small_gicp_relocalization.cpp`: compact example of downsampling, covariance estimation and GICP on PCL clouds. Needs small_gicp, PCL and OpenMP.
- `loadGlobalMap()` in `src/small_gicp_relocalization.cpp`: loads a PCD and shifts it by a TF lookup. Needs PCL, tf2_ros and tf2_eigen.
- `initialPoseCallback()` in `src/small_gicp_relocalization.cpp`: turns a robot pose in the map into a map-to-odom transform. Needs tf2 and Eigen.
- The whole node: it is registered as an rclcpp component and talks only through topics, TF and parameters, so it can sit behind any odometry that outputs a registered cloud.

## Watch out

- The README says unset frames give an empty transform, but `loadGlobalMap()` has no such branch. With a valid PCD and a failing TF lookup, the constructor retries forever, about once per second or slower.
- If the PCD cannot be read, `loadGlobalMap()` logs an error and returns. The node then continues with an empty map instead of stopping. The shipped launch file has an empty path.
- `publishTransform()` skips only an all-zero matrix, but the result starts as identity or `init_pose`. It therefore publishes `map` to `odom` before any scan has been matched.
- A result is accepted on `result.converged` alone. There is no check on error, inlier count or jump size, so a wrong match can move the robot in the map.
- The cloud is never transformed or checked against `odom_frame`. If its `frame_id` is a different frame, the published `map` to `odom` transform will be wrong.
- Fixed in the source, not parameters: 500 ms registration period, 50 ms TF period, 0.1 s stamp offset and 10 GICP iterations. No callback groups are created, so a slow alignment also delays TF output.
- `num_neighbors` is 20 in the code but 10 in the launch file, and the topic defaults differ too. Starting the node without the launch file changes its behavior.
- If scans stop, the timer keeps sending the last transform with a frozen stamp. The only sign is the warning `No accumulated points to process.`

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
