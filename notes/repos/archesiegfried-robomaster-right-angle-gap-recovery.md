# RoboMaster right-angle gap recovery: Python line-following course project

<!-- source: https://github.com/ArcheSiegfried/robomaster-right-angle-gap-recovery -->
<!-- section: s1-ep/projects -->
<!-- about: Python course project for low-speed line following on a RoboMaster robot, with a long-gap line recovery routine tested only offline. -->

Final course project in Python that makes a RoboMaster robot follow a floor line at low speed and search for the line again after a long gap. The team and exact robot model are not stated. Basic line following and gap recovery are written, but gap recovery has only been checked offline.

[Repository](https://github.com/ArcheSiegfried/robomaster-right-angle-gap-recovery) · Python · license: not stated · last change 2026-09-18

## What you need

- Python 3.8 (recommended version)
- Windows with PowerShell (the documented setup)
- Python packages listed in `requirements.txt`
- RoboMaster robot with chassis, gimbal and camera video; exact model not stated

## Build and run

1. Clone the repository and open PowerShell in its root folder.
2. Create and activate a virtual environment: `python -m venv .venv`, then `.\.venv\Scripts\Activate.ps1`.
3. Install the packages: `python -m pip install -r requirements.txt`.
4. Run the offline checks: `powershell -ExecutionPolicy Bypass -File scripts\check_offline.ps1`. This does a syntax check, unit tests and a takeover example without connecting to a robot.
5. Before a real run, the project lead must confirm the commit, parameters, safety area, wheels raised off the ground, and a person on the emergency stop.
6. Start on the robot: `python main.py`. This connects to the robot and starts video.
7. Keys: `SPACE` resumes when a fresh valid line is seen, or pauses while running. `R` clears a fault but stays stopped. `Q`, `ESC` or `Ctrl+C` stops and exits.

## Where things are

| Path | What is there |
|---|---|
| [`main.py`](https://github.com/ArcheSiegfried/robomaster-right-angle-gap-recovery/blob/main/main.py) | Only entry point for a real robot; combines line following with the tasks in `task_registry.py` |
| [`line_detector.py`](https://github.com/ArcheSiegfried/robomaster-right-angle-gap-recovery/blob/main/line_detector.py) | HSV color detection of the line |
| [`controller.py`](https://github.com/ArcheSiegfried/robomaster-right-angle-gap-recovery/blob/main/controller.py) | Low-speed control; works with `runtime.py` on short line losses, pause, fault and resume |
| [`route.py`](https://github.com/ArcheSiegfried/robomaster-right-angle-gap-recovery/blob/main/route.py) | Long-gap recovery: drive to the line end, raise the gimbal, limited crossing and sweep, align, confirm the line |
| [`route_detector.py`](https://github.com/ArcheSiegfried/robomaster-right-angle-gap-recovery/blob/main/route_detector.py) | Detection used only for long gaps: the old line below, and single-ended line segments searched for in nearly the full frame |
| [`motion_output.py`](https://github.com/ArcheSiegfried/robomaster-right-angle-gap-recovery/blob/main/motion_output.py) | Single normal output for chassis motion |
| [`gimbal_output.py`](https://github.com/ArcheSiegfried/robomaster-right-angle-gap-recovery/blob/main/gimbal_output.py) | Single output for gimbal requests; removes duplicates and does not block |
| [`models.py`](https://github.com/ArcheSiegfried/robomaster-right-angle-gap-recovery/blob/main/models.py) | Shared data types, interface v0.2 |
| [`ROUTE_RECOVERY.md`](https://github.com/ArcheSiegfried/robomaster-right-angle-gap-recovery/blob/main/ROUTE_RECOVERY.md) | Status, limits, parameters and open robot tests for gap recovery |
| [`PROJECT_HANDOVER.md`](https://github.com/ArcheSiegfried/robomaster-right-angle-gap-recovery/blob/main/PROJECT_HANDOVER.md) | Project status, review results, stage goals and first robot test checklist |
| [`MODULE_GUIDE.md`](https://github.com/ArcheSiegfried/robomaster-right-angle-gap-recovery/blob/main/MODULE_GUIDE.md) | Interface types, units, call order and module examples |
| [`tests/`](https://github.com/ArcheSiegfried/robomaster-right-angle-gap-recovery/tree/main/tests) | Offline tests that do not need a robot |

## Good to know

- The second version of long-gap recovery exists only as an offline implementation. The README says it and the other formal tasks have not been verified on a real robot.
- The default speed of 0.32 m/s, HSV thresholds, region of interest, control gains and timeouts are starting values that still need robot testing.
- A short loss of the line is tolerated. A continued loss or a video failure locks the robot in a stop, and an operator must resume it explicitly.
- All chassis motion and gimbal requests go through one output module each, so task modules do not command the robot directly.
- The file list also has modules for number markers, obstacles, traffic lights and junctions. The README does not describe how complete each one is.
- The GitHub description calls this a baseline before a gimbal-aligned approach, so a later version may exist. No link to one is given.
- This is a line-following course task, not competition robot code: the README mentions no auto-aim, shooter or referee system.
- No license is stated, so permission to reuse the code is unclear. `CODE_PROVENANCE.md` is present, but its content was not reviewed for this note.
- The README is in Chinese. It gives no robot model, connection setup or measured results. This note is based on the README and file list only.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
