# RoboMaster EP position estimation and torque control simulator (2020 summer camp task)

<!-- source: https://github.com/shockley6668/robomaster_summer_camp_2020 -->
<!-- section: s1-ep/projects -->
<!-- about: Python 3.8 simulator of a mecanum-wheel RoboMaster EP for practicing position estimation from noisy sensors and wheel torque control. -->

Python simulator of DJI's RoboMaster EP mecanum-wheel robot, used as an embedded-control exercise at a RoboMaster summer camp. The user writes code that estimates position from noisy sensors, then drives a path by wheel torque. The repository also holds scripts and CSV files the README does not explain. The team is not stated.

[Repository](https://github.com/shockley6668/robomaster_summer_camp_2020) · Python · 2020 · license: not stated · last change 2022-07-30

## What you need

- Python 3.8 (python.org or Anaconda)
- Python libraries listed in `requirements.txt` (names not given in the README)
- A desktop display for the simulator window

## Build and run

1. Install Python 3.8.
2. In the repository folder, run `pip install -r requirements.txt`.
3. Run `python example-teleop.py` to drive the simulated robot by hand.
4. Run `python example.py` to make the robot follow a preset trajectory.
5. Edit the `step` function of the `Controller` class in either example. It is called every 0.01 s with encoder, gyro and accelerometer readings in `sensor_data`.
6. Call `submit_prediction()` with a list `[x, y]` to submit the estimated position. The window draws the estimate in green and the real path in blue and white.
7. For torque control, call `set_control_input()` with a list of 4 values, one torque per wheel.
8. To change the fixed window size, pass a width and height in pixels, for example `startRenderer(app, simulator, size = (1280,1720))`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/shockley6668/robomaster_summer_camp_2020/blob/main/README.md) | Chinese instructions: setup, simulator window, the three tasks and the Controller interface |
| [`example-teleop.py`](https://github.com/shockley6668/robomaster_summer_camp_2020/blob/main/example-teleop.py) | Remote-control example with a basic position estimator; start here |
| [`example.py`](https://github.com/shockley6668/robomaster_summer_camp_2020/blob/main/example.py) | Trajectory-following example with the same kind of basic estimator |
| [`models/`](https://github.com/shockley6668/robomaster_summer_camp_2020/tree/main/models) | Robot model; `models/parameters.py` holds the EP parameters |
| [`simulator.py`](https://github.com/shockley6668/robomaster_summer_camp_2020/blob/main/simulator.py) | Simulator code, judging by its name |
| [`renderer.py`](https://github.com/shockley6668/robomaster_summer_camp_2020/blob/main/renderer.py) | Display window code, judging by its name |
| [`trajectories/`](https://github.com/shockley6668/robomaster_summer_camp_2020/tree/main/trajectories) | Trajectory files, judging by the name |
| [`trajplayer.py`](https://github.com/shockley6668/robomaster_summer_camp_2020/blob/main/trajplayer.py) | Probably the `TrajectoryPlayer()` input source named in the README |
| [`teleop.py`](https://github.com/shockley6668/robomaster_summer_camp_2020/blob/main/teleop.py) | Probably the `TeleOp()` manual input source named in the README |
| [`requirements.txt`](https://github.com/shockley6668/robomaster_summer_camp_2020/blob/main/requirements.txt) | Python dependencies to install with pip |
| [`yaw.py`](https://github.com/shockley6668/robomaster_summer_camp_2020/blob/main/yaw.py) | Undocumented script; the name suggests yaw work, and `yaw.csv` sits beside it |

## Good to know

- The exercise has three stages: model the sensors and fit parameters from CSV data; reconstruct displacement, speed, acceleration and angle and submit coordinates; then drive the "RoboMaster" trajectory by wheel torque.
- The supplied example estimator only works while the robot drives straight without turning.
- Sensor readings differ from the true motion. The window shows X, Y, yaw in degrees, Vx, Vy, Vw and Err, the mean estimation error.
- All quantities use SI units, except the yaw shown on screen, which is in degrees.
- In stage 3 you must compute the wheel torques yourself instead of using `TrajectoryPlayer()` or `TeleOp()`.
- `groa.py`, `yaw.py`, `test.py`, `write 2.0.py` and the individual CSV files are not explained. The README does not say which CSV files are the original task data or whether any script is a finished solution.
- The README covers simulation only. It gives no steps for running code on a real EP, and no accuracy results.
- To model another mecanum robot, start with `models/parameters.py`; the README does not describe how to do this.
- No license is stated. The repository was created and last changed on 2022-07-30, although its name refers to 2020.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
