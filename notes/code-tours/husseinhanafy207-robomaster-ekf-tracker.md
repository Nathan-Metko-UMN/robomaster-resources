# Code tour: Purdue armor plate EKF tracker: Python pose filter, Purdue RoboMaster VIP, 2026

<!-- source: https://github.com/HusseinHanafy207/robomaster-ekf-tracker -->
<!-- section: vision/prediction-ballistics -->
<!-- about: Python Kalman filter from Purdue that smooths SolvePnP armor plate position and yaw, estimates velocity and predicts position, with a synthetic test and tuning tools. -->

A small Python library that smooths armor plate x, y, z and yaw from SolvePnP and predicts future position with a constant-velocity model. It runs on any computer with Python and FilterPy. It is a filter plus a synthetic test: no camera, detector, ROS or gimbal code is included.

[Repository](https://github.com/HusseinHanafy207/robomaster-ekf-tracker) · BoilerBots (Purdue University) · 2026 · license: Educational use in the Purdue RoboMaster VIP team · commit `0ddca24` of 2026-03-13

## How it runs

1. Your code creates `ArmorPlateEKF(dt=0.033)` in `ekf_filterpy.py`. It sets up a FilterPy `ExtendedKalmanFilter` with 8 states `[x, y, z, vx, vy, vz, yaw, vyaw]`, 4 measurements, and initial covariance `P` of 1000 on the diagonal.
2. For each frame, your code calls `update(measurement, timestamp)` in `ekf_filterpy.py` with `[x, y, z, yaw]` in meters and radians. The first call only runs `initialize()`: it copies the pose and sets all velocities to 0.
3. On later calls, `update()` in `ekf_filterpy.py` computes `dt` from the timestamps, or uses the default 0.033 s if none are given. `predict(dt)` then rebuilds the `F` matrix if `dt` differs from the default and advances the state.
4. `update()` in `ekf_filterpy.py` wraps the measured yaw to [-pi, pi], then calls FilterPy's `update` with `_hx` and `_HJacobian`, which pick x, y, z and yaw out of the state. The state yaw is wrapped again afterward.
5. Your code reads results from `ekf_filterpy.py`: `get_state()` returns position, velocity and `[yaw, vyaw]`; `get_predicted_position(dt_future)` returns position + velocity * time; `get_uncertainty()` returns standard deviations.
6. To test, run `python test_filterpy.py`. `generate_synthetic_trajectory()` makes 5 s of circular motion (radius 2.0 m, 0.5 rad/s) with noise of 0.05 m and 0.1 rad standard deviation.
7. `test_filterpy.py` runs `ArmorPlateEKF` and `SimplifiedArmorEKF`, prints raw and filtered position RMSE, then saves four plots to `ekf_filterpy_results.png`.
8. To calibrate offline, `calculate_measurement_covariance()` in `utils.py` reads a JSON file of static-target poses and returns a 4x4 `R`. Pass it to `set_measurement_noise(R)` in `ekf_filterpy.py`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/HusseinHanafy207/robomaster-ekf-tracker/blob/0ddca24b574360605d9b4403f6d33158e1fd3de6/README.md) | Feature list, install steps, a usage loop, and how to tune `R` and `Q`. |
| [`ekf_filterpy.py`](https://github.com/HusseinHanafy207/robomaster-ekf-tracker/blob/0ddca24b574360605d9b4403f6d33158e1fd3de6/ekf_filterpy.py) | The filter. `ArmorPlateEKF` is the main class; `SimplifiedArmorEKF` builds `Q` with `Q_discrete_white_noise`. `ArmorPlateEKFLibrary` is an alias for the main class. |
| [`test_filterpy.py`](https://github.com/HusseinHanafy207/robomaster-ekf-tracker/blob/0ddca24b574360605d9b4403f6d33158e1fd3de6/test_filterpy.py) | Synthetic trajectory generator, RMSE printouts for both classes, an optional comparison with a custom `ekf.py`, and the result plot. |
| [`utils.py`](https://github.com/HusseinHanafy207/robomaster-ekf-tracker/blob/0ddca24b574360605d9b4403f6d33158e1fd3de6/utils.py) | `R` estimation from JSON, saving and loading `Q`/`R`/`dt`, performance metrics, and plots of tracking, uncertainty ellipse and covariance. |
| [`requirements.txt`](https://github.com/HusseinHanafy207/robomaster-ekf-tracker/blob/0ddca24b574360605d9b4403f6d33158e1fd3de6/requirements.txt) | Python dependencies. The README lists `numpy`, `matplotlib`, `opencv-python` and `filterpy`; the file itself was not shown. |
| [`__pycache__/`](https://github.com/HusseinHanafy207/robomaster-ekf-tracker/tree/0ddca24b574360605d9b4403f6d33158e1fd3de6/__pycache__) | Committed compiled files for Python 3.12 and 3.14. Includes `ekf.cpython-314.pyc`, a leftover of the missing `ekf.py`. Not needed. |
| [`.gitignore`](https://github.com/HusseinHanafy207/robomaster-ekf-tracker/blob/0ddca24b574360605d9b4403f6d33158e1fd3de6/.gitignore) | Git ignore rules; contents not shown. |

## To run it on your robot

- Input: write the code that turns your detector and SolvePnP output into a numpy array `[x, y, z, yaw]` in meters and radians. The README's `your_solvepnp_function` is only a placeholder.
- Frame: `ekf_filterpy.py` does no frame transforms. If you pass camera-frame poses, gimbal motion appears as target velocity. Convert to a gimbal-stabilized or world frame before `update()`.
- Frame rate: change `dt=0.033` (about 30 FPS) in the `ArmorPlateEKF` constructor, and pass a capture timestamp in seconds to every `update()` call.
- Yaw: in `update()` in `ekf_filterpy.py`, pass FilterPy a `residual` function that subtracts and then wraps the yaw term to [-pi, pi]. Without it, the filter jumps when yaw crosses +/-pi.
- Measurement noise: replace the default `R` = diag(0.05, 0.05, 0.05, 0.1) in `ekf_filterpy.py`. Record a static target with your camera and use `calculate_measurement_covariance()` from `utils.py`.
- Process noise: retune `Q` = diag(0.1, 0.1, 0.1, 0.5, 0.5, 0.5, 0.01, 0.1) with `set_process_noise()`. For `SimplifiedArmorEKF`, tune `pos_noise_std` (0.5) and `angle_noise_std` (0.1) instead.
- Target changes: add your own check for lost or switched plates. On a new target, call `reset()` on `ArmorPlateEKF` and set `kf.P` back to `np.eye(8) * 1000.0` before the next `update()`.
- Aiming: compute flight time from distance and muzzle speed, add system delay, and pass the sum to `get_predicted_position()`. The README uses a fixed 0.2 s. The source files have no gravity drop or gimbal output.

## Worth reusing

- `ArmorPlateEKF` in `ekf_filterpy.py`: a self-contained 8-state tracker with variable `dt`. Needs only `numpy` and `filterpy`. Fix the yaw residual first (see watch).
- `SimplifiedArmorEKF.__init__` in `ekf_filterpy.py`: shows how to place `Q_discrete_white_noise` blocks into a state ordered positions first, then velocities.
- `calculate_measurement_covariance()` in `utils.py`: static-target JSON to 4x4 `R` for any filter measuring x, y, z, yaw. The function needs `numpy`; importing `utils.py` also needs `matplotlib`.
- `plot_tracking_comparison()` and `analyze_filter_performance()` in `utils.py`: plots and error metrics from plain arrays, usable with any tracker. Need `numpy` and `matplotlib`.
- `generate_synthetic_trajectory()` in `test_filterpy.py`: noisy circular ground truth for testing other filters. Only duration and `dt` are arguments. Copy it out; the file also needs `matplotlib` and `filterpy`.

## Watch out

- Yaw wrap is incomplete. Both classes wrap the measurement and state but pass no `residual` function to FilterPy, so crossing +/-pi gives an error of about 2*pi and a jump in yaw and `vyaw`. The test crosses pi near 3.1 s but checks only position.
- `R` holds variances, but the comments label them in meters and radians. 0.05 means about 0.22 m standard deviation, while the test noise is 0.05 m (variance 0.0025). With the large default `Q`, smoothing is light; the README claims about 20%.
- There is no outlier rejection, lost-target timeout, or check for negative or very large `dt`. It tracks one plate with no plate-switch logic, so a spinning robot's next plate looks like a sudden jump.
- Lost frames: `predict()` does not advance `last_time`. If you call it during an occlusion and then call `update()` with a timestamp, the gap is counted twice.
- `ArmorPlateEKF.reset()` clears the state but not `P`, so the filter restarts with its old confidence. Set `kf.P` back to `np.eye(8) * 1000.0` yourself. `SimplifiedArmorEKF` has no `reset()`.
- `SimplifiedArmorEKF` accepts a timestamp but always predicts with the constructor `dt`. In `ArmorPlateEKF`, `Q` does not scale with `dt`. `load_ekf_parameters()` changes `dt` without rebuilding `F`.
- `ekf.py` is missing, so `compare_implementations()` only prints that it was not found. The test has no assertions or fixed random seed, so its "production-ready" message prints whatever the results are.
- The model is linear, so despite the name it acts as an ordinary Kalman filter. The library index lists the license as educational use in the Purdue VIP team, and the file tree shows no license file. Ask before reusing code.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
