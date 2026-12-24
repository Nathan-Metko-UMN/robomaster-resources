# ICRA2019: RoboRTS-based AI Challenge code and proposal, Kinetic Robotics, 2019

<!-- source: https://github.com/yikangGu/ICRA2019 -->
<!-- section: autonomy/ai-challenge -->
<!-- about: Kinetic Robotics' ICRA 2019 AI Challenge workspace: DJI RoboRTS on ROS Kinetic with Python demos, beginner notes in Chinese and a 19-page English proposal. -->

ROS workspace for the ICRA 2019 RoboMaster AI Challenge by Kinetic Robotics (Dongguan University of Technology and National Chung Cheng University). It pairs a pinned copy of DJI RoboRTS with short Python demos for navigation, base control, armor detection and shooting. The simulator is only an early prototype.

[Repository](https://github.com/yikangGu/ICRA2019) · C++ · Kinetic Robotics (Dongguan University of Technology and National Chung Cheng University) · 2019 · license: not stated · last change 2019-04-18 · **[Code tour](../code-tours/yikanggu-icra2019.md)**

## What you need

- Ubuntu 16.04 LTS
- ROS Kinetic, full desktop install
- RoboRTS at commit `f43ac5f...` (README says it is not the latest version)
- ROS Kinetic packages: opencv3, cv-bridge, image-transport, stage-ros, map-server, laser-geometry
- ROS Kinetic packages: interactive-markers, tf, pcl, libg2o, rplidar-ros, rviz
- System packages: protobuf-compiler, libprotobuf-dev, libsuitesparse-dev, libgoogle-glog-dev

## Build and run

1. Install the ROS Kinetic full desktop version on Ubuntu 16.04.
2. Install the RoboRTS dependencies with the `sudo apt-get install -y` command in `README.md`.
3. Clone and enter the workspace: `git clone https://github.com/yikangGu/ICRA2019.git && cd ICRA2019/Ros`
4. Build and load it: `catkin_make`, then `source devel/setup.bash`
5. Start the Stage simulation: `roslaunch roborts_bringup roborts_stage.launch`
6. In a second sourced terminal, run the navigation demo: `roscd nav_demo/src`, then `python nav_test.py`
7. Enter a goal when asked; the README suggests x, y = 7.5, 4.5.
8. Optional: run `rosrun rqt_graph rqt_graph` to see how the nodes connect.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/yikangGu/ICRA2019/blob/master/README.md) | Setup, build commands and navigation example, in Chinese |
| `Docs/README.md` | Beginner tutorial for ROS and RoboRTS, in Chinese |
| [`Ros/`](https://github.com/yikangGu/ICRA2019/tree/master/Ros) | Catkin workspace; run `catkin_make` here |
| `Ros/src/map_demo` | Early prototype of an ICRA 2019 simulator in ROS |
| [`Technical Proposal/`](https://github.com/yikangGu/ICRA2019/tree/master/Technical%20Proposal) | Technical proposal folder; the index describes a 19-page proposal in English |
| [`Technical Report/`](https://github.com/yikangGu/ICRA2019/tree/master/Technical%20Report) | Technical report folder; contents not described in the README |

## Good to know

- The Python demos mostly call the nodes, services and actions that DJI already provides in RoboRTS. Treat them as usage examples, not new algorithms.
- The 19-page English proposal covers parts, chassis control, AMCL localization, A* and TEB planning, and a behavior tree, so it is the easiest entry point without Chinese.
- `nav_test.py` takes a typed goal. Patrolling between fixed points is not included; the README suggests editing the script to add it.
- The simulator idea: process the global planner map with OpenCV and flag lidar points that conflict with the original map as possible enemies.
- A Pygame or other interface and reinforcement learning training are described as later steps for the simulator, not as finished work.
- The README gives no steps for running on a real robot: no wiring, main controller firmware, camera calibration or onboard computer model.
- The README reports no measured results for navigation, detection or shooting.
- No license is stated, so reuse terms are unclear. Ask the author before copying code.
- Last change was 2019-04-18, and setup is documented only for Ubuntu 16.04 and ROS Kinetic. Expect porting work on newer systems.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
