# pure-nav: ROS-free C++17 sentry navigation and auto-aim (team and season not stated)

<!-- source: https://github.com/LemperorD/pure-nav -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS-free C++17 sentry navigation and auto-aim with MID360 and Point-LIO on the robot, plus a Gazebo Harmonic simulation with web control pages. -->

C++17 navigation and auto-aim stack for the RoboMaster sentry whose core runs without ROS. It estimates pose from point cloud and IMU, plans trajectories and outputs chassis commands and gimbal references. It has simulation and real-robot routes; the README does not name a team or report a match result.

[Repository](https://github.com/LemperorD/pure-nav) · HTML · license: not stated · last change 2026-12-19

## What you need

- C++17 toolchain and CMake (versions not given in the README)
- Gazebo Harmonic development libraries for the simulation route
- MID360 LiDAR with its built-in IMU for the real robot
- Point-LIO for pose estimation on the real robot
- Other common dependencies and third-party libraries listed in `assets/docs/getting-started/BUILD.md`
- Web browser for the control pages and offline documentation

## Build and run

1. Install the common dependencies, third-party libraries and Gazebo Harmonic development libraries as described in `assets/docs/getting-started/BUILD.md`.
2. Simulation build, from the repository root: `bash scripts/autoBuild.sh project --tests -D PURE_NAV_WITH_GAZEBO_SIM=ON -D PURE_NAV_WITH_IGNITION_GAZEBO=OFF -D PURE_NAV_WITH_GAZEBO_CLASSIC=OFF`
3. Check the simulation: `bin/pure_nav_sim_navigation --check-config`. The output should contain `backend=gazebosim` and `available=1`.
4. Start it: `bash scripts/runSimulation.sh --world rmul_2026`. Add `--no-autoaim` for navigation only or `--gui` for scene rendering. Ctrl+C stops it.
5. Open `http://127.0.0.1:8080` for navigation and pick a nearby goal, or `http://127.0.0.1:8081` for auto-aim.
6. Real robot: set LiDAR mounting (`chassis` or `gimbal`), extrinsics and inputs in `config/navigation.yaml`, then review the process group in `config/pure_nav.yaml`.
7. Check the robot setup: `bin/pure_nav --check-config` and `bin/pure_nav_navigation_process --config config/navigation.yaml --check-config`.
8. Confirm devices, shared memory and map output path, then run `bin/pure_nav`. Run the tests of a `--tests` build with `ctest --test-dir build --output-on-failure`.

## Where things are

| Path | What is there |
|---|---|
| `assets/docs/index.html` | Offline documentation portal with full-text search; download the repository and open it in a browser |
| `assets/docs/getting-started/` | Build guide, simulation and hardware quick starts, Point-LIO live test |
| `config/navigation.yaml` | LiDAR mounting location, extrinsics and navigation inputs |
| `config/pure_nav.yaml` | Process group started by `bin/pure_nav` |
| `src/navigation/` | Navigation code with its own README; runtime code is in `nav_common/runtime/` |
| `src/auto_aim/` | Auto-aim module and README |
| `src/driver/` | Device drivers and README |
| `src/simulation/` | Simulation backends, including MuJoCo kinematic checks |
| `src/ui/` | User interface module and README |
| [`scripts/`](https://github.com/LemperorD/pure-nav/tree/main/scripts) | Includes `autoBuild.sh` and `runSimulation.sh` |
| `assets/docs/guides/` | Tuning, configuration, gimbal integration, simulation assets, recording and profiling |
| `assets/docs/research/` | Dated experiment and test records, including the 2026-12-18 integration list |

## Good to know

- The default simulation uses ground-truth pose and terrain, and auto-aim uses an ideal virtual camera. A good demo run does not validate LiDAR-inertial odometry or camera calibration; test both separately on the robot.
- By default `bin/pure_nav` starts the drivers, navigation and web UI for remote-controlled mapping with MID360 and Point-LIO. Auto-aim, web goals and recording are off.
- Autonomous driving on the robot also needs a prior map and a device backend. See `assets/docs/navigation/NAVIGATION_INTEGRATION.md`.
- For another robot, first change the LiDAR mounting location, extrinsics and inputs, and check time synchronization. Swapping the simulated world or robot is covered in `assets/docs/guides/SIMULATION_ASSETS.md`.
- MINCO handles local optimization within a two-level planner. Dynamic obstacle tracking checks predicted occupancy at the time the trajectory reaches each point.
- Auto-aim includes a trajectory model that gives an intercept solution and a fire-permission suggestion. A LiDAR-assist experiment covers holding a target while vision is lost.
- For debugging, simulation accepts `--profile` for stage timing and `--record DIR` for automatic recording. On the robot, set `recording.directory`. The analysis guide uses MCAP logs.
- The README gives no operating system, compiler version, onboard computer, camera model or measured performance figures. Some may be in the linked documents, which were not read for this note.
- No license is stated, so ask the author about reuse terms. The project is new: created 2026-09-18, last changed 2026-12-19, 1 star.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
