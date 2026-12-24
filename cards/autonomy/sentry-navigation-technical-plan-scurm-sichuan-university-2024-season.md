# Sentry Navigation Technical Plan, SCURM (Sichuan University), 2024 season

<!-- source: https://github.com/PolarisXQ/SCURM_SentryNavigation -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: 2024 sentry navigation report covering Fast-LIO-SAM mapping, prior-map localization, ramp handling, Theta* with MPPI, and behavior-tree decisions, with test results. -->

Technical report behind the SCURM_SentryNavigation repository: mapping, localization, terrain analysis, planning, control and decisions for a 2024-season sentry. Field-specific parts, such as the one-way step, follow that season's map. The file names no team; it is inferred from the repository name.

[Chinese PDF](https://raw.githubusercontent.com/PolarisXQ/SCURM_SentryNavigation/master/%E5%93%A8%E5%85%B5%E5%AF%BC%E8%88%AA%E6%8A%80%E6%9C%AF%E6%96%B9%E6%A1%88.pdf) · [Repo](https://github.com/PolarisXQ/SCURM_SentryNavigation) · 41 pages · Sichuan University (SCURM) · 2024

## Key points

- Platform: 25 kg omni-wheel sentry, 680 x 680 x 700 mm, with an upside-down Livox MID360 (built-in IMU) and an Intel NUC11. On flat ground it averages 0.8 m/s and peaks at 1.5 m/s.
- Mapping uses Fast-LIO-SAM: the Fast-LIO2 front end plus a GTSAM factor-graph back end with loop closure. On their own recordings, Fast-LIO alone showed ghosting on revisited places and Point-LIO gave a noisier map, though Point-LIO tracked z best of the three.
- Localization is a modified Fast-LIO. One ICP match from a rough initial pose aligns the saved map, which is loaded into the kd-tree with incremental updates turned off. One module then does both odometry and relocalization, and memory does not grow.
- Relocalization error against the mapping trajectory: 1.1 cm mean, 1.3 cm RMS, 7.5 cm maximum, with angles within 2 degrees. The reference is their own SLAM trajectory, not an external measurement.
- Terrain analysis compares each point with the ground height of its voxel, so ramps stay drivable while low obstacles are flagged. A plain height threshold, as in the Navigation2 obstacle layer, would block ramps.
- Omni-wheel robots got stuck on ramps with two wheels in the air. A path-normal module detects a climb ahead, stops spinning, turns the chassis to a suitable angle and adds speed according to slope.
- Slope estimates were within 1 degree on flat ground and 15 degree ramps, and 0.8 degree on an 8 degree ramp. This holds only on a dense prebuilt map; live MID360 clouds are too sparse and results were poor.
- Planning stack is Navigation2 with Theta* (shortest path of the four planners tabulated), Constrained Smoother and an MPPI controller. MPPI was chosen over DWA for longer look-ahead and over TEB to avoid local minima; behavior is tuned through cost critics.
- Dropped: FAR-Planner, because sparse MID360 data missed low obstacles and its maps are hard to edit. The CMU local planner was also dropped: it jumped between similar paths, so the motors reversed repeatedly.
- Fast-LIO2 + ICP needed too much compute and failed under vibration. Switching to Point-LIO + ICP was more robust but cost more compute and still failed at times. Lasting reliability came from the prior-map method together with a new IMU and a stronger mechanical structure.
- A behavior tree makes the decisions. To chase, it picks the nearest uncluttered standing point on a 3 m circle around the enemy. To escape the costmap inflation layer, it drives toward the average position of nearby free cells instead of trying random moves.
- One-way step descent was built with a custom dynamic static layer but never used, because of suspension limits and stability concerns.

## Where to look

| Pages | Topic |
|---|---|
| 5-8 | Goals and comparison of other schools' 2022-2023 sentry stacks |
| 8-9 | Function targets and robot parameters |
| 10-11 | Mapping mode and match mode pipelines |
| 11-13 | Fast-LIO-SAM mapping and prior-map localization |
| 13-16 | Terrain analysis, ramp alignment, step detection |
| 16-18 | Theta* planner and MPPI controller |
| 18-22 | Why FAR-Planner and the CMU local planner were dropped |
| 22-23 | Path smoothers and their cost terms |
| 23-25 | Behavior tree, chase logic, stuck recovery |
| 25-30 | Results: mapping, localization, slope, planners, smoothers |
| 30-32 | Git-Flow, Docker CI, development records |
| 33-35 | Test platforms and version timeline, Oct 2023 to Mar 2024 |
| 35-36 | Main problems and fixes |
| 38-40 | References with links to other teams' reports |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
