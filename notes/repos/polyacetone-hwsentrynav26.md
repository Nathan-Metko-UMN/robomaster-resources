# HWSentryNav26: ROS 2 navigation for a wheel-legged sentry, Zhejiang University, 2026

<!-- source: https://github.com/Polyacetone/HWSentryNav26 -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Jazzy navigation stack for a wheel-legged sentry, with GLIM-based lidar odometry, terrain-aware planning and custom MPC, by Zhejiang University's Hello World team (2026). -->

ROS 2 navigation framework that Zhejiang University's Hello World team used on its wheel-legged sentry in RoboMaster 2026. It covers lidar odometry, offline mapping, terrain-aware path planning, moving-obstacle prediction and model predictive control (MPC).

[Repository](https://github.com/Polyacetone/HWSentryNav26) · C++ · Hello World (Zhejiang University) · 2026 · license: MIT · last change 2026-08-14 · **[Code tour](../code-tours/polyacetone-hwsentrynav26.md)**

## What you need

- Ubuntu 24.04 LTS (recommended)
- ROS 2 Jazzy
- Livox Mid-360 lidar (one unit, per the index entry)
- Fast CPU: the index entry cites an Ultra 9 NUC
- GTSAM 4.3a0, built from source
- gtsam_points v1.2.0, built from source with CUDA off
- HWSentryCommon26 (packages `interfaces` and `common_libs`)
- Eigen3, OpenCV, PCL, Asio, Boost, MsgPack (apt)
- Optional Python packages for the scripts in `utils/py`, e.g. numpy, open3d, numba, mcap, cadquery

## Build and run

1. Install Ubuntu 24.04 and ROS 2 Jazzy.
2. Run `sudo apt install libeigen3-dev libopencv-dev ros-jazzy-cv-bridge libpcl-dev ros-jazzy-pcl-ros libasio-dev ros-jazzy-asio-cmake-module libboost-all-dev libmsgpack-cxx-dev`.
3. Run `sudo apt install libomp-dev libmetis-dev libfmt-dev libspdlog-dev` for GTSAM.
4. Clone `https://github.com/borglab/gtsam`, check out `4.3a0`, then build and install in Release mode with the CMake flags in `README.md` (TBB off, system Eigen on, march=native off).
5. Clone `https://github.com/koide3/gtsam_points`, check out `v1.2.0`, then build and install with `-DBUILD_WITH_CUDA=OFF -DCMAKE_BUILD_TYPE=Release -DBUILD_WITH_MARCH_NATIVE=OFF`.
6. Clone `https://github.com/Polyacetone/HWSentryCommon26` and `https://github.com/Polyacetone/HWSentryNav26` into one workspace, e.g. `~/hwsentry_ws`.
7. In the workspace root, run `colcon build --symlink-install --cmake-args -DCMAKE_BUILD_TYPE=Release`.
8. To try it without a robot, follow `DEMO.md`. For a real robot, follow `DEPLOY.md`. The README itself gives no launch commands.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Polyacetone/HWSentryNav26/blob/main/README.md) | Feature overview, dependencies and build commands |
| [`DEMO.md`](https://github.com/Polyacetone/HWSentryNav26/blob/main/DEMO.md) | How to try the system without a robot |
| [`DEPLOY.md`](https://github.com/Polyacetone/HWSentryNav26/blob/main/DEPLOY.md) | Deployment on a real robot |
| [`DESIGN.md`](https://github.com/Polyacetone/HWSentryNav26/blob/main/DESIGN.md) | Architecture and design details |
| [`TUTORIAL.md`](https://github.com/Polyacetone/HWSentryNav26/blob/main/TUTORIAL.md) | Navigation guide for beginners, explaining the ideas behind the system |
| [`small_glim/`](https://github.com/Polyacetone/HWSentryNav26/tree/main/small_glim) | By its name, the team's customized version of the GLIM SLAM framework |
| [`odom_localizer/`](https://github.com/Polyacetone/HWSentryNav26/tree/main/odom_localizer) | By its name, odometry and localization |
| [`nav_executor/`](https://github.com/Polyacetone/HWSentryNav26/tree/main/nav_executor) | By its name, navigation execution; a likely first place to look for the planner, state machine and MPC |
| [`map_server/`](https://github.com/Polyacetone/HWSentryNav26/tree/main/map_server) | By its name, map serving |
| [`mid360_driver/`](https://github.com/Polyacetone/HWSentryNav26/tree/main/mid360_driver) | By its name, the driver for the Mid-360 lidar |
| [`utils/`](https://github.com/Polyacetone/HWSentryNav26/tree/main/utils) | Utilities, including Python scripts in `utils/py` |

## Good to know

- Odometry is customized from GLIM. It optimizes a sliding window of past poses together, so that it can survive hard impacts and rollovers.
- Planning runs in stages: spatial A* picks the terrain corridor, kinodynamic A* searches in it, MINCO smooths the path with quintic polynomials, then a speed profile is solved. Step crossings are marked along the path.
- The MPC uses a chassis model identified offline from recorded command and response data, scheduled on chassis height. Another robot would likely need its own recordings and identification. The FDDP solver is the team's own.
- The team wrote its own flat state machine instead of using Navigation2 behavior trees, so Nav2 plugins and tree files should not be expected to drop in.
- Moving obstacles are clustered from lidar point differences, tracked with a Kalman filter and extrapolated into time-aligned cost maps that the MPC uses to avoid them early.
- An offline optimizer builds a globally consistent map with loop closure and removes moving objects by ray casting. The resulting point cloud is used for localization and dynamic-object detection.
- The index entry says the stack is CPU-heavy, and that steps were fairly stable in tests while ramp jumps were not. The README text gives no benchmark figures.
- The authors say other sentry chassis types can use it with small changes, but the README does not list those changes. This note is based on the README and file list only; the linked guides were not read.
- MIT license. The README is in Chinese. The build fails without the separate HWSentryCommon26 repository, whose license was not checked here.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
