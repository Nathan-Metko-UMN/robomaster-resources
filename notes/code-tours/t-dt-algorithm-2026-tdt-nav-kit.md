# Code tour: tdt-nav-kit: A*, kinodynamic A* and minimum-snap planning in C++, T-DT 2026 sentry

<!-- source: https://github.com/T-DT-Algorithm-2026/tdt-nav-kit -->
<!-- section: autonomy/planning-control -->
<!-- about: C++ library that plans sentry paths on a 2D grid map with A* or kinodynamic A* and smooths them with minimum snap, with an OpenCV demo and no ROS. -->

C++ planning library for 2D grid maps, written for the T-DT sentry. It finds a path, simplifies it and smooths it into a curve. It runs on a Linux PC (README: Ubuntu 22.04) without ROS. The algorithms and an OpenCV demo are there; localization, path following and robot communication are not.

[Repository](https://github.com/T-DT-Algorithm-2026/tdt-nav-kit) · TDT (Northeastern University, China) · 2026 · license: MIT · commit `b85e90d` of 2026-12-04 · [README notes](../repos/t-dt-algorithm-2026-tdt-nav-kit.md)

## How it runs

1. `main.cpp`: `main()` runs `testKastar()`, `testSpeed()`, six fixed `test()` cases, then 1000 random start and goal pairs on a 28 x 15 m field, and prints average and maximum times.
2. `main.cpp`: `test()` loads `../images/rmuc2025.png` in grayscale (0 = obstacle), flips world y into image rows, and sets up `YAstar` with 0.05 m cells and 4 mask layers.
3. `src/YAstar/yastar.hpp`: `setCostField()` stores the obstacle penalty `0.5 / (0.1 + x)`, with x in meters to the nearest obstacle, added to a base cost of 1. `initCostMap()` then builds the cost map, by default with a fast distance field.
4. `src/YAstar/yastar.cpp`: `search()` runs A* over 8 neighbors with a straight-line distance heuristic. It takes and returns points in meters.
5. `src/YAstar/yastar.cpp`: `simplifyPath()` drops points within 0.1 m of a line, then `simplifyPathHypot()` skips points wherever the direct line is free of obstacles.
6. `src/MinimumSnapOsqp/minimumSnap.cpp`: `solve()` validates the `SolveInput`, gets segment times from `trapezoidalTimeAllocation()` if none were given, and selects the closed-form or OSQP backend.
7. `src/MinimumSnapOsqp/sfcSquare.cpp`: for `OSQPCorridor`, `SfcSquare` grows a free box around each waypoint, limited by `setMaxCorridorRange()` (2.5 m in the demo). The boxes limit where the curve may pass at each waypoint.
8. `src/MinimumSnapOsqp/minimumSnap.cpp`: `iterate()` solves, samples and collision-checks each segment. On a hit it alternates midpoints with smaller boxes (OSQP) or 20% shorter segment times (closed form), until the round or time limit.
9. `main.cpp`: `SolveOutput` returns `path`, `corridor`, `iter`, `time`, `success` and `failure`. The demo draws the simplified path, boxes and final curve in a window.
10. `src/YAstar/kinodynamicAstar.cpp`: the alternative `KinodynamicAstar::search()` searches position and velocity together, joins the goal at zero speed with a cubic curve, and returns timed samples with velocity and acceleration.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/T-DT-Algorithm-2026/tdt-nav-kit/blob/b85e90df6dda5dba9345fde92122e0e5337b8b24/README.md) | Setup commands, demo parameter table and timing results (in Chinese) |
| [`main.cpp`](https://github.com/T-DT-Algorithm-2026/tdt-nav-kit/blob/b85e90df6dda5dba9345fde92122e0e5337b8b24/main.cpp) | Demo and tests; `test()` is the shortest full example of the pipeline |
| [`src/YAstar/yastar.hpp`](https://github.com/T-DT-Algorithm-2026/tdt-nav-kit/blob/b85e90df6dda5dba9345fde92122e0e5337b8b24/src/YAstar/yastar.hpp) | `YAstar` and `Mask` interfaces: maps, timed obstacle masks, cost field, search, path tools |
| [`src/YAstar/yastar.cpp`](https://github.com/T-DT-Algorithm-2026/tdt-nav-kit/blob/b85e90df6dda5dba9345fde92122e0e5337b8b24/src/YAstar/yastar.cpp) | A* search, mask bit layers, line collision check, path simplification, coordinate conversion |
| [`src/MinimumSnapOsqp/minimumSnap.hpp`](https://github.com/T-DT-Algorithm-2026/tdt-nav-kit/blob/b85e90df6dda5dba9345fde92122e0e5337b8b24/src/MinimumSnapOsqp/minimumSnap.hpp) | `MinimumSnap` interface: `SolveInput`, `SolveOutput`, `Backend` choices and `Failure` codes |
| [`src/MinimumSnapOsqp/minimumSnap.cpp`](https://github.com/T-DT-Algorithm-2026/tdt-nav-kit/blob/b85e90df6dda5dba9345fde92122e0e5337b8b24/src/MinimumSnapOsqp/minimumSnap.cpp) | Time allocation, matrix building, both solvers and the collision repair loop |
| [`src/MinimumSnapOsqp/sfcSquare.hpp`](https://github.com/T-DT-Algorithm-2026/tdt-nav-kit/blob/b85e90df6dda5dba9345fde92122e0e5337b8b24/src/MinimumSnapOsqp/sfcSquare.hpp) | `SfcSquare` interface: free boxes around waypoints |
| [`src/MinimumSnapOsqp/sfcSquare.cpp`](https://github.com/T-DT-Algorithm-2026/tdt-nav-kit/blob/b85e90df6dda5dba9345fde92122e0e5337b8b24/src/MinimumSnapOsqp/sfcSquare.cpp) | Box growth, box shrinking and obstacle inflation |
| [`src/YAstar/kinodynamicAstar.hpp`](https://github.com/T-DT-Algorithm-2026/tdt-nav-kit/blob/b85e90df6dda5dba9345fde92122e0e5337b8b24/src/YAstar/kinodynamicAstar.hpp) | `KinodynamicAstar`, its `Config` limits and the timed `Result` |
| [`src/YAstar/kinodynamicAstar.cpp`](https://github.com/T-DT-Algorithm-2026/tdt-nav-kit/blob/b85e90df6dda5dba9345fde92122e0e5337b8b24/src/YAstar/kinodynamicAstar.cpp) | Search with velocity and acceleration limits, trajectory checks, final cubic connection |
| [`doc/Usage.md`](https://github.com/T-DT-Algorithm-2026/tdt-nav-kit/blob/b85e90df6dda5dba9345fde92122e0e5337b8b24/doc/Usage.md) | Usage guide, according to the README; text not shown to this tour |
| [`doc/Astar.md`](https://github.com/T-DT-Algorithm-2026/tdt-nav-kit/blob/b85e90df6dda5dba9345fde92122e0e5337b8b24/doc/Astar.md) | Theory of both A* searches, according to the README; text not shown |
| [`doc/MinimumSnap.md`](https://github.com/T-DT-Algorithm-2026/tdt-nav-kit/blob/b85e90df6dda5dba9345fde92122e0e5337b8b24/doc/MinimumSnap.md) | Minimum-snap math and collision handling, according to the README; text not shown |
| [`scripts/setup.sh`](https://github.com/T-DT-Algorithm-2026/tdt-nav-kit/blob/b85e90df6dda5dba9345fde92122e0e5337b8b24/scripts/setup.sh) | Installs dependencies and builds OSQP and OsqpEigen into `3rd/install`, according to the README |
| [`CMakeLists.txt`](https://github.com/T-DT-Algorithm-2026/tdt-nav-kit/blob/b85e90df6dda5dba9345fde92122e0e5337b8b24/CMakeLists.txt) | Build file for the demo program `play`; text not shown |

## To run it on your robot

- Map: replace `../images/rmuc2025.png` in `main.cpp` with your own grid. Value 0 means obstacle. Pass the real cell size and origin to `YAstar` and to `MinimumSnap::setMap()`; the demo uses 0.05 m and (0, 0).
- Image axes: `main.cpp` flips y with `worldYToImageRow()` and a hard-coded 20 pixels per meter. Change or remove this if your map has another resolution or already uses world axes.
- Robot size: the shown code has no robot radius. Inflate obstacles in your map before giving it to both planners. `getSfc().setSaveDistance()` inflates only the smoother's map.
- Clearance: change the function given to `setCostField()` (`0.5 / (0.1 + x)` in `main.cpp`) to keep the robot farther from walls. Comments say the default sparse mode uses this function, so the 1 m radius may have no effect there.
- Smoother timing: set `setMaxSpeed()` and `setMaxAcc()` in your calling code. The demo uses 3 m/s and 1 m/s^2; the class defaults are 5 m/s and 2 m/s^2.
- Kinodynamic limits: set the public `config` member of `KinodynamicAstar`. Defaults are 4 m/s and 4 m/s^2 per axis, a 0.5 m/s velocity grid and 10000 nodes.
- Live use: write your own layer that feeds in position and obstacles (`setMaskMapTimed()`) and sends the path to a controller. No such interface is included.
- Build: supply Eigen3, OSQP and OsqpEigen. The README names OSQP v1.0.0 and osqp-eigen v0.11.0. `minimumSnap.hpp` includes both `Eigen/Dense` and `eigen3/Eigen/Eigen`, so both paths must resolve.

## Worth reusing

- `YAstar` (`yastar.hpp`, `yastar.cpp`): grid A* with a wall-distance penalty and path simplification. Needs Eigen; OpenCV is optional.
- `Mask` (`yastar.hpp`, `yastar.cpp`): named obstacle layers stored as bits, 64 per layer block, with update times. Useful for temporary obstacles. Needs Eigen.
- `KinodynamicAstar`: gives timed position, velocity and acceleration samples without OSQP. Needs `YAstar` and Eigen.
- `MinimumSnap`: smooths any list of waypoints and can fix the velocity at chosen points through `Item::vxvy`. Needs `SfcSquare`, Eigen, OSQP and OsqpEigen.
- `SfcSquare`: finds a free box around a point in a grid. Needs Eigen; OpenCV is optional.
- `benchTime()` in `main.cpp`: small timing wrapper that keeps the average and maximum per named step. Standard library only.

## Watch out

- Origin signs disagree: `YAstar` and `SfcSquare::isOutside()` subtract `originPos`, but the box functions in `sfcSquare.cpp` add it. The demo uses origin (0, 0), so it never shows this. Fix it before using another origin.
- Failed smoothing can still return a path. If rounds or time run out, `path` may cross obstacles, so check `success` and `failure`. The time limit is 1 s by default and 10 s in the demo.
- `setMaxSpeed()` and `setMaxAcc()` only affect time allocation, though the README suggests a speed limit. `setDt()` cannot reach the static sampler `lineDecoder()`. `SolveOutput::path` holds points only, with no times or velocities.
- On failure, `YAstar::search()` prints an error and returns only the start point, while its header promises an empty list. Smoothing that one point can then report `success`, so check for fewer than 2 points first.
- A* masks do not reach the smoother by themselves. `main.cpp` gives `MinimumSnap` the original image; pass `astar.getMap()` instead if temporary obstacles matter.
- `_getBoundSquare2()` in `sfcSquare.cpp` skips map edge checks and relies on blocked borders. Keep the outer cells at 0 or it may read outside the map.
- The demo stops at `cv::waitKey(0)` after every `test()` case, including the 1000 random ones. Its pass check compares meters with pixel counts divided by 3 and does not test collisions.
- The README asks for C++11, but the code includes `<ranges>` and `<span>` and a comment asks for C++20. Its timings are for RMUC 2024 and 2026 maps, while `main.cpp` loads a 2025 map.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
