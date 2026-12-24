# S1framework: Python driving and auto-aim framework for the RoboMaster S1 (SRM, 2021)

<!-- source: https://github.com/chaostheory-Jin/robomaster_S1framework -->
<!-- section: s1-ep/projects -->
<!-- about: Python framework from SRM's 2021 campus contest for driving a RoboMaster S1 by keyboard and plugging in your own auto-aim code, with a debug mode that runs on recorded video. -->

Python vision framework for SRM's campus contest, built around the DJI RoboMaster S1 robot. It handles keyboard driving, optional video recording and an auto-aim toggle, and leaves a defined place to add armor plate vision code. The README lists versions up to v1.4.1.

[Repository](https://github.com/chaostheory-Jin/robomaster_S1framework) · Python · 2021 · license: not stated · last change 2021-10-05

## What you need

- DJI RoboMaster S1 robot
- Computer with Python (cached files in the README tree point to CPython 3.8)
- robomaster Python library
- numpy
- OpenCV
- pygame
- threading and time (Python standard library)

## Build and run

1. Open a terminal in the framework's main folder and run `pip install -r requirements.txt`.
2. Put your vision code in `vision/Armor.py`. It receives `img` (from video in debug, from the camera in a match), `debug` (bool) and `color` (string), and returns the target as a list `[x, y]`.
3. Test in debug mode: `python main.py -d -r` for red or `python main.py -d -b` for blue. It plays recorded S1 video, and WASD moves a picture instead of a robot.
4. Drive the real S1 in race mode by leaving out `-d`, for example `python main.py -r`. Add `-v` to record video.
5. Keys: WASD drives, Q turns auto-aim on, E turns it off, Esc quits at once with no confirmation.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/chaostheory-Jin/robomaster_S1framework/blob/main/README.md) | Manual in Chinese: dependencies, options, keys, modes, version history |
| [`main.py`](https://github.com/chaostheory-Jin/robomaster_S1framework/blob/main/main.py) | Entry point with the command line options; the README says to read this and `Armor.py` to add vision code |
| `vision/Armor.py` | Vision code: image, debug flag and color in, target point out |
| [`main_process.py`](https://github.com/chaostheory-Jin/robomaster_S1framework/blob/main/main_process.py) | Main process module, judging by its name; the code is multi-process since v1.4 |
| [`window_process.py`](https://github.com/chaostheory-Jin/robomaster_S1framework/blob/main/window_process.py) | Window process module, judging by its name |
| [`code/`](https://github.com/chaostheory-Jin/robomaster_S1framework/tree/main/code) | `S1Robot.py`, `communicate.py`, `mode_chooser.py` and `ui.py`, per the README tree |
| [`basic/`](https://github.com/chaostheory-Jin/robomaster_S1framework/tree/main/basic) | `basicrobot.py` and `msg.py`, per the README tree |
| [`pic/`](https://github.com/chaostheory-Jin/robomaster_S1framework/tree/main/pic) | Background image, fonts and the videos `s1red.avi` and `s1blue.avi`, per the README tree |
| [`requirements.txt`](https://github.com/chaostheory-Jin/robomaster_S1framework/blob/main/requirements.txt) | Python package list for pip |

## Good to know

- The README does not describe a detection algorithm or give any accuracy, frame rate or latency figures. Check `vision/Armor.py` to see whether it holds a working detector or only a stub.
- The README does not explain how to connect the computer to the S1.
- Chassis power and speed are fixed values in race mode, and the README says they cannot be adjusted.
- Recording is not available in debug mode. In race mode the authors advise against it because it slows the program.
- v1.4 moved the code to multiple processes. v1.4.1 fixed videos not saving, auto-aim staying on only for an instant, and high CPU use.
- It is written for the S1 through the robomaster library. The README mentions no support for custom competition robots.
- No license is stated, so ask the author about reuse terms. The last listed change is from October 2021.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
