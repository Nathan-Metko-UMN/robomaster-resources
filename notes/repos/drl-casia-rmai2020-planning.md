# RMAI2020-Planning: ROS path planning for the 2020 AI Challenge, Team Neurons (CASIA)

<!-- source: https://github.com/DRL-CASIA/RMAI2020-Planning -->
<!-- section: autonomy/ai-challenge -->
<!-- about: ROS Melodic A* and TEB path planning from Team Neurons' 2020 AI Challenge robots, with extra costmap layers for moving robots and the lidar's rear blind spot. -->

ROS Melodic global (A*) and local (TEB) path planning for the autonomous infantry robots Team Neurons (Institute of Automation, Chinese Academy of Sciences) ran in the RoboMaster AI Challenge. It adds costmap layers for moving robots and the lidar's rear blind spot. Shown in simulation and on real robots.

[Repository](https://github.com/DRL-CASIA/RMAI2020-Planning) · C++ · Neurons (Institute of Automation, Chinese Academy of Sciences) · 2020 · license: MIT · last change 2021-01-14

## What you need

- NVIDIA Jetson Xavier
- Ubuntu 18.04 with ROS Melodic
- Slamtec RPLIDAR A3 single-line lidar
- Daheng MER-U3-L series industrial camera (part of the team's robot)
- Rear USB wide-angle camera (part of the team's robot)
- ROS packages: stage-ros, map-server, rplidar-ros, laser-geometry, tf, pcl, cv-bridge, image-transport, interactive-markers, rviz
- g2o (`ros-melodic-libg2o`) and SuiteSparse
- protobuf compiler and library, glog
- cmake

## Build and run

1. Install the packages in the README's `apt-get` list (ROS Melodic packages, protobuf, SuiteSparse, glog). Retype it as one line: a space after one backslash and a trailing backslash can break the pasted command.
2. Create a workspace: `mkdir -p robo_ws/src`, then `cd robo_ws/src`.
3. Clone the code. The README uses `git clone https://github.com/DRL-CASIA/Planning.git`; this repository's own address is `https://github.com/DRL-CASIA/RMAI2020-Planning`.
4. Go back to the workspace root with `cd ..` and build with `catkin_make`.
5. Load the environment: `source devel/setup.bash`.
6. Start the Stage simulation: `roslaunch roborts_bringup roborts_stage.launch`.
7. In a second terminal, load the environment again and start the decision node: `rosrun roborts_decision sel_behavior_node`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/DRL-CASIA/RMAI2020-Planning/blob/master/README.md) | Chinese documentation: features, demo pictures, install steps, file tree, theory |
| [`src/`](https://github.com/DRL-CASIA/RMAI2020-Planning/tree/master/src) | Source code; the README's file tree shows the two packages below, exact nesting not confirmed |
| `roborts_costmap/config/` | Costmap settings for decision, global and local planning, plus one parameter file per layer |
| `roborts_costmap/src/dynamic_obstacle_layer.cpp` | Layer that enlarges moving obstacles to nearly real robot size |
| `roborts_costmap/src/local_static_layer.cpp` | Layer that adds the static map only where the lidar cannot see |
| `roborts_costmap/src/friend_layer.cpp` | Layer for teammate positions |
| `roborts_costmap/src/detection_layer.cpp` | Detection layer; its settings are in `detection_layer_config.prototxt` |
| `roborts_planning/global_planner/a_star_planner/` | A* global planning algorithm |
| `roborts_planning/local_planner/timed_elastic_band/` | TEB local planning algorithm |
| `roborts_planning/local_planner/config/` | Local planner configuration |
| `roborts_planning/local_planner/README.md` | Separate README for the local planner |

## Good to know

- Narrow lanes: lidar outlines of moving robots are smaller than the real robots. The code clusters their points, estimates each center and adds simulated points at true robot size before the inflation layer.
- Reversing: without a rear sensor, the local costmap takes static map data only for the area the lidar cannot see. Adding the whole static map could block narrow lanes when localization drifts.
- Robots behind: teammate and enemy positions, received by communication or from sentry sensing, enter the costmap when they are behind the robot. This needs a source for those positions.
- The global planner is set to 5 Hz, half the local planner's rate. A* uses Chebyshev distance as its heuristic.
- TEB optimizes the path with g2o under waypoint, obstacle, speed, acceleration, kinematic and shortest-path constraints, and outputs target velocity and acceleration.
- The run commands use `roborts_bringup` and `roborts_decision`, but the README's file tree lists only `roborts_costmap` and `roborts_planning`. Check `src/` for them; you may need the wider RoboRTS code.
- For another robot, expect to review the obstacle size in the dynamic obstacle layer, the lidar blind area, the arena map and the planner limits. The README does not explain the parameters.
- The README shows before-and-after pictures but gives no measured success rate, position error or computing load. It also has no steps for starting the code on a real robot.
- MIT license. Last change January 2021; the stated platform is Ubuntu 18.04 with ROS Melodic (ROS 1), and no ROS 2 version is mentioned.

## Known problems and fixes

- **Build error: roborts_msgs/GlobalPlannerActionGoal.h: No such file or directory (also issue 2)** Generate the messages first, then build everything: catkin_make --pkg roborts_msgs, then catkin_make. Issue 2 points to this answer. Suggested, not confirmed. ([issue 3](https://github.com/DRL-CASIA/RMAI2020-Planning/issues/3))
- **Compile errors about the abs() data type in a_star_planner.cpp** Add an int cast inside abs(), i.e. abs(int(...)), at lines 86, 244 and 245 of a_star_planner.cpp. Reported by one user. ([issue 2](https://github.com/DRL-CASIA/RMAI2020-Planning/issues/2))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
