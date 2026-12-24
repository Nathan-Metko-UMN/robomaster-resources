# Team 06 RoboMaster EP: modular Python course code for line following and S1 markers, 2026

<!-- source: https://github.com/nisconder/team06-robomaster-ep -->
<!-- section: s1-ep/projects -->
<!-- about: Python 3.8 course code for a stock RoboMaster EP: blue line following, S1 marker photos and red-light stops, with 359 offline tests but no proven full run on the robot. -->

Python code by course group Team 06 for a stock DJI RoboMaster EP over direct Wi-Fi. It follows a blue line, aims at and photographs S1 markers 1 to 5, stops for a round red light and resumes. Offline tests exist; a full run on the real robot is not proven.

[Repository](https://github.com/nisconder/team06-robomaster-ep) · Python · 2026 · license: not stated · last change 2026-09-11

## What you need

- Stock RoboMaster EP with the forward ToF distance sensor
- Computer joined to the robot's own Wi-Fi access point
- Python 3.8 with the RoboMaster SDK already installed
- OpenCV (`cv2`) and NumPy
- `requirements-robot-py38.txt` for robot use
- `requirements.txt` for offline vision functions only

## Build and run

1. Run `git clone https://github.com/nisconder/team06-robomaster-ep.git`, then `cd team06-robomaster-ep`. Keep the whole repository; single entry files do not work alone.
2. Check the Python 3.8 environment: `python --version`, then `python -c "import sys, robomaster, cv2, numpy; print(sys.executable)"`.
3. Test without a robot: `python main.py --check`, `python -m unittest discover -s tests -q`, `python main.py --demo`.
4. Power on the robot, join its Wi-Fi, and run only one robot program at a time.
5. Run `python member_test.py` to preview the camera image, red-light state and raw ToF values with no motion. It creates `member_test.json`. Quit with Q, Esc or Ctrl+C.
6. Low-speed straight test: `python member_test.py --config member_test.json --drive --speed 0.05 --distance 0.6 --duration 120`. It starts paused; press space in the video window to start or pause.
7. Full task: `python main.py`. The robot starts by itself once the device checks pass. Use Q or Esc in the startup preview, and Ctrl+C in the terminal during the task.
8. Tune speeds, thresholds and gains in the generated `course.json`, then check it offline with `python main.py --config course.json --check`.

## Where things are

| Path | What is there |
|---|---|
| [`main.py`](https://github.com/nisconder/team06-robomaster-ep/blob/main/main.py) | Main entry point; coordinates all tasks |
| [`member_test.py`](https://github.com/nisconder/team06-robomaster-ep/blob/main/member_test.py) | Stationary preview and low-speed straight driving test |
| [`contracts.py`](https://github.com/nisconder/team06-robomaster-ep/blob/main/contracts.py) | Shared interfaces between modules |
| [`robot_io.py`](https://github.com/nisconder/team06-robomaster-ep/blob/main/robot_io.py) | Single control path for chassis and gimbal |
| [`media_service.py`](https://github.com/nisconder/team06-robomaster-ep/blob/main/media_service.py) | Single reader of the camera, shared by all modules |
| [`traffic_light.py`](https://github.com/nisconder/team06-robomaster-ep/blob/main/traffic_light.py) | Temporary red-light stop |
| [`line_follow.py`](https://github.com/nisconder/team06-robomaster-ep/blob/main/line_follow.py) | Line following; recovery after losing the line is in line_recovery.py |
| [`marker_task.py`](https://github.com/nisconder/team06-robomaster-ep/blob/main/marker_task.py) | Marker recognition, aiming and photo capture |
| [`team_vision/`](https://github.com/nisconder/team06-robomaster-ep/tree/main/team_vision) | Marker vision core, tag templates and a separate standalone demo |
| [`obstacle_task.py`](https://github.com/nisconder/team06-robomaster-ep/blob/main/obstacle_task.py) | Obstacle avoidance; works with ground_vision.py |
| [`branch_task.py`](https://github.com/nisconder/team06-robomaster-ep/blob/main/branch_task.py) | Fork choice by light and blocked-path avoidance; works with fixed_lights.py |
| [`docs/`](https://github.com/nisconder/team06-robomaster-ep/tree/main/docs) | Interface document v1.1 (.docx), interface supplement and TEST_STATUS.md |

## Good to know

- This is course project code for the stock EP, not a competition robot. The README describes no projectile firing, armor plate auto-aim or referee system use.
- Stated baseline: 359 offline tests, 358 pass and 1 is a known expected failure. A red circle touching the red edge of an S1 marker can still be missed.
- The README says offline tests and the synthetic demo do not prove a complete run on the real robot.
- `main.py` has no key press to arm it: the robot moves once checks pass on the camera, chassis, gimbal and ToF. Clear the area first.
- If ToF data is fresh but has no valid distance, the robot waits in place. Readings of 65534, all zeros or expired values are never treated as a clear path.
- After a red light is removed the robot resumes by default without needing a green light.
- The finish rule was not confirmed, so a yellow line or five completed markers does not end the run by default. Stop it with Ctrl+C.
- Installing the full SDK from an empty environment was not verified; only the group's existing Python 3.8 course environment was.
- No license is stated. `NOTICE.md` lists the origins of third-party and member code; read it before reuse.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
