# Unmanned Vehicle Mapping and Navigation Lab Manual (npurobocourse, TianbotMini, ROS 1)

<!-- source: https://github.com/cavayangtao/npurobocourse -->
<!-- section: learning/robotics-courses -->
<!-- about: Short ROS 1 lab handout on gmapping, amcl and move_base with a TianbotMini robot, from mapping to replaying saved waypoints. -->

An 8-page lab handout from the npurobocourse repository for a course on designing intelligent unmanned systems. It walks through 2D lidar mapping and navigation on a small TianbotMini robot with ROS 1. It is not about a RoboMaster robot, and the text names no author or season.

[Chinese PDF](https://raw.githubusercontent.com/cavayangtao/npurobocourse/main/%E8%AF%BE%E7%A8%8B%E6%A0%B7%E4%BE%8B/3.3_%E6%97%A0%E4%BA%BA%E8%BD%A6%E5%BB%BA%E5%9B%BE%E5%AF%BC%E8%88%AA%E5%AE%9E%E9%AA%8C%E6%89%8B%E5%86%8C.pdf) · [Repo](https://github.com/cavayangtao/npurobocourse) · 8 pages

## Key points

- Mapping uses gmapping, a 2D lidar SLAM package based on a particle filter. It needs /tf, /odom and /scan, and publishes the grid map on /map.
- Gmapping suits small indoor spaces: light computation, good accuracy and no need for a fast lidar. Memory is the limit: the manual estimates 16 MB per particle for a 200 x 200 m map at 5 cm resolution, so about 1.6 GB for 100 particles.
- Navigation pairs amcl (localization on a saved map) with move_base (planning). The global planner, navfn, finds the cheapest costmap path with Dijkstra or A*. The local planner samples velocities, simulates each path, scores them and picks the best.
- Mapping starts with three launch files from the tianbot_mini package, each in its own terminal: bringup.launch (robot driver), lidar.launch, then slam.launch, which opens RViz.
- You can map by keyboard driving, or click targets with the RViz 2D Nav Goal tool so the robot drives itself while it maps unknown areas. Then map_save.launch saves the result as map.pgm and map.yaml.
- To reuse waypoints, echo the goal topic while clicking in RViz and note the poses. Page 4 prints it as /movebase_simple_goal, but the page 8 command uses /move_base_simple/goal. Publish there with rostopic pub as a PoseStamped, with frame_id map and your own pose.
- For localization, it is best to put the robot at the spot where mapping began before starting amcl.launch. Then set its starting pose with the RViz 2D Pose Estimate tool.
- Costmap inflation and planner parameters can be tuned live with rqt, and the matching YAML files have explanatory comments. The TEB planner is named as an alternative, but the extracted text has no commands for it.

## Where to look

| Pages | Topic |
|---|---|
| 1 | How gmapping, move_base and amcl work |
| 2-3 | Launch commands and mapping with 2D Nav Goal |
| 4 | Recording goal poses, saving the map, starting live tuning |
| 5-6 | Inflation and planner parameters, YAML files |
| 7 | Localization with amcl and setting the initial pose |
| 8 | Command to publish a goal; TEB planner headings |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
