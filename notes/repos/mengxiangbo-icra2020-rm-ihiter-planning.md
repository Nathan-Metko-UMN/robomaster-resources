# I Hiter planning: 2D lidar localization and path planning, HIT, ICRA 2020 AI Challenge

<!-- source: https://github.com/MengXiangBo/ICRA2020_RM_IHiter_Planning -->
<!-- section: autonomy/ai-challenge -->
<!-- about: ICRA 2020 AI Challenge code from Harbin Institute of Technology: 2D lidar localization at about 1.5 ms per frame and D* Lite path planning in ROS Kinetic with a Gazebo demo. -->

C++ code from Harbin Institute of Technology's I Hiter team for the ICRA 2020 AI Challenge robots. One module finds the robot's pose on a known map from 2D lidar and odometry; the other plans and follows collision-free paths in ROS, with a Gazebo demo. It covers localization and planning only.

[Repository](https://github.com/MengXiangBo/ICRA2020_RM_IHiter_Planning) · C++ · I Hiter (Harbin Institute of Technology) · 2020 · license: GPL-3.0 · last change 2020-08-23 · **[Code tour](../code-tours/mengxiangbo-icra2020-rm-ihiter-planning.md)**

## What you need

- Ubuntu 16.04 (the tested system)
- ROS Kinetic with Gazebo, for planning
- RPLIDAR A2 lidar: 360 degree scan, up to 15 Hz, 8000 points/s
- Intel i7-6700HQ computer (used for the timings); all code runs on the CPU
- C++11 compiler; other versions are not guaranteed to build
- OpenCV 3.4.4 and Eigen 3.3.5 for localization; OpenCV 3 for planning
- PCL and Boost for localization (versions not stated)
- qt57creator-plugin-ros and glog, for planning
- Optional: MRPT, to record new simulated lidar and odometry data

## Build and run

1. Clone: `git clone https://github.com/MengXiangBo/ICRA2020_RM_IHiter_Planning.git Planning`
2. Build localization: `cd localization`, `mkdir build`, `cd build`, `cmake -DCMAKE_BUILD_TYPE=Release ..`, `make -j4`
3. Run the localization demo from the `bin` folder (`localization/bin/` in the file tree). A simulated dataset is in `localization/Dataset/20191218/`.
4. Build planning: from the repository root, `cd planning`, then `catkin_make`
5. Start the demo with moving obstacles: `roslaunch mrobot_gazebo navdemo.launch`
6. For the static demo, set `#define TWO_ROBOTS 0` in `trans_odom.cpp` (in the `icra_nav` package source) and rebuild
7. Start the static demo: `roslaunch mrobot_gazebo navdemo1.launch`

## Where things are

| Path | What is there |
|---|---|
| [`Readme.md`](https://github.com/MengXiangBo/ICRA2020_RM_IHiter_Planning/blob/master/Readme.md) | Chinese documentation: setup, algorithm explanation, data flow diagrams |
| [`localization/localization.h`](https://github.com/MengXiangBo/ICRA2020_RM_IHiter_Planning/blob/master/localization/localization.h) | Interface to call the localization algorithm |
| [`localization/particle_filter.cpp`](https://github.com/MengXiangBo/ICRA2020_RM_IHiter_Planning/blob/master/localization/particle_filter.cpp) | Particle filter for the initial pose and for recovery |
| [`localization/laser_map.h`](https://github.com/MengXiangBo/ICRA2020_RM_IHiter_Planning/blob/master/localization/laser_map.h) | Model that maps laser rays onto the map |
| [`localization/nnmap.h`](https://github.com/MengXiangBo/ICRA2020_RM_IHiter_Planning/blob/master/localization/nnmap.h) | Builds and handles the nearest-obstacle map |
| [`localization/test.cpp`](https://github.com/MengXiangBo/ICRA2020_RM_IHiter_Planning/blob/master/localization/test.cpp) | Main file of the localization demo |
| [`localization/Dataset/20191218/`](https://github.com/MengXiangBo/ICRA2020_RM_IHiter_Planning/tree/master/localization/Dataset/20191218) | Simulated lidar, odometry, ground truth and grid map |
| [`planning/src/icra_nav/`](https://github.com/MengXiangBo/ICRA2020_RM_IHiter_Planning/tree/master/planning/src/icra_nav) | Navigation package per the README: path search, motion control, obstacle avoidance nodes |
| [`planning/src/mrobot_gazebo/`](https://github.com/MengXiangBo/ICRA2020_RM_IHiter_Planning/tree/master/planning/src/mrobot_gazebo) | Simulation package per the README: launch files, robot URDF, arena worlds |
| [`planning/src/qtros/`](https://github.com/MengXiangBo/ICRA2020_RM_IHiter_Planning/tree/master/planning/src/qtros) | Qt visualization package per the README |
| [`planning/src/RoboRTS-ros/`](https://github.com/MengXiangBo/ICRA2020_RM_IHiter_Planning/tree/master/planning/src/RoboRTS-ros) | Official open-source RoboRTS interface per the README |

## Good to know

- Localization combines odometry with frame-to-frame ICP, local map ICP and global map matching. A particle filter sets the initial pose and takes over if the pose diverges. Laser points that do not fit the map are dropped, which removes moving objects.
- Reported localization error in simulation with added sensor noise: 8.1 cm RMSE, 7.3 cm mean absolute. Time per frame is given as about 1.5 ms in one section and 1.8 ms in another, on an i7-6700HQ.
- On the real field, a 5 minute patrol with obstacle avoidance off gave nearly overlapping paths and never triggered relocalization. The README also limits its overlap claim to slow driving without wheel slip on tile.
- The global planner is D* Lite over waypoints chosen on the map, with an added turning cost, then point removal and arc smoothing. One plan takes about 0.2 ms.
- The local planner uses an artificial potential field: obstacles closer than a set distance push the robot away from the reference path.
- With two robots, one is the master. The other treats the master's known path as a constraint and changes speed or replans if a collision is predicted.
- Motion control uses a trapezoidal speed profile with acceleration feedforward along the path and a PID with dead zone and limited integral across it. The README gives a 1 ms control period.
- Another arena would need a new prior map and new waypoints. The README does not explain how to make either, or how to deploy on a real robot.
- GPL-3.0 license. Created and last changed on 2020-08-23. Generated `planning/devel` files are committed, so a clean rebuild may be needed.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
