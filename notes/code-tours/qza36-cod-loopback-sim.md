# Code tour: COD_loopback_sim: Nav2 loopback simulator for ROS 2 Humble (COD, 2026 season)

<!-- source: https://github.com/qza36/COD_loopback_sim -->
<!-- section: autonomy/simulation -->
<!-- about: Lightweight ROS 2 Humble simulator that tests Nav2 planners and controllers without Gazebo by turning velocity commands into odometry and a map-based laser scan. -->

Tests Nav2 without Gazebo: the Python node `loopback_simulator` turns velocity commands into odometry, TF and a fake laser scan. It runs on a PC with ROS 2 Humble; the Pixi setup covers only Apple Silicon Macs. It is mostly upstream Nav2 code with a TurtleBot3 demo and has no RoboMaster-specific parts.

[Repository](https://github.com/qza36/COD_loopback_sim) · COD (University of Science and Technology Liaoning) · 2026 · license: not stated · commit `7b4fc0c` of 2026-04-25

## How it runs

1. `pixi.toml`: `pixi run sim` first runs `colcon build`, then sources `install/setup.bash` and launches `tb3_loopback_simulation_launch.py`.
2. `nav2_loopback_sim/launch/tb3_loopback_simulation_launch.py`: starts `robot_state_publisher` with `turtlebot3_waffle.urdf`, `map_server` with its lifecycle manager, the simulator, RViz and Nav2.
3. `nav2_loopback_sim/launch/bringup_launch.py`: starts `nav2_container` and includes `navigation_launch.py` from the installed `nav2_bringup`. The SLAM and localization includes are commented out.
4. `nav2_loopback_sim/launch/loopback_simulation.launch.py`: starts the `loopback_simulator` node with the shared `nav2_params.yaml` and `scan_frame_id` set to `base_scan`.
5. `loopback_simulator.py`, start-up: `setupTimerCallback` sends an identity odom to base transform every 0.1 s and looks up the base to laser transform. `/clock` is published every 0.1 s. The map comes from the `/map_server/map` service.
6. `loopback_simulator.py`, `initialPoseCallback`: the first `initialpose` message sets map to odom and starts the motion and scan timers. Later messages move the robot by changing map to odom only.
7. `loopback_simulator.py`, `timerCallback`: every 0.02 s it integrates `linear.x`, `linear.y` and `angular.z` from `cmd_vel` into the odom to base pose, then publishes TF and `odom`.
8. `loopback_simulator.py`, `getLaserScan`: every 0.1 s it traces rays through the map with `LineIterator` and treats cells with occupancy of 60 or more as hits. The result goes out on `scan`.
9. `nav2_loopback_sim/params/nav2_params.yaml`: the Nav2 costmaps read `/scan`, `NavfnPlanner` plans the path, and `DWBLocalPlanner` runs at 20 Hz to produce the velocity commands that close the loop.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/qza36/COD_loopback_sim/blob/7b4fc0ce3dfce308c0a7a07b165778d2219cf455/README.md) | Purpose, Pixi install and the two run commands |
| [`pixi.toml`](https://github.com/qza36/COD_loopback_sim/blob/7b4fc0ce3dfce308c0a7a07b165778d2219cf455/pixi.toml) | Environment definition, dependency versions, `build` and `sim` tasks |
| [`nav2_loopback_sim/nav2_loopback_sim/loopback_simulator.py`](https://github.com/qza36/COD_loopback_sim/blob/7b4fc0ce3dfce308c0a7a07b165778d2219cf455/nav2_loopback_sim/nav2_loopback_sim/loopback_simulator.py) | The simulator node: class `LoopbackSimulator`, all topics, timers and parameters |
| [`nav2_loopback_sim/nav2_loopback_sim/utils.py`](https://github.com/qza36/COD_loopback_sim/blob/7b4fc0ce3dfce308c0a7a07b165778d2219cf455/nav2_loopback_sim/nav2_loopback_sim/utils.py) | Helpers for transforms, yaw addition and map cell lookup |
| [`nav2_loopback_sim/launch/tb3_loopback_simulation_launch.py`](https://github.com/qza36/COD_loopback_sim/blob/7b4fc0ce3dfce308c0a7a07b165778d2219cf455/nav2_loopback_sim/launch/tb3_loopback_simulation_launch.py) | Main launch file that starts everything |
| [`nav2_loopback_sim/launch/bringup_launch.py`](https://github.com/qza36/COD_loopback_sim/blob/7b4fc0ce3dfce308c0a7a07b165778d2219cf455/nav2_loopback_sim/launch/bringup_launch.py) | Nav2 bringup with SLAM and localization commented out |
| [`nav2_loopback_sim/launch/loopback_simulation.launch.py`](https://github.com/qza36/COD_loopback_sim/blob/7b4fc0ce3dfce308c0a7a07b165778d2219cf455/nav2_loopback_sim/launch/loopback_simulation.launch.py) | Launches only the simulator node |
| [`nav2_loopback_sim/params/nav2_params.yaml`](https://github.com/qza36/COD_loopback_sim/blob/7b4fc0ce3dfce308c0a7a07b165778d2219cf455/nav2_loopback_sim/params/nav2_params.yaml) | Planner, controller, costmap, behavior and `loopback_simulator` settings |
| [`nav2_loopback_sim/maps/`](https://github.com/qza36/COD_loopback_sim/tree/7b4fc0ce3dfce308c0a7a07b165778d2219cf455/nav2_loopback_sim/maps) | `tb3_sandbox` (default), `depot` and `warehouse` maps, with keepout and speed masks for the last two |
| [`nav2_loopback_sim/graphs/`](https://github.com/qza36/COD_loopback_sim/tree/7b4fc0ce3dfce308c0a7a07b165778d2219cf455/nav2_loopback_sim/graphs) | Two TurtleBot route graphs in GeoJSON; `bringup_launch.py` does not use them |
| [`nav2_loopback_sim/setup.py`](https://github.com/qza36/COD_loopback_sim/blob/7b4fc0ce3dfce308c0a7a07b165778d2219cf455/nav2_loopback_sim/setup.py) | Package install rules and the `loopback_simulator` entry point |
| [`nav2_minimal_turtlebot_simulation/nav2_minimal_tb3_sim/urdf/turtlebot3_waffle.urdf`](https://github.com/qza36/COD_loopback_sim/blob/7b4fc0ce3dfce308c0a7a07b165778d2219cf455/nav2_minimal_turtlebot_simulation/nav2_minimal_tb3_sim/urdf/turtlebot3_waffle.urdf) | Robot model read by the main launch file |
| [`nav2_minimal_turtlebot_simulation/`](https://github.com/qza36/COD_loopback_sim/tree/7b4fc0ce3dfce308c0a7a07b165778d2219cf455/nav2_minimal_turtlebot_simulation) | Bundled TurtleBot3 and TurtleBot4 Gazebo packages; the loopback launch uses only the TurtleBot3 URDF |

## To run it on your robot

- Platform: `pixi.toml` lists only `osx-arm64`. On Linux, add your platform or install the listed `ros-humble-*` packages, run `colcon build`, source `install/setup.bash` and launch `tb3_loopback_simulation_launch.py`.
- Robot model: `tb3_loopback_simulation_launch.py` opens `turtlebot3_waffle.urdf` by a fixed path with no launch argument. Edit the `urdf` line to load your own robot.
- Frames: the simulator moves `base_footprint`, Nav2 uses `base_link`. Your URDF must link both to the laser frame, or change `base_frame_id` and `robot_base_frame`. Set the laser frame in `loopback_simulation.launch.py`; it overrides the YAML.
- Sideways motion is 0.0 in Nav2, though the simulator supports it. In `FollowPath` make `max_vel_y` and `acc_lim_y` positive, `min_vel_y` and `decel_lim_y` negative. Set the middle `velocity_smoother` values and lower `min_y_velocity_threshold`.
- Speed and size: TurtleBot3 values are set: `max_vel_x` and `max_speed_xy` 0.26 m/s, `max_vel_theta` 1.0 rad/s, `robot_radius` 0.22 m, `inflation_radius` 0.55 m. Change them in both costmaps, `FollowPath` and `velocity_smoother`.
- Map: pass your own file with the `map` launch argument, or add it to `nav2_loopback_sim/maps/` and rebuild. The default is `tb3_sandbox.yaml` at 0.05 m per cell.
- Your own planner or controller: build it as a Nav2 plugin in the same workspace, then change `GridBased.plugin` or `FollowPath.plugin` and its parameters in `nav2_params.yaml`.
- Laser: set `scan_range_min`, `scan_range_max` (30.0 m), the scan angles and `scan_angle_increment` (0.02617 rad) in the `loopback_simulator` section of `nav2_params.yaml` to match your sensor.

## Worth reusing

- `loopback_simulator.py` with `utils.py`: a small stand-in for a physics simulator. Needs `rclpy`, `tf2_ros`, `tf_transformations`, `numpy` and `nav2_simple_commander`.
- `getLaserScan` in `loopback_simulator.py`: makes a 2D laser scan from an occupancy grid. Needs `LineIterator` from `nav2_simple_commander` and the map helpers in `utils.py`.
- `utils.py`: conversions between ROS transforms and 4x4 matrices, plus world to map cell lookup. Needs `numpy` and `tf_transformations`.
- `pixi.toml`: a starting point for ROS 2 Humble with Nav2 on an Apple Silicon Mac without Docker. Needs Pixi and the RoboStack channels.

## Watch out

- The robot does not move until an `initialpose` message arrives, for example from RViz. Velocity commands received before that are dropped.
- There is no friction, inertia or collision. The robot can drive through walls, and the scan shows only the static map, so a passing test says nothing about slip, drift or moving obstacles.
- The last `cmd_vel` stays active for up to 1 s after commands stop. After that `odom` is no longer published; only TF continues.
- `enable_stamped_cmd_vel` defaults to True in the code but is false in `nav2_params.yaml`. With a parameter file that lacks this setting, the node expects `TwistStamped` and ignores plain `Twist` commands.
- `/clock` updates only every 0.1 s, while `controller_frequency` is 20 Hz and Nav2 uses simulation time. Keep this in mind when judging controller timing.
- Some launch arguments do nothing: `bringup_launch.py` does not declare `graph`, `use_localization`, `use_keepout_zones` or `use_speed_zones`, and its `slam` include is commented out. `namespace` is not applied to the simulator node.
- `map_server.yaml_filename` in `nav2_params.yaml` is a path on the author's Mac. The main launch file overrides it, but using the parameter file elsewhere will fail. The README also warns against `--symlink-install`.
- The `jazzy` environment in `pixi.toml` lists no Nav2 packages. The bundled Nav2 packages are Apache-2.0, but no license is stated for the repository as a whole.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
