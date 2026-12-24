# tdt-nav-kit: 2D grid path planning modules for sentry, T-DT (Northeastern Univ., China) 2026

<!-- source: https://github.com/T-DT-Algorithm-2026/tdt-nav-kit -->
<!-- section: autonomy/planning-control -->
<!-- about: T-DT 2026 C++ sentry path planning on 2D grid maps: A*, kinodynamic A*, and minimum-snap smoothing with OSQP; the demo needs no ROS. -->

C++ source modules from T-DT for sentry navigation on 2D grid maps: A* and kinodynamic A* path search, then minimum-snap trajectory optimization (closed form, or OSQP with square safe corridors). It covers planning only, with one demo program that plans on a map image.

[Repository](https://github.com/T-DT-Algorithm-2026/tdt-nav-kit) · C++ · TDT (Northeastern University, China) · 2026 · license: MIT · last change 2026-12-04 · **[Code tour](../code-tours/t-dt-algorithm-2026-tdt-nav-kit.md)**

## What you need

- Compiler with C++11 support (tested with GCC 11.2.0)
- CMake
- Eigen3
- OSQP (README's system-wide install uses v1.0.0)
- OsqpEigen (README's system-wide install uses v0.11.0)
- OpenCV, only for the `main.cpp` demo (image loading and display)
- Test system: Ubuntu 22.04 on AMD 7735H at 4.2 GHz

## Build and run

1. Clone the repository and run `./scripts/setup.sh`. It installs dependencies, fetches the OSQP and OsqpEigen submodules, and builds them into `3rd/install`.
2. Install OpenCV yourself if you want the demo; the README says to install it separately.
3. Build the demo: `mkdir build && cd build && cmake .. && make -j4`.
4. Run `./play` from `build`. Green line: simplified search path. Blue boxes: corridors used by the optimizer. Red curve: final trajectory.
5. For your own project, add the needed sources from `src/YAstar` and `src/MinimumSnapOsqp`, using `main.cpp` and `doc/Usage.md` as the guide.

## Where things are

| Path | What is there |
|---|---|
| [`main.cpp`](https://github.com/T-DT-Algorithm-2026/tdt-nav-kit/blob/main/main.cpp) | Usage example: loads a map image, plans, and draws the result |
| [`doc/Usage.md`](https://github.com/T-DT-Algorithm-2026/tdt-nav-kit/blob/main/doc/Usage.md) | Usage guide |
| [`doc/Astar.md`](https://github.com/T-DT-Algorithm-2026/tdt-nav-kit/blob/main/doc/Astar.md) | Principles of the A* and kinodynamic A* planners |
| [`doc/MinimumSnap.md`](https://github.com/T-DT-Algorithm-2026/tdt-nav-kit/blob/main/doc/MinimumSnap.md) | Minimum-snap math model, solving, and collision handling |
| [`src/YAstar/yastar.hpp`](https://github.com/T-DT-Algorithm-2026/tdt-nav-kit/blob/main/src/YAstar/yastar.hpp) | Standard A* interface |
| [`src/YAstar/kinodynamicAstar.hpp`](https://github.com/T-DT-Algorithm-2026/tdt-nav-kit/blob/main/src/YAstar/kinodynamicAstar.hpp) | Kinodynamic A* interface |
| [`src/MinimumSnapOsqp/minimumSnap.hpp`](https://github.com/T-DT-Algorithm-2026/tdt-nav-kit/blob/main/src/MinimumSnapOsqp/minimumSnap.hpp) | Trajectory optimizer: closed-form or OSQP solver |
| [`src/MinimumSnapOsqp/sfcSquare.hpp`](https://github.com/T-DT-Algorithm-2026/tdt-nav-kit/blob/main/src/MinimumSnapOsqp/sfcSquare.hpp) | Square safe-corridor generation |
| [`scripts/setup.sh`](https://github.com/T-DT-Algorithm-2026/tdt-nav-kit/blob/main/scripts/setup.sh) | Dependency install and submodule build script |
| [`CMakeLists.txt`](https://github.com/T-DT-Algorithm-2026/tdt-nav-kit/blob/main/CMakeLists.txt) | Build configuration for the demo |
| [`images/`](https://github.com/T-DT-Algorithm-2026/tdt-nav-kit/tree/main/images) | Example maps and documentation pictures |

## Good to know

- RMUC 2026 map, 1000 searches, average / maximum: A* 5.4 / 14.8 ms, minimum snap 3.9 / 126.7 ms, cost map 1.6 / 3.6 ms, path simplification 0.03 / 0.12 ms. Allow for the 127 ms peak in a real-time loop.
- RMUC 2024 map, same settings, average / maximum: A* 7.6 / 21.8 ms, minimum snap 1.3 / 14.5 ms, cost map 1.6 / 6.9 ms.
- Benchmark settings: 560 x 300 grid at 0.05 m per cell, 4 obstacle mask layers, 6 optimizer iterations, corridor expansion up to 2.5 m, trajectory sampled every 0.1 s.
- Despite the name, the listed settings minimize jerk (3rd derivative) with 5th-order polynomials (6 coefficients). Time is normalized for numerical stability on long paths.
- For another robot, change at least maximum speed (3.0 m/s) and acceleration (1.0 m/s^2). Acceleration is listed only for time allocation, not as a constraint. Also check the map resolution and the obstacle cost function.
- By default the start speed is unconstrained and the final speed is 0 m/s. The benchmark sets both to 0 m/s.
- The README describes no localization, live mapping, path-tracking controller, or ROS wrapper. You must supply the grid map and the code that follows the trajectory.
- The README gives no timing for kinodynamic A* and no written results from a physical robot or match. It links one demo video, which was not reviewed for this note.
- MIT license. Dependencies have their own: OSQP Apache-2.0, OsqpEigen BSD-3-Clause, Eigen MPL 2.0.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
