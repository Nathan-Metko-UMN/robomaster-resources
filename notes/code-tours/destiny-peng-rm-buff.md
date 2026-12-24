# Code tour: rm_buff: power rune motion fitting and ballistics for ROS 2 (HERO, HIT Weihai, 2026)

<!-- source: https://github.com/Destiny-Peng/rm_buff -->
<!-- section: vision/energy-rune -->
<!-- about: ROS 2 nodes that fit power rune motion in 3D, solve the trajectory with air drag and output gimbal angles and fire requests, with a simulated rune but no detector. -->

ROS 2 Humble C++ nodes for an onboard computer. They turn detected power rune corners into a 3D rune model, predict the target fan, and send gimbal angles and a fire toggle. The detector and the real serial node sources are missing; a simulated rune and a virtual serial port are included.

[Repository](https://github.com/Destiny-Peng/rm_buff) · HERO (Harbin Institute of Technology, Weihai) · 2026 · license: not stated · commit `ffd72e2` of 2026-04-09 · [README notes](../repos/destiny-peng-rm-buff.md)

## How it runs

1. `buff/launch/rune_launch.py` reads `CAR_ID` (default 3), builds paths under `<workspace>/src/config`, and loads `RunePreprocessor`, `RuneModeling` and `RuneFireController` into one multithreaded component container.
2. `buff/src/rune_preprocessor.cpp` subscribes to `Rune`, or to `rune_debug_detect_result` when `use_sim` is true. The message holds fan corner pixels, R center and gimbal pose. The pose is broadcast as TF `base_link` to `gimbal`.
3. For each fan, `rune_callback` in `rune_preprocessor.cpp` adds edge midpoints and the center, runs PnP (`utils/pnp_solver.hpp`), converts to `base_link`, and publishes armor center plus R center as `FanArmors`.
4. Every 200 ms `trigger_circle_fitting` in `rune_preprocessor.cpp` starts `fit_circle_task` in the background. Its body is cut in the source seen here; the header declares a vertical-plane RANSAC and a `base_link` to `rune` TF message.
5. Every 50 ms `timerCallback` in `buff/src/rune_modeling.cpp` moves new `FanArmors` into the `rune` frame and updates a five-fan `Rune` object (`utils/rune_fan_defination.cpp`). Each fan is `DARK`, `INACTIVATED` or `ACTIVATED`.
6. Once 240 states are cached, `trigger_angle_fitting` in `rune_modeling.cpp` starts the angle curve fit, using RANSAC and Ceres from `optimization/ransac.hpp` and `problem.hpp`. The `RuneFire` service answers invalid until `fit_valid` is set.
7. In small or big rune mode, `buff/src/rune_fire_controller.cpp` calls `RuneFire` for the target position at a future time, solves the trajectory, and updates that time with flight time plus `shoot_delay`. Iterations are capped at 10.
8. `buff/src/utils/ballistic_solver.cpp` finds pitch with Ceres around an adaptive Runge-Kutta-Fehlberg integration with square-law drag. Yaw is `atan2(y, x)`. It also returns flight time.
9. `timer_callback` in `rune_fire_controller.cpp` publishes `Sendpack` every 5 ms: `pred_yaw` and `pred_pitch` in degrees, angular rates and `rune_fire`. Flipping `rune_fire` requests a shot, limited by `min_shoot_period` (0.5 s in YAML).
10. For testing, `usart/include/usart/virtual_serialport.hpp` simulates the gimbal and publishes `Readpack` every 2 ms (27 m/s, big rune mode). `buff/src/rune_test.cpp` simulates the rune, projectiles and hits.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/Destiny-Peng/rm_buff/blob/ffd72e2fdf740e4e7eff1ebf1247a5c0eb684634/README.md) | Overview, node diagram and run commands. One launch file name in it is wrong (see the warnings). |
| [`buff/launch/rune_launch.py`](https://github.com/Destiny-Peng/rm_buff/blob/ffd72e2fdf740e4e7eff1ebf1247a5c0eb684634/buff/launch/rune_launch.py) | Starts the three main nodes and picks the config files by `CAR_ID`. |
| [`buff/config/rune_param.yaml`](https://github.com/Destiny-Peng/rm_buff/blob/ffd72e2fdf740e4e7eff1ebf1247a5c0eb684634/buff/config/rune_param.yaml) | The parameter file the launch files load: simulation switch, fire timing, virtual rune position and noise. |
| [`interfaces/`](https://github.com/Destiny-Peng/rm_buff/tree/ffd72e2fdf740e4e7eff1ebf1247a5c0eb684634/interfaces) | Messages `Rune`, `FanArmors`, `Readpack`, `Sendpack` and others, plus the `RuneFire` service. Definitions were not shown to the writer of this page. |
| [`buff/src/rune_preprocessor.cpp`](https://github.com/Destiny-Peng/rm_buff/blob/ffd72e2fdf740e4e7eff1ebf1247a5c0eb684634/buff/src/rune_preprocessor.cpp) | Detector output to 3D points: PnP, TF frames, background rune plane and circle fit. |
| [`buff/include/kinematic/utils/pnp_solver.hpp`](https://github.com/Destiny-Peng/rm_buff/blob/ffd72e2fdf740e4e7eff1ebf1247a5c0eb684634/buff/include/kinematic/utils/pnp_solver.hpp) | PnP wrapper and the rune target corner coordinates in mm. |
| [`buff/src/rune_modeling.cpp`](https://github.com/Destiny-Peng/rm_buff/blob/ffd72e2fdf740e4e7eff1ebf1247a5c0eb684634/buff/src/rune_modeling.cpp) | Fan tracking loop, angle curve fit, `RuneFire` service and the `judgeFire` time window. |
| [`buff/src/utils/rune_fan_defination.cpp`](https://github.com/Destiny-Peng/rm_buff/blob/ffd72e2fdf740e4e7eff1ebf1247a5c0eb684634/buff/src/utils/rune_fan_defination.cpp) | `Fan` state machine and `Rune` object: which fan is the target, rotation direction, error counting and restart. |
| [`buff/include/kinematic/optimization/problem.hpp`](https://github.com/Destiny-Peng/rm_buff/blob/ffd72e2fdf740e4e7eff1ebf1247a5c0eb684634/buff/include/kinematic/optimization/problem.hpp) | Big rune angle model `{a/w, w, t0, b, c}`, its Ceres cost functions, and two plane fitting problems. |
| [`buff/include/kinematic/optimization/ransac.hpp`](https://github.com/Destiny-Peng/rm_buff/blob/ffd72e2fdf740e4e7eff1ebf1247a5c0eb684634/buff/include/kinematic/optimization/ransac.hpp) | `ErrorDrivenRansac` and `PlaneRansac` templates. Sampler, validator and stop rules sit in neighboring headers. |
| [`buff/src/rune_fire_controller.cpp`](https://github.com/Destiny-Peng/rm_buff/blob/ffd72e2fdf740e4e7eff1ebf1247a5c0eb684634/buff/src/rune_fire_controller.cpp) | Prediction loop, aim angles, fire decision and `Sendpack` output. |
| [`buff/src/utils/ballistic_solver.cpp`](https://github.com/Destiny-Peng/rm_buff/blob/ffd72e2fdf740e4e7eff1ebf1247a5c0eb684634/buff/src/utils/ballistic_solver.cpp) | `BallisticSolver` for aiming, and the RK4 `bullet` class used by the simulator. |
| [`buff/include/kinematic/utils/base_class.hpp`](https://github.com/Destiny-Peng/rm_buff/blob/ffd72e2fdf740e4e7eff1ebf1247a5c0eb684634/buff/include/kinematic/utils/base_class.hpp) | `Mode` enum (2 is small rune, 3 is big rune), `StateMachine` base class and `LockFreeCache` ring buffer. |
| [`buff/src/rune_test.cpp`](https://github.com/Destiny-Peng/rm_buff/blob/ffd72e2fdf740e4e7eff1ebf1247a5c0eb684634/buff/src/rune_test.cpp) | Virtual rune: projects fans into the camera, adds pixel noise, flies projectiles and scores hits. |
| [`usart/include/usart/virtual_serialport.hpp`](https://github.com/Destiny-Peng/rm_buff/blob/ffd72e2fdf740e4e7eff1ebf1247a5c0eb684634/usart/include/usart/virtual_serialport.hpp) | Virtual gimbal and serial node. Useful as the reference for how `Sendpack` and `Readpack` are used. |
| [`config/`](https://github.com/Destiny-Peng/rm_buff/tree/ffd72e2fdf740e4e7eff1ebf1247a5c0eb684634/config) | Camera intrinsics, camera offsets and tuning per car ID. Much of it (`base.h`, `other_param.xml`, armor filters) is not read by the nodes shown. |

## To run it on your robot

- Detector: publish `interfaces/msg/Rune` on topic `Rune`: four corners per fan in `RUNE_OBJECT_POINTS` order (`pnp_solver.hpp`), `stamp`, and gimbal `pose` in degrees. Set `use_sim: false` for `/rune_preprocessor` in `buff/config/rune_param.yaml`.
- Serial link: write your own node that fills `Readpack` (mode, gimbal pose in degrees, `bullet_speed`, `fired`) and forwards `Sendpack`. The repository has only the virtual one.
- Camera: put your matrix and distortion in `config/camera_param<ID>.xml`. Put the camera offset from the gimbal in mm (`X_OFFSET`, `Y_OFFSET`, `Z_OFFSET`, camera axes) in `config/tune_param<ID>.yaml`.
- Paths: the launch files expect `config/` at `<workspace>/src/config`, so place the repository contents directly in `src`. The preprocessor calls `abort()` if a file is missing. There is no `tune_param6.yaml`, so car 6 needs one.
- Angle signs: `convertMsgToLocalData` in `rune_preprocessor.cpp` negates pitch and roll and rotates yaw, pitch, roll about Z, Y, X. Check this against your IMU convention.
- Projectile: drag, mass (3.2 g) and diameter (16.8 mm) are constants in `ballistic_solver.hpp`. Only `car_id` 1 or 6 switches to 42.5 mm and 41 g, in `rune_fire_controller.cpp`. Car 2 is also labeled a hero but is not switched.
- Rune geometry: `rune_parameters.hpp` sets radius 0.7 m, center height 1.075 m and small rune speed pi/3 rad/s. A comment says the team's own practice rune is 730 mm. PnP corners are in `pnp_solver.hpp`.
- Timing: set `shoot_delay` (0.01 s), `min_shoot_period` (0.5 s), `min_switch_period` (0.2 s) and `max_switch_period` (2.0 s) in `buff/config/rune_param.yaml` from measurements on your robot.

## Worth reusing

- `BallisticSolver` (`ballistic_solver.hpp`, `.cpp`): target and muzzle speed in; yaw, pitch and flight time out. Needs Ceres, Eigen and `visualization_msgs`. An unreachable target or zero speed gives NaN, not an error.
- `CurveFittingProblem` in `problem.hpp`: big rune angle fit plus `getAngleBig` for the angle change between two times. Needs Ceres. `CostFunctor2` adds `a + b - 2.09` to the residual, `computeError` does not.
- `ErrorDrivenRansac` in `ransac.hpp`: header-only template. The problem type needs `fitModel`, `computeError` and static `min_samples_required` and `inlier_threshold`. Its headers pull in Eigen and Ceres.
- `virtual_rune` plus `virtual_serialport`: closed-loop test of rune aiming without a robot. Needs ROS 2, OpenCV, Eigen, Ceres and the `interfaces` package.
- `PnPSolver` (`pnp_solver.hpp` and `.cpp`): small OpenCV wrapper that stores several named sets of object points.
- `EdgeDebouncer` in `debouncer.hpp`: accepts a changed set of IDs only after 5 equal readings by default. Standard library only.

## Watch out

- The README says `virtual_rune_launch.py`, but the file is `vitual_rune_launch.py`. `usart_launch.py` starts `usart_receive` and `usart_send` and looks up package `imgprocess`; none of their sources are in the repository.
- Unsafe default: `target_found` is true from start-up, and `Sendpack` goes out every 5 ms in rune modes, even before a valid solution. `is_angle_safe` has a 45 degree limit, but its gimbal angle input appears to stay zero (code partly cut).
- `rune_fire` is a toggle, and the virtual serial node treats any change as a shot. `RuneFireController::clear()` forces it to false on mode change or right click, so a reset can look like a fire request.
- In the code shown, `bullet_m`, `bullet_k` and the `send_rune_*` offsets are loaded but not applied (the offset lines are commented out). YAML `g` does not match the declared name `gravity`, and `/rune_trajectory` matches no node.
- Crash risks: `timerCallback` in `rune_modeling.cpp` assumes data, but the cache is emptied on mode change and a frame with no fans publishes an empty `FanArmors`. `convertMsgToLocalData` is declared `bool` but returns nothing.
- `rune_callback` sends each fan as TF `target` with the same time stamp and reads it back with a 30 microsecond timeout. A late transform drops the whole frame, and with several fans lit the later ones may get the first fan's pose.
- Check the fits. `ZConstrainedPlaneFitting` normalizes the normal but not `d`, so plane errors are wrong. `ErrorDrivenRansac` ranks by summed error, which favors fewer inliers. `ConstrainedCircle3DFittingCost` ignores height in the distance.
- No license file is listed and the README gives no terms. `config/base.h` carries a 2022 copyright line of the HERO group. Ask the authors before reusing code.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
