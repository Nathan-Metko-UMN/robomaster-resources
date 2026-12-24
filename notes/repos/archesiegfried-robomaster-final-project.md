# robomaster-final-project: low-speed line following for a DJI RoboMaster SDK robot (course)

<!-- source: https://github.com/ArcheSiegfried/robomaster-final-project -->
<!-- section: s1-ep/projects -->
<!-- about: Python course project for low-speed camera line following on a DJI RoboMaster SDK robot, with lost-line recovery and offline tests; recovery is untested on hardware. -->

Python course project that makes a DJI RoboMaster SDK robot follow a line at low speed using its camera, with pause, fault stop and lost-line recovery. It is a shared baseline (interface v0.2) for several contributors. Team not stated. Long-gap recovery and the other tasks have not been tested on a robot.

[Repository](https://github.com/ArcheSiegfried/robomaster-final-project) · Python · license: not stated · last change 2026-09-19

## What you need

- Robot supported by the DJI RoboMaster Python SDK (exact model not stated)
- Windows PC with PowerShell
- Python 3.8 (recommended)
- robomaster SDK 0.1.1.68
- OpenCV
- Other packages as listed in requirements.txt

## Build and run

1. Create the environment in the project root: `python -m venv .venv`, then `.\.venv\Scripts\Activate.ps1`
2. Install packages: `python -m pip install -r requirements.txt`
3. Run the offline checks (syntax, unit tests, takeover example; no robot connection): `powershell -ExecutionPolicy Bypass -File scripts\check_offline.ps1`
4. Before a robot run, confirm the commit, parameters and safety area, raise the wheels off the ground, and assign a person to the emergency stop.
5. Start on the robot: `python main.py`. This connects to the robot and starts the video stream.
6. Press `SPACE` to resume when a fresh valid line is visible, or to pause while running. `R` clears a fault but keeps the robot stopped. `Q`, `ESC` or `Ctrl+C` stops and exits.

## Where things are

| Path | What is there |
|---|---|
| [`main.py`](https://github.com/ArcheSiegfried/robomaster-final-project/blob/main/main.py) | Only robot entry point; combines line following with the tasks in task_registry.py |
| [`line_detector.py`](https://github.com/ArcheSiegfried/robomaster-final-project/blob/main/line_detector.py) | HSV line detection |
| [`controller.py`](https://github.com/ArcheSiegfried/robomaster-final-project/blob/main/controller.py) | Low-speed control; works with runtime.py |
| [`runtime.py`](https://github.com/ArcheSiegfried/robomaster-final-project/blob/main/runtime.py) | Short line-loss tolerance, pause, fault and resume handling, together with controller.py |
| [`route.py`](https://github.com/ArcheSiegfried/robomaster-final-project/blob/main/route.py) | Long-gap recovery: drive to the line end, raise the camera, limited crossing or sweep, align, reacquire |
| [`route_detector.py`](https://github.com/ArcheSiegfried/robomaster-final-project/blob/main/route_detector.py) | Line segment detection used only for long-gap recovery |
| [`motion_output.py`](https://github.com/ArcheSiegfried/robomaster-final-project/blob/main/motion_output.py) | Single normal output for chassis motion |
| [`gimbal_output.py`](https://github.com/ArcheSiegfried/robomaster-final-project/blob/main/gimbal_output.py) | Single output for dynamic gimbal requests; non-blocking, removes duplicates per frame |
| [`models.py`](https://github.com/ArcheSiegfried/robomaster-final-project/blob/main/models.py) | Shared v0.2 data types |
| [`MODULE_GUIDE.md`](https://github.com/ArcheSiegfried/robomaster-final-project/blob/main/MODULE_GUIDE.md) | Frozen v0.2 types, units, call order and module examples |
| [`PROJECT_HANDOVER.md`](https://github.com/ArcheSiegfried/robomaster-final-project/blob/main/PROJECT_HANDOVER.md) | Actual status, review results, stage goals and first robot-run checklist |
| [`tests/`](https://github.com/ArcheSiegfried/robomaster-final-project/tree/main/tests) | Offline tests that do not connect to a robot |

## Good to know

- This is a course project for the DJI Python SDK, not competition robot firmware. The README describes no auto-aim, referee system or custom electronics.
- The README warns that passing offline tests does not show stable behavior on the robot. Long-gap recovery (second version) and the other tasks have not been validated on hardware.
- The default speed of 0.32 m/s, HSV thresholds, region of interest, control gains and timeouts are starting values that still need robot testing.
- Continued line loss or a video failure locks the robot stopped. Short detection dropouts are tolerated, and resuming needs an explicit operator action.
- Modules request motion through one chassis output and one gimbal output, so tasks do not each command the robot directly.
- The file list also shows number marker, obstacle, green junction and free junction modules. The README does not explain how they work or how complete they are.
- The README does not state the robot model, connection mode, line color, or camera setup, and it reports no measured line-following results.
- No license is stated. Ask the author about reuse terms before copying code. CODE_PROVENANCE.md is present, but its content was not reviewed for this note.
- Changes go from a task branch to a pull request into `integration`, then to `main` with a stable tag. The tag `v0.2-collaboration-baseline` marks the collaboration baseline.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
