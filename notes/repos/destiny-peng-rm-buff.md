# rm_buff: power rune 3D motion fitting and ballistic solver, HERO (HIT Weihai), 2026

<!-- source: https://github.com/Destiny-Peng/rm_buff -->
<!-- section: vision/energy-rune -->
<!-- about: ROS 2 Humble power rune back end from HERO (HIT Weihai) with RANSAC and Ceres 3D circle fitting, an RK4 ballistic solver and a simulated test setup; no detector included. -->

ROS 2 back end for shooting the power rune, by the vision group of team HERO, Harbin Institute of Technology, Weihai. It fits the rune's 3D circle from noisy observations, predicts its motion, and computes gimbal pitch and yaw with air drag. The camera and detection code was removed.

[Repository](https://github.com/Destiny-Peng/rm_buff) · C++ · HERO (Harbin Institute of Technology, Weihai) · 2026 · license: not stated · last change 2026-04-09 · **[Code tour](../code-tours/destiny-peng-rm-buff.md)**

## What you need

- ROS 2 Humble with `colcon`
- Ceres (nonlinear fitting)
- Eigen
- `tf2_ros`
- `rviz2` for visualization
- Your own vision node that publishes `FanArmors` messages
- An embedded controller on a serial link that supplies gimbal pose (a virtual serial port is included for testing)

## Build and run

1. Put the repository in a ROS 2 Humble workspace and run `colcon build --symlink-install` from the workspace root.
2. In each terminal, run `source install/setup.bash`.
3. Terminal 1, virtual serial link: `ros2 run usart virtual_serialport`
4. Terminal 2, simulated rune test stream: `ros2 launch buff virtual_rune_launch.py`
5. Terminal 3, main program: `ros2 launch buff rune_launch.py`
6. Open `rviz2` and load `rune.rviz` from the repository root to see observed points and solver output.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Destiny-Peng/rm_buff/blob/main/README.md) | Overview, node diagram and run commands (Chinese) |
| `buff/README.md` | Details of the motion fitting, prediction and ballistics |
| `buff/include/kinematic/optimization/ceres_costfunc.hpp` | Ceres cost functions: point-on-plane constraint and distance residual after projection |
| `buff/src/utils/ballistic_solver.cpp` | RK4 trajectory solver |
| [`buff/`](https://github.com/Destiny-Peng/rm_buff/tree/main/buff) | Also holds the two main nodes, `rune_modeling.cpp` (filter and fit) and `rune_fire_controller.cpp` (delay compensation and aiming) |
| `usart/README.md` | Serial communication and time synchronization |
| [`usart/`](https://github.com/Destiny-Peng/rm_buff/tree/main/usart) | Serial node between onboard computer and embedded controller, plus the virtual serial port |
| [`interfaces/`](https://github.com/Destiny-Peng/rm_buff/tree/main/interfaces) | ROS 2 message and service definitions |
| [`config/`](https://github.com/Destiny-Peng/rm_buff/tree/main/config) | Configuration folder; contents not described in the main README |
| [`rune.rviz`](https://github.com/Destiny-Peng/rm_buff/blob/main/rune.rviz) | RViz layout for solver output and observed points |

## Good to know

- There is no detector. You must supply a vision node that sends 2D/3D rune observations as `FanArmors` messages.
- Fitting has two stages: RANSAC rejects outliers, then Ceres fits a constrained 3D circle using the cost `ConstrainedCircle3DFittingCost`.
- The ballistic solver integrates the trajectory with fourth-order Runge-Kutta (RK4), including gravity and air drag.
- Data flow: `rune_modeling` passes its result to `rune_fire_controller` through the `RuneFire` service. The controller reads gimbal pose from `Readpack` and sends pitch and yaw targets in `Sendpack`.
- For another robot, expect to match the `Readpack` and `Sendpack` serial data to your embedded controller and to check the TF frames. The main README does not give the packet layout.
- The main README gives no hit rate, fitting error, solve time or match results, so accuracy has to be measured by the user.
- The main README has no dependency install steps, no library versions, and no list of parameters to tune.
- The solving approach is credited to a RoboMaster forum article on 2024 power rune recognition and angle fitting: https://bbs.robomaster.com/article/371982
- No license is stated. The README only says the project is meant for exchange and learning within the RoboMaster community, so ask the authors about reuse terms.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
