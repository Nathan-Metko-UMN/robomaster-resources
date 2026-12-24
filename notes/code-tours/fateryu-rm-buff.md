# Code tour: rm_buff: ROS 2 power rune detector and tracker for rm_vision (team not known, 2024)

<!-- source: https://github.com/FaterYU/rm_buff -->
<!-- section: vision/energy-rune -->
<!-- about: ROS 2 packages that detect power rune blades with a YOLO pose model on OpenVINO, track the rune with an EKF and fit the large rune speed curve for aiming. -->

ROS 2 packages for the onboard computer that find power rune blades with a YOLO pose model on OpenVINO (CPU), track the rune with an EKF and fit the large rune speed curve. Output is rune state, not gimbal angles, with no projectile drop or fire decision. Camera, serial and gimbal model packages live in other repositories.

[Repository](https://github.com/FaterYU/rm_buff) · 2024 · license: MIT · commit `54e93e3` of 2024-06-16 · [README notes](../repos/fateryu-rm-buff.md)

## How it runs

1. `rm_buff_bringup/launch/rm_buff_bringup.launch.py` starts `robot_state_publisher` (gimbal URDF with the camera offset), `buff_detector_node`, `buff_tracker_node`, and after 1.5 s `rm_serial_driver_node`. It starts no camera node.
2. `buff_detector/src/detector_node.cpp` loads the model, reads `/camera_info` once to build `PnPSolver`, and handles `/image_raw` only while `/task_mode` is `small_buff` or `large_buff`.
3. `Detector::Detect` in `buff_detector/src/detector.cpp` letterboxes the image to 640 px, runs inference, and applies soft NMS. Each blade has a box, one of 4 classes and 5 keypoints.
4. `Detector::calibrate_kpts` in `detector.cpp` projects a blade template, thresholds that area, and replaces 4 keypoints with measured light corners. Blades whose corners are too far from the template are dropped.
5. `PnPSolver::solvePnP` in `buff_detector/src/pnp_solver.cpp` turns the 4 corners into a pose (IPPE method). The node publishes `/detector/blade_array` in `camera_optical_frame`, plus debug images and latency.
6. `buff_tracker/src/tracker_node.cpp` receives the blades through a tf2 filter, with target frame `odom` by default. Part of this callback is cut from the source read for this tour.
7. `Tracker::update` in `buff_tracker/src/tracker.cpp` takes the most probable blade, finds the rune center 700 mm away, handles jumps between blades in 72 degree steps, and updates a 9-state EKF (center, velocity, radius, angle, angular speed).
8. For `large_buff`, `Tracker::solve` in `tracker.cpp` collects angular speed samples and, after 2.0 s, fits speed = a*sin(w*t + c) + (2.09 - a) with `GaussNewtonSolver`. A second EKF smooths a, w and c.
9. `tracker_node.cpp` publishes `tracker/rune` (`tracking`, center, velocity, `r`, `theta`, `a`, `b`, `w`, `c`, `t_offset`, `offset_id`), `tracker/rune_info` and markers for viewing.
10. `example/buff_calculate.c` shows the embedded controller side: integrate the speed curve over the delay, then compute the x, y, z of the blade to hit.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/FaterYU/rm_buff/blob/54e93e3d0b96e505cbe0eabb64fe793291457aed/README.md) | Docker commands, build steps, launch commands and a package overview, in Chinese. Points to the `train` branch for model training. |
| [`docs/2024EnergyGain.md`](https://github.com/FaterYU/rm_buff/blob/54e93e3d0b96e505cbe0eabb64fe793291457aed/docs/2024EnergyGain.md) | Long design document on the 2024 power rune rules, coordinate frames and math. |
| [`rm_buff_bringup/launch/rm_buff_bringup.launch.py`](https://github.com/FaterYU/rm_buff/blob/54e93e3d0b96e505cbe0eabb64fe793291457aed/rm_buff_bringup/launch/rm_buff_bringup.launch.py) | Standalone launch file. Shows which nodes run and which outside packages are needed. |
| [`rm_buff_bringup/config/launch_params.yaml`](https://github.com/FaterYU/rm_buff/blob/54e93e3d0b96e505cbe0eabb64fe793291457aed/rm_buff_bringup/config/launch_params.yaml) | Camera offset from `odom` (`xyz`, `rpy`) and log levels. It holds no detector or tracker tuning. |
| [`buff_interfaces/msg/`](https://github.com/FaterYU/rm_buff/tree/54e93e3d0b96e505cbe0eabb64fe793291457aed/buff_interfaces/msg) | Message definitions: `Blade`, `BladeArray`, `Rune`, `RuneInfo`, `TimeInfo` and debug messages. |
| [`buff_detector/src/detector_node.cpp`](https://github.com/FaterYU/rm_buff/blob/54e93e3d0b96e505cbe0eabb64fe793291457aed/buff_detector/src/detector_node.cpp) | Detector node: topics, parameters, task switch and publishing of poses and debug images. |
| [`buff_detector/src/detector.cpp`](https://github.com/FaterYU/rm_buff/blob/54e93e3d0b96e505cbe0eabb64fe793291457aed/buff_detector/src/detector.cpp) | OpenVINO inference, soft NMS, letterboxing and keypoint correction. The blade templates are in the constructor. |
| [`buff_detector/src/pnp_solver.cpp`](https://github.com/FaterYU/rm_buff/blob/54e93e3d0b96e505cbe0eabb64fe793291457aed/buff_detector/src/pnp_solver.cpp) | Blade corner model and the PnP call. Blade sizes in mm are in `include/buff_detector/pnp_solver.hpp`. |
| [`buff_detector/models/buff_quantized.xml`](https://github.com/FaterYU/rm_buff/blob/54e93e3d0b96e505cbe0eabb64fe793291457aed/buff_detector/models/buff_quantized.xml) | Quantized OpenVINO model description. |
| [`buff_tracker/src/tracker_node.cpp`](https://github.com/FaterYU/rm_buff/blob/54e93e3d0b96e505cbe0eabb64fe793291457aed/buff_tracker/src/tracker_node.cpp) | Tracker node: EKF equations, noise settings, speed curve residual, all tracker parameters and the output messages. |
| [`buff_tracker/src/tracker.cpp`](https://github.com/FaterYU/rm_buff/blob/54e93e3d0b96e505cbe0eabb64fe793291457aed/buff_tracker/src/tracker.cpp) | Tracking states, blade jump handling, rune center calculation and the retry loop for the speed fit. |
| [`buff_tracker/include/buff_tracker/tracker.hpp`](https://github.com/FaterYU/rm_buff/blob/54e93e3d0b96e505cbe0eabb64fe793291457aed/buff_tracker/include/buff_tracker/tracker.hpp) | State enums, the `blade_id` numbering and constants such as `BLADE_R_OFFSET` (700.0 mm). |
| [`buff_tracker/src/extended_kalman_filter.cpp`](https://github.com/FaterYU/rm_buff/blob/54e93e3d0b96e505cbe0eabb64fe793291457aed/buff_tracker/src/extended_kalman_filter.cpp) | Generic EKF that takes its model as functions. |
| [`buff_tracker/src/gauss_newton_solver.cpp`](https://github.com/FaterYU/rm_buff/blob/54e93e3d0b96e505cbe0eabb64fe793291457aed/buff_tracker/src/gauss_newton_solver.cpp) | Generic Gauss-Newton least squares solver with a limited observation buffer. |
| [`example/buff_calculate.c`](https://github.com/FaterYU/rm_buff/blob/54e93e3d0b96e505cbe0eabb64fe793291457aed/example/buff_calculate.c) | C example that predicts the target blade position from the received rune state. |

## To run it on your robot

- Camera position: set `odom2camera` `xyz` and `rpy` in `rm_buff_bringup/config/launch_params.yaml`. The shipped offset is 0.10 0.0 0.05 with zero rotation, passed to the URDF in `rm_gimbal_description`.
- Camera driver: supply your own node that publishes `/image_raw` and `/camera_info` with a real calibration. The `camera: hik` entry is not used by the standalone launch file.
- Serial link: adapt `rm_serial_driver` (separate repository) to your embedded controller, or write a node that reads `tracker/rune`. Something must also publish `/task_mode` as a string.
- Frames: your tf tree must link `camera_optical_frame` to the tracker's `target_frame`, which defaults to `odom` in `buff_tracker/src/tracker_node.cpp`.
- Detector tuning: set `detector.model`, `detector.conf_threshold` (0.70), `detector.bin_threshold` (70.0) and `detector.fault_tolerance_ratio` (0.065) for your camera and exposure. Defaults are in `detector_node.cpp`.
- Tracker tuning: `ekf.*`, `ekf_gns.*`, `gns.*` and `tracker.*` defaults are in `tracker_node.cpp`. The standalone launch file passes no parameter file, so add one to change them without a rebuild.
- Rune size or rules: if they change, edit the blade sizes in `pnp_solver.hpp`, the templates in `detector.cpp`, `BLADE_R_OFFSET` in `tracker.hpp`, the 2.09 constants and `gns.*` limits in `tracker_node.cpp`, and `r` in `buff_calculate.c`.
- Embedded controller: in `example/buff_calculate.c`, replace the placeholder `self_timestamp` and the fixed 0.3 s `delay` with your clock and your measured latency plus projectile flight time.

## Worth reusing

- `GaussNewtonSolver` (`gauss_newton_solver.cpp` and `.hpp`): small curve fitter that takes residual, Jacobian and constraint functions. Needs only Eigen.
- `ExtendedKalmanFilter` (`extended_kalman_filter.cpp` and `.hpp`): generic EKF set up with functions. Needs only Eigen.
- `Detector` (`detector.cpp` and `.hpp`): YOLO pose inference with keypoint correction. Needs OpenCV and OpenVINO, plus `rclcpp` for one log call and an unused `geometry_msgs` include.
- The rune EKF model in `tracker_node.cpp`: process, observation and Jacobian functions that estimate a rotating target's center from blade position and angle. Needs Eigen.
- `calcuateBuffPostition` in `example/buff_calculate.c`: plain C prediction for both constant and sine speed. Needs only the C math library.

## Watch out

- The default `detector.model` is `best_quantized.xml`, but the repository lists `buff_quantized.xml`. The standalone launch does not override it, so set the parameter or rename the file. Check that the matching weights file is there too.
- `pnp_solver.cpp` puts both left corners at half the bottom width (186 mm) and both right corners at half the top width (159.5 mm). The template in `detector.cpp` is wide at the bottom instead. Check this before trusting the pose.
- In `tracker_node.cpp`, the z row of the EKF process noise matrix has `q_z_vz` in the `r` column, not the `v_z` column, which looks like a typo. Also, `lost_count_` in `tracker.hpp` is never given a start value.
- The tracker uses the most probable blade and never reads its `label`. The 4 classes (`RR`, `RW`, `BR`, `BW`) are not filtered by team color or blade state in the code shown.
- If the large rune fit fails, `tracking` can still be true with `a`, `w` and `c` at 0 and `b` at the current speed. The receiver then predicts constant speed. See `tracker_node.cpp`.
- Images are `rgb8`, but `calibrate_kpts` converts them with `COLOR_BGR2GRAY`. This swaps the red and blue weights, so red lights look darker against `bin_threshold`.
- `tracker.distance`, `tracker.max_distance_diff`, `tracker.blade_z_ground` and `tracker.robot_z_ground` have no effect: the code using them is commented out. `tracker.max_match_center_xoy` is 10.0 m, so it rejects very little.
- In `buff_calculate.c` the sine phase starts from `cap_timestamp + t_offset`, while `tracker_node.cpp` uses `t_offset` alone. Check what your serial driver sends. Its `float` ms timestamps also lose ms accuracy after about 4.7 hours.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
