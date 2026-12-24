# Code tour: I Hiter lidar localization and path planning, ICRA 2020 AI Challenge (Harbin IT)

<!-- source: https://github.com/MengXiangBo/ICRA2020_RM_IHiter_Planning -->
<!-- section: autonomy/ai-challenge -->
<!-- about: ROS Kinetic waypoint planner (D* Lite), path follower and Gazebo demo for the ICRA 2020 AI Challenge, with a separate 2D lidar localization program. -->

Ground robot navigation in C++ for Ubuntu 16.04 and ROS Kinetic: a graph planner, a path follower and a Gazebo demo, plus a separate 2D lidar localization program. The planner demo is complete, but lidar obstacle repulsion and two-robot planning are only partly connected. Localization code was not in the source shown for this tour.

[Repository](https://github.com/MengXiangBo/ICRA2020_RM_IHiter_Planning) · I Hiter (Harbin Institute of Technology) · 2020 · license: GPL-3.0 · commit `28f1cdb` of 2020-08-23 · [README notes](../repos/mengxiangbo-icra2020-rm-ihiter-planning.md)

## How it runs

1. `mrobot_gazebo/launch/navdemo.launch` starts Gazebo with `icra2020_new.world`, spawns `mrobot0` at (0.5, 0.5) m, then starts `nav_node`, `path_planning`, `trans_odom`, `dynamic_obstacle` and `qtros`.
2. `icra_nav/src/trans_odom.cpp` reads the TF `odom` to `base_footprint0` at up to 1000 Hz and publishes the pose as a `Twist` on `lidar_odom` (m, rad). This stands in for the real localization.
3. A left click on the map in `qtros/src/main_window.cpp` calls `qnode.send_goal()`. `trans_odom.cpp` receives `goal` and calls the service `start_end_srv`. The code of `qnode` was not shown.
4. `icra_nav/src/path_planning.cpp`: `Planning()` rebuilds the graph, applies penalty nodes from `punish_num`, and calls `GlobalPlanner::PlannerStart()` with the current position and the goal.
5. `findpath/global_planning.cpp` checks the 4 nodes nearest to start and to goal, links the unblocked ones, runs `SearchStep()` from `include/dstarlite.h`, then drops collinear points with `GetSimplePath()`.
6. `path_planning.cpp` converts the path to mm and sends it to two services: `path_srv` (served by `nav_node`) and `path_srv_obstacle` (served by `dynamic_obstacle`).
7. `src/navigation/navigation.cpp`: `GetLineCircle()` rounds corners into arcs. `NavLine()` and `NavCircle()` combine a trapezoidal speed profile along the path with PID across it; `NavRotation()` controls heading.
8. `icra_nav/src/nav_node.cpp` runs this at 100 Hz and publishes `cmd_vel` (m/s, rad/s), `path_number` and a map picture on `camera/image`.
9. `icra_nav/src/dynamic_obstacle.cpp` checks if `obstacle_position` (sent only in the two-robot demo) is within 400 mm of the current path segment. If so it calls `add_obstacle`, and `ChangePath()` in `path_planning.cpp` plans again.
10. On a real robot, `roborts_bringup/launch/base.launch` starts `roborts_base_node`. `roborts_base/chassis/chassis.cpp` turns `cmd_vel` into serial `cmd_chassis_speed` packets and publishes `odom`.

## Read in this order

| File | What is there |
|---|---|
| [`planning/src/mrobot_gazebo/launch/`](https://github.com/MengXiangBo/ICRA2020_RM_IHiter_Planning/tree/28f1cdb7957f913e2de9c9944caa0a9057488ab3/planning/src/mrobot_gazebo/launch) | `navdemo.launch` (one robot) and `navdemo1.launch` (two robots). Start here to see which nodes run. |
| [`planning/src/icra_nav/src/path_planning.cpp`](https://github.com/MengXiangBo/ICRA2020_RM_IHiter_Planning/blob/28f1cdb7957f913e2de9c9944caa0a9057488ab3/planning/src/icra_nav/src/path_planning.cpp) | Planner node: services `start_end_srv`, `c_start_end_srv`, `add_obstacle`; sends paths to the follower. |
| [`planning/src/icra_nav/include/Map.h`](https://github.com/MengXiangBo/ICRA2020_RM_IHiter_Planning/blob/28f1cdb7957f913e2de9c9944caa0a9057488ab3/planning/src/icra_nav/include/Map.h) | Field data in metres: waypoint coordinates, 9 obstacle centers and their half sizes. |
| [`planning/src/icra_nav/src/findpath/build_map.cpp`](https://github.com/MengXiangBo/ICRA2020_RM_IHiter_Planning/blob/28f1cdb7957f913e2de9c9944caa0a9057488ab3/planning/src/icra_nav/src/findpath/build_map.cpp) | 14 waypoints with a hand-written neighbor table, obstacle inflation, and the line collision test `IsBlocked()`. |
| [`planning/src/icra_nav/src/findpath/find_path.cpp`](https://github.com/MengXiangBo/ICRA2020_RM_IHiter_Planning/blob/28f1cdb7957f913e2de9c9944caa0a9057488ab3/planning/src/icra_nav/src/findpath/find_path.cpp) | `MapSearchNode`: Manhattan heuristic, and `GetCost()` with distance plus a turn penalty. |
| [`planning/src/icra_nav/include/dstarlite.h`](https://github.com/MengXiangBo/ICRA2020_RM_IHiter_Planning/blob/28f1cdb7957f913e2de9c9944caa0a9057488ab3/planning/src/icra_nav/include/dstarlite.h) | Template class `DStarliteSearch`: the D* Lite search and its open list. |
| [`planning/src/icra_nav/src/findpath/global_planning.cpp`](https://github.com/MengXiangBo/ICRA2020_RM_IHiter_Planning/blob/28f1cdb7957f913e2de9c9944caa0a9057488ab3/planning/src/icra_nav/src/findpath/global_planning.cpp) | `GlobalPlanner`: normal planning, planning around another robot's path (`CPlannerStart()`), and `PathBlocked()`. |
| [`planning/src/icra_nav/src/navigation/navigation.cpp`](https://github.com/MengXiangBo/ICRA2020_RM_IHiter_Planning/blob/28f1cdb7957f913e2de9c9944caa0a9057488ab3/planning/src/icra_nav/src/navigation/navigation.cpp) | `NavInfo`: corner arcs, speed profile, PID control, arrival checks. |
| [`planning/src/icra_nav/include/navigation.h`](https://github.com/MengXiangBo/ICRA2020_RM_IHiter_Planning/blob/28f1cdb7957f913e2de9c9944caa0a9057488ab3/planning/src/icra_nav/include/navigation.h) | Declares `NavInfo`. Not shown for this tour; speed, acceleration and output limits are not set in the .cpp, so look here. |
| [`planning/src/icra_nav/src/nav_node.cpp`](https://github.com/MengXiangBo/ICRA2020_RM_IHiter_Planning/blob/28f1cdb7957f913e2de9c9944caa0a9057488ab3/planning/src/icra_nav/src/nav_node.cpp) | Path follower node: topics, 100 Hz loop, and drawing of the path and robot. |
| [`planning/src/icra_nav/src/dynamic_obstacle.cpp`](https://github.com/MengXiangBo/ICRA2020_RM_IHiter_Planning/blob/28f1cdb7957f913e2de9c9944caa0a9057488ab3/planning/src/icra_nav/src/dynamic_obstacle.cpp) | Checks if a known obstacle blocks the current path segment and asks for a new plan. |
| [`planning/src/icra_nav/src/trans_odom.cpp`](https://github.com/MengXiangBo/ICRA2020_RM_IHiter_Planning/blob/28f1cdb7957f913e2de9c9944caa0a9057488ab3/planning/src/icra_nav/src/trans_odom.cpp) | Test node that gives simulated poses from TF. `trans_odom1.cpp` is the two-robot version. |
| [`planning/src/qtros/`](https://github.com/MengXiangBo/ICRA2020_RM_IHiter_Planning/tree/28f1cdb7957f913e2de9c9944caa0a9057488ab3/planning/src/qtros) | Qt window that shows the map and position and sends a goal on a mouse click. |
| [`planning/src/RoboRTS-ros/roborts_base/`](https://github.com/MengXiangBo/ICRA2020_RM_IHiter_Planning/tree/28f1cdb7957f913e2de9c9944caa0a9057488ab3/planning/src/RoboRTS-ros/roborts_base) | DJI RoboRTS driver: serial link to chassis and gimbal, plus referee system topics. |
| [`localization/`](https://github.com/MengXiangBo/ICRA2020_RM_IHiter_Planning/tree/28f1cdb7957f913e2de9c9944caa0a9057488ab3/localization) | Separate localization program. Per the README: `localization.cpp` (interface and main algorithm), `nnmap.cpp` (nearest map), `particle_filter.cpp` (particle filter), `test.cpp` (demo). Contents not shown. |
| [`planning/devel/`](https://github.com/MengXiangBo/ICRA2020_RM_IHiter_Planning/tree/28f1cdb7957f913e2de9c9944caa0a9057488ab3/planning/devel) | Committed catkin build output from the author's computer. Not source; skip it. |

## To run it on your robot

- Field: replace the data in `include/Map.h` and the `IndexX`, `IndexY` and `NeighborIndex` tables in `build_map.cpp`. Obstacle 4 is treated as a diamond by its index, and `ChangePath()` hard-codes 9 obstacles and 14 waypoints.
- Robot size: obstacles are inflated by 0.3 m in `PlannerInit()` in `global_planning.cpp`. The dynamic obstacle uses 0.3 m in `ChangePath()` and a 400 mm distance check in `dynamic_obstacle.cpp`.
- Localization: publish your pose as `geometry_msgs/Twist` on `lidar_odom` (x, y in m, yaw in `angular.z` in rad) in place of `trans_odom`. No shown file connects `localization/` to ROS.
- Goals: `trans_odom.cpp` also forwards `goal` to `start_end_srv`. If you remove this node, call the service from your own decision code with `flPathEndX` and `flPathEndY` in m.
- Gains: `PIDInit()` in `navigation.cpp` sets position P 40, I 0.01; heading P 6; obstacle P 1, I 0.1. Position errors are in mm. Tune them with the limits declared in `navigation.h`.
- Chassis: the follower commands x and y speed separately, so it needs an omnidirectional chassis. For a non-DJI controller, replace `chassis.cpp`, which sends mm/s and 0.1 deg/s units.
- Serial port: set `serial_port` in `roborts_base/config/roborts_base_parameter.yaml` (now `/dev/ttyACM0`). Device addresses and packet structs are in `roborts_sdk/protocol/protocol_define.h`.
- Paths and drawing: `nav_node.cpp` loads `../icra2020/src/icra_nav/map.png` and draws at 10 mm per pixel with a fixed height of 448 pixels. Change these for your workspace and map.

## Worth reusing

- `navigation.cpp` with `navigation.h`: line and arc path follower with a trapezoidal speed profile. The .cpp has no ROS calls; it takes points in mm and gives speeds in mm/s.
- `dstarlite.h`: header-only D* Lite template using only the standard library. Your node class must supply `id`, `obstacles`, `GetCost()`, `GoalDistanceEstimate()`, `IsGoal()` and `IsSameState()`.
- `MapSearchNode::GetCost()` in `find_path.cpp`: adds 0.8 per radian of turn to the distance in m, a simple way to prefer straighter paths on a waypoint graph.
- `roborts_sdk/protocol/` and `hardware/`: serial protocol with CRC16 header, CRC32 tail, acknowledgements and retries. Needs the `utilities/` folder and a matching embedded controller.
- `referee_system.cpp`: example of turning referee system packets into ROS topics. The packet layouts are from the 2019 RoboRTS code, so check them against your season's protocol.

## Watch out

- The README has the demos reversed. `navdemo.launch` spawns one robot and `TWO_ROBOTS` is already 0 in `trans_odom.cpp`; `navdemo1.launch` spawns the second robot that acts as the obstacle.
- Bug in `ChangePath()` in `path_planning.cpp`: the obstacle box uses `flObstacleX` for both x and y, so it is misplaced unless x equals y. The box is never removed, only overwritten, so later plans still use it.
- Memory bug: `ChangePath()` frees all nodes, then `UpdateVertexAnd()` (via `PlannerAddObstacle()`) reads the old `m_Start` pointer. Every request and replan rebuilds the graph, so D* Lite reuses its search only inside `CPlannerStart()`.
- Potential field avoidance is not active: `obf_pub.publish(msg)` is commented out in `dynamic_obstacle.cpp`. The obstacle position comes from simulation TF, not from lidar detection.
- Two-robot planning is unfinished: `C_Planning()` computes a path, but the main loop never checks `c_flag` or calls `c_client`. `CPlannerStart()` also ignores its `Velocity` argument.
- No pose timeout: `nav_node.cpp` keeps driving on the last pose if `lidar_odom` stops, and `chassis.cpp` has no `cmd_vel` timeout. Planner services always return `boSuccess = true`.
- In `navigation.cpp` the PID D term is always 0 (`pid.E - pid.E`). In `NavCircle()` the test `< 0.0001-5` is never true, so the obstacle integral is not cleared on arcs.
- `planning/devel/` holds build files with `/home/dengxin/icra2020` paths; delete it before `catkin_make`. The repository is GPL-3.0, and `fsa.h` has its own credit terms.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
