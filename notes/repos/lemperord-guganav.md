# GUGANAV: ROS 2 sentry navigation workspace, Transistor (Beihang University), season 2027

<!-- source: https://github.com/LemperorD/guganav -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Humble sentry navigation workspace with Point-LIO, small_gicp, JPS and B-spline planning, PID or MPC control, and Gazebo simulation, by Transistor (Beihang University), 2027. -->

A ROS 2 Humble workspace for the 2027 sentry of team Transistor, Beihang University. It covers LiDAR odometry, relocalization, path planning, chassis motion control, decision code, drivers and Gazebo simulation, with launch scripts for the real robot and the simulator.

[Repository](https://github.com/LemperorD/guganav) · C++ · Transistor (Beihang University) · 2027 · license: Apache-2.0 · last change 2026-12-10

## What you need

- Ubuntu 22.04
- ROS 2 Humble with colcon and a C++17 compiler
- Navigation2, slam_toolbox, PCL, Eigen3
- Livox LiDAR with Livox SDK and `livox_ros_driver2`; the default Point-LIO config is `mid360.yaml`
- acados, expected in `~/tools/acados`, for the MPC controller
- small_gicp and xmacro, in versions pinned by the install script
- Gazebo with RMOSS assets for simulation
- Pangolin and OpenGL, only for the Pangolin or older UI modules

## Build and run

1. Clone to `~/guganav`; the README commands assume this path.
2. Install public dependencies and acados: `bash scripts/ci/install_deps_humble.sh`, then `source scripts/ci/env_humble.sh`. Install the Livox SDK separately; rosdep does not handle local SDKs.
3. Build with `bash scripts/colconBuild.sh`, then `source install/setup.bash`. If memory runs out, run colcon build with `--parallel 1`.
4. Try the simulator without a prior map: `scripts/simulation.sh map rmul_2025`.
5. For simulated navigation, put a point cloud at `src/guga_bringup/pcd/simulation/rmul_2025.pcd`, rebuild `guga_bringup`, then run `scripts/simulation.sh nav rmul_2025`.
6. On the robot, map with `scripts/reality.sh map`. Save the 2D map with `ros2 run nav2_map_server map_saver_cli -f src/guga_bringup/map/reality/<world>`. Point-LIO saves its cloud on a normal Ctrl-C exit.
7. Navigate on the robot with `scripts/reality.sh nav <world>`; add `use_decision:=true` to run the decision node as well.
8. Tune parameters live with `scripts/paramview.sh`; saving writes back to the YAML files in `src/guga_bringup/config/`.

## Where things are

| Path | What is there |
|---|---|
| `src/guga_bringup/` | Launch files for robot and simulation, Nav2 parameters, maps, RViz configs |
| `src/guga_localization/` | Point-LIO odometry and GICP relocalization; `point_lio/` has its own README.md and ARCHITECTURE.md |
| `src/guga_planner/` | Nav2 plugins, JPS global planner, B-spline trajectory optimization |
| `src/guga_controller/` | PID and MPC controllers, velocity adaptation |
| `src/guga_perception/` | Terrain analysis, point cloud conversion, costmap layers |
| `src/guga_decision/` | Decision node and behavior tree code |
| `src/guga_driver/` | LiDAR and serial port drivers |
| `src/guga_description/` | Robot description in URDF, Xacro and SDF |
| `src/guga_sim/` | Gazebo and RMOSS simulation assets and tools |
| [`scripts/`](https://github.com/LemperorD/guganav/tree/main/scripts) | Build, simulation, robot start, tuning and test scripts |
| `docs/FAQ.md` | Common problems; the docs folder also holds the coding standard and test notes |
| [`autostart/`](https://github.com/LemperorD/guganav/tree/main/autostart) | Configuration for starting automatically |

## Good to know

- Prior PCD maps are not in the repository because of their size. Simulated navigation outside SLAM mode needs a PCD with the same name as the world, so start in mapping mode.
- Mapping mode saves clouds to `src/guga_localization/point_lio/PCD/scans_<timestamp>.pcd`, not where navigation loads them. For the robot, copy the file to `src/guga_bringup/pcd/reality/<world>.pcd` or pass `prior_pcd_file:=<path>`.
- Overwrite risk: in robot navigation, if GICP relocalization reports LOST, the cloud saved at exit replaces the prior map `src/guga_bringup/pcd/reality/<world>.pcd`. Back it up, set `pcd_save_path`, or pass `pcd_save:=False`.
- Two controllers are described: an omnidirectional PID pure pursuit and an acados MPC. The tuning tool defaults to an MPPI parameter table and there are MPPI tests, so check the Nav2 config to see which one is active.
- Regenerating the MPC solver also requires the acados Python interface, installed from `~/tools/acados/interfaces/acados_template`.
- For another robot, expect to replace the robot description, maps, Nav2 parameters and serial communication. The README does not document the serial protocol or give a porting guide.
- Point-LIO also accepts configs for Livox Avia and Horizon, Ouster 64 and Velodyne 16 through `point_lio_cfg_dir`.
- The README names no onboard computer, embedded controller or chassis type, and gives no speed, accuracy or match results. It warns that some dependencies may be private to the team.
- Much of the navigation, simulation and robot description work derives from the SMBU PolarBear team, including `pb2025_sentry_nav` and `rmu_gazebo_simulator`. License is Apache-2.0.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
