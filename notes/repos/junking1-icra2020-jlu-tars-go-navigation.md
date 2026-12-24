# TARS_GO Navigation: RoboRTS path planning for ICRA 2020 AI Challenge (Jilin University)

<!-- source: https://github.com/Junking1/ICRA2020-JLU-TARS_GO-Navigation -->
<!-- section: autonomy/ai-challenge -->
<!-- about: Jilin University's ICRA 2020 AI Challenge navigation code for RoboRTS, with A* global planning, a TEB local planner and penalty zones marked in the costmap. -->

Navigation code for an autonomous robot in the ICRA 2020 AI Challenge, by the TARS_GO team of Jilin University. It is a modified copy of DJI's RoboRTS ROS stack: A* global planning, a TEB local planner, and a costmap that marks penalty zones as obstacles.

[Repository](https://github.com/Junking1/ICRA2020-JLU-TARS_GO-Navigation) · C++ · TARS Go (Jilin University) · 2020 · license: see repository · last change 2020-08-27

## What you need

- RoboRTS environment (DJI's ROS stack); no version given
- ROS with catkin (`catkin_make`); no ROS or Ubuntu version given
- C++ compiler
- Libraries implied by the CMake find modules: Eigen3, Protobuf, Glog
- g2o, named in the README as the optimizer behind TEB

## Build and run

1. Set up a working RoboRTS workspace first. The README gives no steps for this.
2. Replace the matching RoboRTS files with the files from this repository.
3. Open a terminal in the workspace root and run `catkin_make`.
4. Run `source devel/setup.bash`.
5. Start the stack with `roslaunch roborts_bringup roborts_stage.launch`, or another launch file such as `roborts.launch`.
6. Start a decision node with `rosrun roborts_decision behavior_test_node`, or run your own node.

## Where things are

| Path | What is there |
|---|---|
| [`roborts_costmap/src/obstacle_layer.cpp`](https://github.com/Junking1/ICRA2020-JLU-TARS_GO-Navigation/blob/master/roborts_costmap/src/obstacle_layer.cpp) | Main change: added function that sets penalty zones in the obstacle layer |
| [`roborts_costmap/include/costmap/obstacle_layer.h`](https://github.com/Junking1/ICRA2020-JLU-TARS_GO-Navigation/blob/master/roborts_costmap/include/costmap/obstacle_layer.h) | Header for the changed obstacle layer |
| [`roborts_costmap/config/`](https://github.com/Junking1/ICRA2020-JLU-TARS_GO-Navigation/tree/master/roborts_costmap/config) | Costmap settings for decision, global planning and local planning, plus inflation, obstacle and static layers |
| [`roborts_planning/`](https://github.com/Junking1/ICRA2020-JLU-TARS_GO-Navigation/tree/master/roborts_planning) | Path planning package (79 files): A* global planner and TEB local planner with tuned parameters |
| [`roborts_bringup/launch/`](https://github.com/Junking1/ICRA2020-JLU-TARS_GO-Navigation/tree/master/roborts_bringup/launch) | Launch files, including `roborts.launch`, `roborts_stage.launch` and `mapping.launch` |
| [`roborts_bringup/maps/`](https://github.com/Junking1/ICRA2020-JLU-TARS_GO-Navigation/tree/master/roborts_bringup/maps) | ICRA 2018 and 2019 field maps; the README says the maps were replaced |
| [`roborts_bringup/rviz/`](https://github.com/Junking1/ICRA2020-JLU-TARS_GO-Navigation/tree/master/roborts_bringup/rviz) | RViz layouts: `roborts.rviz` with changed topic subscriptions, and `teb_test.rviz` |
| [`roborts_localization/amcl/`](https://github.com/Junking1/ICRA2020-JLU-TARS_GO-Navigation/tree/master/roborts_localization/amcl) | AMCL particle filter localization with laser and odometry sensor models |
| [`roborts_decision/`](https://github.com/Junking1/ICRA2020-JLU-TARS_GO-Navigation/tree/master/roborts_decision) | Behavior tree code, example behaviors and `behavior_test.cpp` |
| [`roborts_base/`](https://github.com/Junking1/ICRA2020-JLU-TARS_GO-Navigation/tree/master/roborts_base) | Chassis, gimbal and referee system interface with the serial SDK |

## Good to know

- The README reports a global planning rate of 3 times per second on the static map. It does not name the computer used or give speed, accuracy or success-rate figures.
- Penalty zones are handled by giving their costmap cells the lethal obstacle cost and refreshing them continuously. The A* planner then routes around them as if they were static obstacles.
- Work is split by planner: A* covers static obstacles and penalty zones; TEB covers moving obstacles and narrow gaps.
- The static map layer is loaded once, while the obstacle layer refreshes continuously.
- The TEB planner uses the LINE model, which the README says was chosen along with tuned parameters. Recheck the model and parameters for a robot of a different size or shape.
- The file list shows maps and simulation worlds for ICRA 2018 and 2019 only. No file is named for the 2020 field, so another field needs its own map.
- The README does not list robot hardware, lidar or camera models, onboard computer, or dependency versions. Setup depends on having RoboRTS working already.
- The repository was created on 2020-08-26 and last changed on 2020-08-27, so expect no maintenance.
- GitHub does not recognize the license as a standard one (NOASSERTION). Read `license.txt` before reusing code.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
