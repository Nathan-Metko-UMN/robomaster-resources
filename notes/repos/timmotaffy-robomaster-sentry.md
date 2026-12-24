# robomaster-sentry: Python sentry autonomy prototype, no hardware needed (2025)

<!-- source: https://github.com/TimmoTaffy/robomaster-sentry -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: Python sentry autonomy prototype covering localization, mapping, tracking, planning and control; runs on mock data without hardware, with placeholder localization. -->

Python prototype of a sentry autonomy stack: localization, mapping, target tracking, path planning and motion control joined through one world model in a main loop. It runs without hardware on mock serial data. Localization is a stand-in, and real sensor parameters are still to be filled in. Team not stated.

[Repository](https://github.com/TimmoTaffy/robomaster-sentry) · Python · 2025 · license: not stated · last change 2025-09-16

## What you need

- macOS or Linux; on Windows the serial port settings must be adjusted
- Python 3.10+
- Packages in `requirements.txt`
- `cvxpy`, only for the MPC controller; slow to install and may need extra system libraries
- `pytest` for the tests
- No robot hardware needed for the mock mode

## Build and run

1. Create and activate an environment: `python -m venv .venv`, then `source .venv/bin/activate`.
2. Install packages: `pip install -U pip`, then `pip install -r requirements.txt`.
3. Start the full loop with `python main.py`. It reads `config.jsonc` and uses empty mock serial frames if no valid port is found.
4. Run the tests with `pytest -q`, or `python run_tests.py` to produce HTML and JSON reports; the HTML one is `reports/test-report.html`.
5. See the terrain analysis demo with `python demo_terrain_analysis.py`, which outputs images.
6. Compare controllers with `python tests/visualize_control_comparison.py` and trackers with `python tests/visualize_tracking_comparison.py`.
7. Before using a robot, set the sensor extrinsics under `transforms` and the map resolution and size in `config.jsonc`, and the odometry parameters in the localization module.

## Where things are

| Path | What is there |
|---|---|
| [`main.py`](https://github.com/TimmoTaffy/robomaster-sentry/blob/main/main.py) | Entry point; connects all modules in the main loop |
| [`config.jsonc`](https://github.com/TimmoTaffy/robomaster-sentry/blob/main/config.jsonc) | Global settings: serial port, transforms, map, planning, control; see also config-guide.md |
| [`world_model.py`](https://github.com/TimmoTaffy/robomaster-sentry/blob/main/world_model.py) | Shared store for pose, map, targets, trajectory and control state |
| `src/localization/` | Wheel odometry, IMU bias correction, placeholder EKF and turret pose |
| `src/mapping/` | Point cloud processing, occupancy grid and terrain cost |
| `src/tracking/` | EnhancedTargetTracker, which fuses detections from several sources |
| `src/planning/` | Path search, trajectory smoothing and speed assignment |
| `src/control/` | Pure Pursuit and MPC controllers |
| `src/host/` | High-level strategy and state machine |
| `src/sensors/` | Sensor inputs, including the serial receiver with mock support |
| [`docs/`](https://github.com/TimmoTaffy/robomaster-sentry/tree/main/docs) | Design notes on architecture, data flow, tracking, planning and control |
| [`PROJECT_COMPREHENSIVE_REPORT.md`](https://github.com/TimmoTaffy/robomaster-sentry/blob/main/PROJECT_COMPREHENSIVE_REPORT.md) | Fuller project report than the README; PROJECT_SUMMARY.md is a second one |

## Good to know

- The main loop runs at 10 Hz by default, set by `loop_rate`.
- Localization is a placeholder: wheel odometry, simple IMU bias correction and light yaw fusion. The README recommends completing the EKF for position, velocity and attitude with real sensor data.
- The turret pose is also a placeholder and currently just copies the IMU reading.
- Odometry is described as differential-drive or wheel-speed based. Check that it fits your chassis before using it on mecanum, omni or swerve wheels.
- Pure Pursuit is the default controller. MPC needs `cvxpy`; without it, the code falls back to a geometric controller, so a run that works does not prove MPC is active.
- Mock mode supplies empty sensor frames, so it checks that the modules run together, not how well they localize, track or drive.
- The README gives no accuracy, speed or on-robot results, and names no specific LiDAR, camera, onboard computer or embedded controller. It does not explain the serial protocol.
- For a real robot, set wheel track, wheel diameter, scale factors and noise, then tune `grid_size`, `size`, `lookahead_distance` and the speed profile.
- No license is stated, so ask the author before reusing the code. This note is based on the README and top-level file list; the source code was not reviewed.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
