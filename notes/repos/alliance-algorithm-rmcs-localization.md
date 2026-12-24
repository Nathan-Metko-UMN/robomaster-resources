# rmcs-localization: ROS 2 point cloud relocalization node, Alliance (NJUST)

<!-- source: https://github.com/Alliance-Algorithm/rmcs-localization -->
<!-- section: autonomy/localization-mapping -->
<!-- about: ROS 2 C++ node from Alliance (NJUST) that matches 2 s of SLAM point cloud to a PCD field map from a red or blue start pose and publishes a static world-to-odom transform. -->

ROS 2 C++ node by team Alliance (Nanjing University of Science and Technology) that aligns accumulated SLAM point cloud with a prebuilt field map and publishes the static `world -> odom` transform. The README names no robot type and gives no test results.

[Repository](https://github.com/Alliance-Algorithm/rmcs-localization) · C++ · Alliance (Nanjing University of Science and Technology) · license: not stated · last change 2026-12-16

## What you need

- ROS 2 (distribution not stated)
- Team build command `build-rmcs`, run through zsh
- A SLAM source publishing point cloud already accumulated in the `odom` frame
- A field map as a `.pcd` file

## Build and run

1. Build with `zsh -lc "build-rmcs"`.
2. In `config/localization.yaml`, set `map_path` to your `.pcd` map and check `frames.world`, `frames.odom` and `subscription.pointcloud` (default `/cloud_registered_undistort`).
3. In the same file, set the starting `world -> odom` poses `initial_world_to_odom.red` and `initial_world_to_odom.blue`.
4. Start the node with `ros2 launch rmcs_localization launch.py`.
5. Trigger a match from the red side with `echo red > /tmp/rmcs-localization/relocalize/trigger`, or write `blue` for the blue side.
6. Read success or failure and the pose in `/tmp/rmcs-navigation/relocalize/result`.
7. Check the match by comparing `/rmcs_localization/origin_pointcloud` (cropped map) with `/rmcs_localization/mapped_pointcloud` (input cloud moved into `world`).

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Alliance-Algorithm/rmcs-localization/blob/main/README.md) | Setup, trigger commands and algorithm outline, in Chinese |
| [`config/`](https://github.com/Alliance-Algorithm/rmcs-localization/tree/main/config) | Holds `localization.yaml`: map path, frames, input topic, start poses, registration settings |
| [`launch/`](https://github.com/Alliance-Algorithm/rmcs-localization/tree/main/launch) | Launch files; the README starts the node with `launch.py` |
| [`src/`](https://github.com/Alliance-Algorithm/rmcs-localization/tree/main/src) | C++ source |
| [`package.xml`](https://github.com/Alliance-Algorithm/rmcs-localization/blob/main/package.xml) | ROS 2 package manifest; check here for dependencies |
| [`CMakeLists.txt`](https://github.com/Alliance-Algorithm/rmcs-localization/blob/main/CMakeLists.txt) | Build definition |

## Good to know

- Each trigger collects input cloud for 2.0 s, crops the map around the starting position by `registration.initial_map_radius`, then runs coarse and fine registration.
- After one success, the saved `world -> odom` result replaces the configured red or blue pose as the starting guess for the next trigger.
- The node does not look up `odom -> base_link`. Input cloud in any other frame, or not already accumulated by SLAM, breaks its assumptions.
- The README is inconsistent on triggering: the quick start writes to a file, while the algorithm section mentions requests to `/rmcs_localization/relocalize/red` and `/blue`. Check `src/` for the actual interface.
- The trigger path is under `/tmp/rmcs-localization` but the result path is under `/tmp/rmcs-navigation`, where the team's navigation side reads it.
- `build-rmcs` is not explained, and the README gives no build steps for use outside the team's environment.
- The README does not name the SLAM package, lidar, registration library or ROS 2 distribution, and does not say whether a map file is supplied.
- No accuracy, run time or success rate is reported.
- No license is stated. Ask the team about terms before reusing the code.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
