# Experiment 3: RoboMaster EP desktop object sorting in CoppeliaSim (team not known)

<!-- source: https://github.com/hbyhby123/Experiment3-Desktop-Object-Auto-Sorting -->
<!-- section: s1-ep/projects -->
<!-- about: CoppeliaSim simulation in Python where a RoboMaster EP sorts blue prisms and red cylinders into two bins using color and shape detection, with demo scripts, logs and videos. -->

A simulated RoboMaster EP finds blue prisms and red cylinders with two cameras, picks them up and drops them in the left or right bin. It is a finished course experiment dated 2026-09-10 with code, scene, sample logs and videos. It runs only in simulation, not on a real EP.

[Repository](https://github.com/hbyhby123/Experiment3-Desktop-Object-Auto-Sorting) · Python · license: not stated · last change 2026-09-10

## What you need

- CoppeliaSim Edu 4.10 with its bundled ZMQ Remote API on port 23000
- Python 3.13 (3.10 or newer is stated to work)
- `coppeliasim_zmqremoteapi_client==2.0.4`
- `opencv-python`
- `numpy`
- `Pillow`
- Windows for the double-click `.bat` demos

## Build and run

1. Install CoppeliaSim Edu 4.10 and Python 3.10 or newer.
2. Install the libraries: `pip install coppeliasim_zmqremoteapi_client==2.0.4 opencv-python numpy pillow`
3. Open the live demo folder (the top-level folder that contains `code/` and `scene/`). Double-click the `.bat` numbered 1 for the full front-view run, about 2 minutes.
4. Or use a terminal in the `code` folder: `python -u launch_sim.py front auto zh --fresh`. Use `en` instead of `zh` for English on-screen text, and `top` or `side` for other views.
5. For a short run, limit the positions: `python -u launch_sim.py top auto en --fresh --slots=1,2`
6. Show fault handling with `--unreachable` (object out of reach), `--noobj` (empty table) or `--bincap=N` (bin full).
7. Use `--no-start` to reuse an open simulator, or `--close` to shut it when done. Stop early with Ctrl+C so the logs and video are saved.
8. Read the results in `videos/` and `logs/` inside the demo folder. If you move objects or change the scene, rerun `vision_calibrate.py` and update the positions in `vision_config.py`.

## Where things are

| Path | What is there |
|---|---|
| code/launch_sim.py (in the live demo folder) | Entry point: starts the simulator, waits for the API, checks calibration, runs the task and prints a summary |
| code/vision_pipeline_recorded.py (in the live demo folder) | Main sequence: vision, grasp, transport, release, video recording, logging and safety checks |
| code/detector_node.py (in the live demo folder) | Classifier: HSV color segmentation plus contour roundness |
| code/camera_node.py (in the live demo folder) | Top camera: 640x360, 12 m high, 12 degree field of view |
| code/gripper_camera.py (in the live demo folder) | Gripper camera: 320x180, 75 degree field of view, confirms an object is present before the grasp |
| code/vision_config.py (in the live demo folder) | Camera settings, slot coordinates, class-to-bin mapping and HSV thresholds |
| code/vision_calibrate.py (in the live demo folder) | Pixel-to-world calibration for the camera |
| code/safety_monitor.py (in the live demo folder) | Checks for joint limits, collisions and self-collision |
| code/sim_logger.py (in the live demo folder) | Writes trajectory CSV, result JSON, error log and summary JSON |
| scene/second_imitation.ttt (in the live demo folder) | CoppeliaSim scene file |
| Documents folder (file with prefix 06) | Record of five development problems with causes and fixes |
| Sample run data folder | Example trajectory, result, error and summary files from actual runs |

## Good to know

- The grasp is simplified. Objects are 0.12 m wide but the gripper opens only about 0.117 m, so the gripper closes until contact and the object is then moved in sync with it. The 5 of 5 grasp result does not predict real gripping.
- Reported results: 5 of 5 grasps in each of three camera views, 2.7 to 7.8 mm placement error in the listed run, no collisions and no joint limit violations. A full run takes about 2 minutes, or 3 to 4 minutes in the top view.
- It cannot drive a real EP as is. All control goes through the CoppeliaSim ZMQ interface, and the authors say it would have to be replaced with RoboMaster SDK calls.
- The EP model's own gripper script overrides direct joint writes. Set the integer property `signal.target` on `gripper_link_respondable` (1 open, 2 close, 0 pause) and read `signal.state` to confirm.
- The chassis moves only along X or Y. Diagonal paths hit the bins, and the wheels tend to jam or slip after a position teleport, so turning is done only before the task starts. Clearance to the bin wall is about 3.6 cm.
- Stopping the simulation resets object positions but not their static/respondable physics settings. Scripts that change these must set them again before the next start, or objects can fall or be knocked away.
- Slot positions are fixed in the configuration and only two classes exist: blue prism to the left bin, red cylinder to the right bin. Slot 4 is empty on purpose to show the skip behavior.
- No license is stated, so reuse terms are unclear. Ask the author before copying code.
- This is a condensed version. The README says the full delivery, with 14 process videos, intermediate scripts and scene backups, is in the group repository `Peichen-Shi/Robot-2026-8`. The README and most file names are in Chinese.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
