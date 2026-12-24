# rmua_show: 10 m/s drone racing planner based on FAPP, RMUA 2026 (write-up only)

<!-- source: https://github.com/Liao-zipeng/rmua_show -->
<!-- section: autonomy/drone-autonomy -->
<!-- about: Write-up without code on raising the FAPP drone planner from 5 to 10 m/s for RMUA, using multithreaded point cloud filtering, a voting voxel map and trajectory tuning. -->

A README with pictures and one video describing how the open-source FAPP planner was changed to fly a simulated RMUA racing drone at 10 m/s instead of 5 m/s. It covers point cloud filtering, local mapping and trajectory tuning. No source code is included, and the team is not named.

[Repository](https://github.com/Liao-zipeng/rmua_show) · 2026 · license: not stated · last change 2026-05-05

## What you need

- Docker
- ROS1 Noetic
- AirSim simulator (supplies drone simulation and sensor data)
- FAPP planner source, github.com/arclab-hku/FAPP
- OpenMP for the multithreaded point cloud filter

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Liao-zipeng/rmua_show/blob/main/README.md) | The full write-up in Chinese: results table, perception changes, trajectory parameter groups, base software |
| [`pic/`](https://github.com/Liao-zipeng/rmua_show/tree/main/pic) | 7 files: the video and the images used in the README |
| [`pic/output.mp4`](https://github.com/Liao-zipeng/rmua_show/blob/main/pic/output.mp4) | Video file, the only one listed; the README has a demo section |

## Good to know

- There is nothing to build or run: no code, Dockerfile, launch files or parameter files. To use the ideas, start from FAPP and write the changes yourself.
- Reported results: top speed 10 m/s against 5 m/s for original FAPP; local map 30 x 30 x 14 m at 0.3 m voxels; 50 to 80 ms to build each map frame. The computer used and the test method are not stated.
- Point cloud filter (`local_sensing`): keeps only points in a 30 x 8 x 8 m oriented box placed ahead along the global trajectory. OpenMP splits the work across threads and falls back to one thread below `parallel_min_points`.
- Time alignment: about 1 s of odometry is buffered in `odom_buf`, and a binary search finds the pose closest to each point cloud, with a 30 ms maximum gap. This fixes point cloud wobble during fast maneuvers.
- Map filter (`grid_map`): ray tracing is replaced by voting over the last N frames. A voxel becomes an obstacle, and is inflated, only after `min_hit` hits; it clears when old frames drop out. N and `min_hit` values are not given.
- The ring buffer map is centered on the oriented box, not on the drone, so voxels are not spent on space behind it.
- Mapping and visualization run in threads separate from the planner. Mapping has its own `ros::CallbackQueue` and `AsyncSpinner`, so slow map updates do not lower the planning rate.
- Trajectory work is parameter tuning only: hard and soft obstacle, dynamic feasibility, uniformity and time terms. No values are listed, so the tuning must be redone.
- The README names AirSim simulation only and mentions no real flight hardware. No license is stated. The last change was 2026-05-05, one day after creation.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
