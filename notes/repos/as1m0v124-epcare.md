# EPCare: home floor inspection and tidying robot built on the RoboMaster EP

<!-- source: https://github.com/As1m0v124/epcare -->
<!-- section: s1-ep/projects -->
<!-- about: Graduation project that makes a RoboMaster EP patrol a home, detect trip hazards and grasp small items; sorting items into zones was not yet proven on the robot in December 2026. -->

Graduation project that turns a DJI RoboMaster EP into a home patrol robot. It finds trip hazards, grasps small items, avoids large ones and drives back to its start. Software and offline tests are merged; sorting items into zones and several robot trials were still open on 2026-12-22. It is not a competition robot.

[Repository](https://github.com/As1m0v124/epcare) · Python · license: not stated · last change 2026-12-23

## What you need

- RoboMaster EP with its arm, on Wi-Fi in station mode (replay mode needs no robot)
- Control computer: a Mac mini or the local machine
- GPU computer: Windows with an RTX 5070 12 GB, used for remote inference
- Python 3.12 environment `ai312` for the backend; separate `ep38` environment for robot control
- Z3 solver, FastAPI, SQLite, PyAV
- Depth Anything V2-S and Grounding DINO; DART (SAM3) as an alternative detector
- Local Qwen4-35B-A3B model for learning tidying habits
- Model weights and `third_party/` sources, which are not in the repository

## Build and run

1. Create the Python environments from `requirements-ai312.txt` and `requirements-ep38.txt`. The README gives no install commands; look in `REPRO.md`.
2. Windows, window 1, control service in replay mode: `.\ai312\Scripts\python.exe services\control\server.py --mode replay`
3. Windows, window 2, web console: set `$env:ENABLE_LEDGER_3D = "1"`, then run `.\ai312\Scripts\python.exe backend\app.py`
4. macOS or Linux: `bash start.sh replay`, or `bash start.sh real` for a robot in station mode.
5. Open `http://127.0.0.1:8000` and log in with the demo account `admin` / `admin123`.
6. Run the 70 unit tests, which need no models or third-party sources: `pytest -v tests/`
7. Check the safety rules and recompute the metrics: `python scripts/verify_epcare_z3_mutants.py`, then `python scripts/repro_all_metrics.py`
8. Try the command line without moving the robot: `python cli/epcare.py patrol --room <room> --dry-run`

## Where things are

| Path | What is there |
|---|---|
| [`REPRO.md`](https://github.com/As1m0v124/epcare/blob/main/REPRO.md) | Manual for setting up the environments and repeating the evaluations |
| [`PROJECT_INDEX.md`](https://github.com/As1m0v124/epcare/blob/main/PROJECT_INDEX.md) | Index of the whole project for reviewers |
| [`LESSONS.md`](https://github.com/As1m0v124/epcare/blob/main/LESSONS.md) | Log of engineering mistakes and lessons |
| `services/control/driver.py` | EP driver and replay driver, 40 Hz speed and heading loop, video decoding from TCP port 40921 |
| `services/control/server.py` | Control service on port 8001: action queue, emergency stop, video stream |
| `services/infer/server.py` | GPU inference service on port 8010 |
| `backend/auto_grasp.py` | Visual-servo alignment and staged grasping |
| `backend/obstacle_avoid.py` | Driving around large obstacles using depth clearance in three sectors |
| `backend/z3_ep_safety_verifier.py` | Z3 check of safety rules C0 to C5 before each action |
| `backend/object_ledger.py` | 3D memory of the objects seen on patrol |
| [`scripts/`](https://github.com/As1m0v124/epcare/tree/main/scripts) | Evaluation, metric recomputation, plotting, security check and robot trial scripts |
| [`docs/`](https://github.com/As1m0v124/epcare/tree/main/docs) | Technical reports, figures and the final validation plan |

## Good to know

- Not yet done on the robot as of 2026-12-22: sorting into zones, plus planned trials of grasping, obstacle avoidance, low-light blocking, emergency-stop rollback and the 3D object memory. The delivery target is 2027-01-03.
- Reported ranging on 30 held-out points over tile and wood floors: 4.12% mean relative error and 0.169 m RMSE with the calibrated fusion method.
- Reported detection on the project's own 30-frame EP set: mAP@0.5 of 0.5153 at 191.1 ms per image on the RTX 5070. DART (SAM3) scored 0.3075 at 398.6 ms.
- Reported return error after a 19 m drive on the real robot: 0.76 cm. The 1.92 cm object-position error comes from a test with injected noise, not from a robot run.
- Depth estimates drift by 26% to 71% in very dark images, so the software blocks frames with mean brightness (luma) below 20.
- The control service listens only on 127.0.0.1:8001. The GPU service is reached over the local network with an API key. Change the published demo passwords before exposing the console.
- The driver and calibration files are specific to the EP. Another robot would need a new driver and new camera and ranging calibration.
- An Android client that connects directly to the EP is on the separate branch `feat/android-app`. It is described as a skeleton with 15 passing unit tests, not yet tested with the robot.
- No license is stated, so reuse terms are unclear. The README, and probably most of the documentation, is in Chinese.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
