# SRM_S1_NEW: Python campus contest framework for the RoboMaster S1 (SRM, 2021)

<!-- source: https://github.com/SRM-Vision/SRM_S1_NEW -->
<!-- section: s1-ep/teaching -->
<!-- about: Python 3.8 template for a 2021 campus contest with RoboMaster S1 robots: control, UI, recording and timing tools, with vision code left for students to write. -->

Python template by SRM-Vision for the vision part of a 2021 campus contest played with DJI RoboMaster S1 infantry robots. It supplies the control process, operator UI, keyboard driving, recording and timing tools. The vision files are left blank for students, so it has no working auto-aim.

[Repository](https://github.com/SRM-Vision/SRM_S1_NEW) · Python · 2021 · license: not stated · last change 2021-11-06

## What you need

- DJI RoboMaster S1 robot
- Windows with Anaconda (other systems untested)
- Python 3.8 in its own Conda environment
- numpy >= 1.21.2
- opencv-python >= 4.4.0.42
- pygame >= 2.0.1
- robomaster SDK >= 0.1.1.63

## Build and run

1. Create and activate an environment: `conda create -n <NAME> python=3.8`, then `conda activate <NAME>`.
2. From the repository root, install packages with pip, not conda: `pip install -r ./requirements.txt`.
3. Fill in the blank image processing file `app/core/vision.py`, following its Chinese TODO comments. Put your settings in `app/config.py`.
4. Fill in `app/test/vision.py` for vision tests; `test.py` is the test entry point.
5. Start with `python main.py` plus options: `-r` (red side), `-b` (blue side), `-d` (debug mode), `--record` (recording). It does not run without options.
6. Drive with W, A, S, D and fire with the left mouse button. Q turns auto-aim on and changes the smoothing mode, E turns it off, Esc quits.
7. In auto-aim, R resets the filter and region of interest, and the right mouse button toggles whether aim results are applied. In manual aim, I changes the crosshair style.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SRM-Vision/SRM_S1_NEW/blob/master/README.md) | Setup, controls, directory layout and change log, in Chinese |
| [`main.py`](https://github.com/SRM-Vision/SRM_S1_NEW/blob/master/main.py) | Program entry point |
| [`test.py`](https://github.com/SRM-Vision/SRM_S1_NEW/blob/master/test.py) | Test entry point, left blank for students to complete |
| `app/config.py` | Settings read by most of the code |
| `app/core/vision.py` | Blank image processing file where detection code goes |
| `app/core/` | Launcher, message base class and controller base class |
| `app/controller/` | Controller process, its functions and message wrappers |
| `app/controller/config/S1Robot.py` | 2021 campus contest rule data |
| `app/ui/` | UI process, its functions and message wrappers |
| `app/benchmark/` | Function timer and detailed per-step analyzer |
| `app/test/vision.py` | Blank vision test module |
| [`assets/`](https://github.com/SRM-Vision/SRM_S1_NEW/tree/master/assets) | Fonts, images and videos |

## Good to know

- Version 2.0.0 (2021-11-06) removed the default auto-aim code. The auto-aim keys remain, but you must write the detection yourself.
- Control and UI run as separate processes. They start one after the other, so expect a short delay at launch; adjusting the controller and UI frame rates can reduce it.
- Debug mode and the real robot need different controller frame rates. The README marks this as very important: lowering the rate on the real robot can make the video stutter.
- `S1Robot.py` holds rule data for the 2021 SRM campus contest. Change it only to match the current rules: the README warns that unauthorized edits may be penalized as cheating.
- Since version 1.1.0 the right mouse button toggles gimbal following in auto-aim (off by default). It was added to reduce jitter caused by latency. The UI also shows FPS and stream delay.
- To time a function, import from `app.benchmark.timer` and add `@timer`; results go to the log. `@analyzer` from `app.benchmark.analyzer` prints the timing of steps inside a function to the console.
- The README does not explain how to connect the computer to the S1, and it gives no measured frame rate, latency or accuracy.
- No license is stated. The code is a rewrite of `superwyq/robomaster_S1framework`. The last change was on 2021-11-06.
- This note is based on the README and top-level file list. The source code was not read or run.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
