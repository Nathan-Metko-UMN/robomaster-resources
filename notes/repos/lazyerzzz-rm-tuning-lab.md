# RM tuning lab: ROS 2 and rqt simulator for control tuning practice (team not stated)

<!-- source: https://github.com/lazyerZZZ/rm-tuning-lab -->
<!-- section: embedded/tutorials -->
<!-- about: Simulated ROS 2 Jazzy and rqt lab with six scored lessons on PI, cascaded control, LQR, Kalman filtering, and custom loads and drive models for new RoboMaster members. -->

A simulation-only teaching lab for new RoboMaster members with no robot hardware. Six lessons cover wheel speed PI, cascaded position control, LQR stopping, Kalman range filtering, a custom load and a custom drive backend. A script measures each run against pass limits.

[Repository](https://github.com/lazyerZZZ/rm-tuning-lab) · Python · license: MIT · last change 2026-11-19

## What you need

- Computer or virtual machine with a graphical desktop
- Ubuntu 24.04
- ROS 2 Jazzy
- rqt with Parameter Reconfigure and rqt_plot
- Browser mode only: Python 3.9 or newer, no ROS

## Build and run

1. Follow steps 1 to 3 of `docs/first-wheel/README.md` to install ROS, download the project and build the workspace `~/rm_ws`. Success shows `1 package finished`.
2. In every new terminal run `source /opt/ros/jazzy/setup.bash` and `source ~/rm_ws/install/setup.bash`. Check the install with `ros2 pkg prefix rm_tuning_lab`.
3. Start lesson 1 with `ros2 launch rm_tuning_lab lesson.launch.py case_id:=wheel_step`. Parameter and plot windows open.
4. In Parameter Reconfigure select `tuning_lab`, type a value and press Enter. Change one value at a time and watch the next full 8 s cycle.
5. In a second terminal run `python3 ~/rm_ws/src/rm-tuning-lab/tools/score_trial.py`. Leave parameters alone while it samples 400 ticks.
6. After a final pass, press Ctrl+C and launch the next `case_id`: `carriage_loops`, `cart_stop`, then `range_step`.
7. For lessons 5 and 6, copy the template to `~/rm_models/chassis_lesson.py`, register `chassis_step_load` or `chassis_drive_lag`, and add `plugin:="$HOME/rm_models/chassis_lesson.py"` to the launch command.
8. Without ROS, run `python3 web_lab.py` in the repository root and open `http://127.0.0.1:8765`.

## Where things are

| Path | What is there |
|---|---|
| `docs/first-wheel/README.md` | Installation, workspace build and the illustrated wheel speed lesson |
| `docs/rqt-labs/` | Cascade, LQR and Kalman guides, plus multi-window use and troubleshooting |
| `docs/custom-chassis/README.md` | Lessons 5 and 6: custom load, drive lag backend and measured results |
| `docs/catalog.md` | List of the 25 built-in experiments |
| `docs/lessons.md` | Four basic questions for practicing how to read curves |
| `docs/plugins.md` | Plugin interface fields |
| `docs/route-acceptance.txt` | Parameters and scoring output for 20 runs across the six lessons |
| `examples/custom_lab.py` | Starting template for your own model |
| `examples/loaded_chassis.py` | Reference answer for the heavy load exercise |
| `tools/score_trial.py` | Scoring script shared by all lessons |
| [`web_lab.py`](https://github.com/lazyerZZZ/rm-tuning-lab/blob/main/web_lab.py) | Browser version that runs without ROS |
| [`tests/`](https://github.com/lazyerZZZ/rm-tuning-lab/tree/main/tests) | Model tests, run with `python3 -m unittest discover -s tests -v` |

## Good to know

- Lesson 1 example: with a 1 rad/s target and no integral term, raising `kp` from 1 to 3 lifts the steady speed from about 0.50 to 0.75 rad/s. Setting `ki` to 3 then removes the remaining error.
- Pass limits, lessons 1 and 2: wheel speed 0.99 to 1.01 rad/s in the last 0.5 s with peak at most 1.01; position reaches 0.90 m within 1.20 s, peaks at 1.05 m or less, and stays within 0.01 m of target in the last 0.5 s.
- Pass limits, lessons 3 and 4: LQR force at most 2.00 N, 0.90 m within 2.40 s, peak at most 1.01 m; Kalman estimate reaches 0.90 m within 0.30 s, with RMSE at most 0.09 m over the last 2 s, using seed 7.
- Lesson 5 adds 0.45 rad/s equivalent drag at 4 s. Limits: error at most 0.02 rad/s in the 0.5 s before load, speed at least 0.74, back within 0.98 to 1.02 in 1.20 s and held, final 0.5 s error at most 0.01. Lesson 6 uses the same limits at 0.90 drag with drive lag.
- The author reports completing all six lessons in an Ubuntu 24.04.5 arm64 container without ROS preinstalled, using rqt on a virtual display.
- The README describes no motor, CAN or main controller interface. Gains found here belong to the simulated models, so a real robot needs its own tuning.
- Browser mode uses the same models, but the live scoring of the six lessons runs in the ROS environment.
- The README gives no build commands itself; they are in `docs/first-wheel/README.md`. The README is in Chinese, and no English version is listed at the top level.
- MIT license. Created and last changed on 2026-11-19, with 0 stars, so there is no sign yet of outside use or continued maintenance.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
