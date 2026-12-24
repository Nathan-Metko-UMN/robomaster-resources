# IRobot algorithm group training roadmap (Xidian University), v1.6, 2024

<!-- source: https://github.com/IRobot-Algorithm/GUIDE -->
<!-- section: team-admin/training -->
<!-- about: Training syllabus for new algorithm members from Xidian's IRobot team: Linux, C++, OpenCV, YOLO and ROS 2 basics, then deep learning, SLAM/Nav2 or robot arm tracks. -->

A reading and practice syllabus for new vision and algorithm members of the IRobot team at Xidian University. It covers shared basics, then three tracks: deep learning, SLAM and navigation, and robot arms. It is a document repository with no robot code.

[Repository](https://github.com/IRobot-Algorithm/GUIDE) · IRobot (Xidian University) · license: not stated · last change 2024-10-17

## What you need

- Ubuntu (version not stated)
- ROS 2; the linked tutorials are for Foxy
- C++ with CMake and gcc; basic Python and MATLAB
- OpenCV, Eigen, PyTorch, YOLO (YOLOv5 is the version named for backbone changes)
- G2O or Ceres for optimization
- Daheng industrial camera
- TensorRT, ONNX Runtime, OpenVINO or OpenCV dnn for C++ inference
- SLAM track: PCL, Nav2, a lidar, FAST-LIO, ORB-SLAM or VINS-Fusion
- Arm track: MoveIt, Gazebo, RViz

## Build and run

1. Common basics: Linux command line, C++ and CMake, classic OpenCV, linear algebra with Eigen, YOLO training on a custom dataset, camera calibration and PnP, Git, Markdown.
2. Engineering basics: ROS 2, TF2 concepts, Foxglove, Daheng camera, CAN and serial communication, GDB debugging, profiling with `gprof`.
3. Advanced basics: KF and EKF state estimation, optimization with G2O or Ceres, C++ design patterns, the standard library, concurrency with TBB and OpenMP, Docker.
4. Deep learning track: network basics in PyTorch, CNNs, detection networks, YOLO-pose keypoints, YOLOv5 backbone changes, loss design, quantization, pruning, distillation, C++ deployment.
5. SLAM track: Nav2 in simulation, A*, Dijkstra, TEB and DWA planners, AMCL, mapping with GMapping or Cartographer, LIO and VIO demos, then 2D navigation on a real robot.
6. SLAM track, later: model sentry decisions with the Nav2 behavior tree module, then study sensor fusion, IEKF, ESKF, IESKF, FAST-LIO and FAR Planner.
7. Arm track: URDF, Xacro and SDF models, forward and inverse kinematics, position, force and speed control, MoveIt, then path planning tests in Gazebo and RViz.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/IRobot-Algorithm/GUIDE/blob/main/README.md) | The full roadmap: version history, common basics, three specialist tracks, book, course and paper links |
| [`assets/`](https://github.com/IRobot-Algorithm/GUIDE/tree/main/assets) | Per the README, holds short guides on Foxglove, GDB, `gprof` profiling, Docker and CAN/serial communication; its contents were not listed |

## Good to know

- The README is a topic list, not a tutorial. Practice tasks are one-line prompts, with no schedule, grading or time estimates, so a team adopting it must add its own milestones.
- Many recommended books and videos are in Chinese (Bilibili courses, a Chinese SLAM textbook). English-friendly links include the ROS 2, TensorRT, ONNX Runtime, OpenVINO, TBB, OpenMP and CUDA documentation.
- The ROS 2 links target Foxy. The authors chose the Foxy version of one tutorial because it is more detailed than the Humble version, so check commands against the distribution you use.
- The arm track is the shortest and was added last, in v1.6 (2024-09-07). It names a 12-lecture Guyueju ROS arm course and links Shenlan Academy material on Baidu Netdisk, which may be hard to access from outside China.
- Vision Transformers are listed for study, but the README says the team does not yet use them in competition.
- Suggested research topics include tracking for pose estimation, semantic segmentation and depth estimation for the radar station and sentry, and reinforcement learning for control and decisions.
- The README spells the guide folder two ways, `assets` and `asserts`. The folder in the repository is `assets/`.
- No license is stated. The last repository change was 2024-10-17.

## Known problems and fixes

- **Where to learn CAN and serial communication?** A communication guide was added to the repository: a Markdown file with a Chinese name meaning "communication", in the folder the reply calls "assert". The thread also links a WeChat article. ([issue 7](https://github.com/IRobot-Algorithm/GUIDE/issues/7))
- **Which tools help with common build and run problems such as segfaults and missing libraries?** A member planned to document gdb for debugging, ldd to see which libraries a binary links to, and c++filt for undefined symbols. The thread does not show the finished text. ([issue 12](https://github.com/IRobot-Algorithm/GUIDE/issues/12))
- **Which simulation tools do members suggest for robot arms and reinforcement learning?** Members' opinions, not tested results. Arm: ros2_control, MoveIt and ikfast; the hard part of ikfast is its configuration, and rviz plus Gazebo is enough to check its solutions. RL: Isaac Lab trains fast with parallel simulation, but had little ecosystem in 2024. ([issue 21](https://github.com/IRobot-Algorithm/GUIDE/issues/21))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
