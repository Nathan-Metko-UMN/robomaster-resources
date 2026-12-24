# RoboMaster EP course project: line following, target shooting and parking

<!-- source: https://github.com/ogusukunitoki989-svg/robomaster-ep-autonomous-driving -->
<!-- section: s1-ep/projects -->
<!-- about: Python, OpenCV and YOLOv8 code that drives a RoboMaster EP around a yellow-bordered course track, aims infrared at 3 of 5 targets and parks, with trained weights and an SDK patch. -->

Python program that runs on a PC and drives a DJI RoboMaster EP around a yellow-bordered track, stops at 5 stations, aims infrared at 3 of 5 printed targets, then parks. Built for a graded course project, not a RoboMaster competition robot. Author's team is not stated. Includes trained weights and offline tests.

[Repository](https://github.com/ogusukunitoki989-svg/robomaster-ep-autonomous-driving) · Python · license: not stated · last change 2026-12-19

## What you need

- DJI RoboMaster EP: mecanum wheel chassis, 2-axis gimbal, infrared emitter, 720p video link camera
- PC with 64-bit Windows; CUDA GPU optional, CPU inference also supported
- Python 3.8 (recommended)
- Python packages: numpy, opencv-python, netifaces, netaddr, ultralytics (no versions given)
- DJI RoboMaster-SDK from GitHub, with this repository's patch applied
- PC and robot on the same Wi-Fi network or hotspot
- Track about 20 to 40 m long and 25 to 35 cm wide, yellow borders, black cross lines at 5 stations
- A4 printed targets: tank, armored vehicle, bridge, bunker, tent

## Build and run

1. Create the environment: `conda create -n robomaster python=3.8 -y`, then `conda activate robomaster`.
2. Install packages: `pip install numpy opencv-python netifaces netaddr ultralytics`.
3. From the repository root, get the SDK: `git clone https://github.com/dji-sdk/RoboMaster-SDK.git`.
4. Patch the SDK: `git -C RoboMaster-SDK apply ..\patches\robomaster-sdk.patch`. Optionally copy `patches\06_video_chassis_gimbal.py` into `RoboMaster-SDK\examples\04_camera\`.
5. Run the offline tests in `task04`: `python -m unittest test_junction_approach test_junction_left_tip test_async_tracking test_live_lane_preview`. In `task05`: `python -m unittest discover -p "test_*.py"`.
6. Preview without driving, using your own IPs: `python -X utf8 .\task04\track_drive.py --robot-ip 192.168.43.14 --local-ip 192.168.43.87`.
7. Drive by adding `--drive --speed 0.25`, then raise speed in stages to 0.50 to 0.60. Add `--dry-fire` to simulate shooting without infrared.
8. Click the video window to give it focus. Keys: `R` start, `F` preset a right turn at the next fork, `Space` emergency stop, `Q` or `Esc` quit.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/ogusukunitoki989-svg/robomaster-ep-autonomous-driving/blob/main/README.md) | Task rules, scoring, architecture, setup and run commands (Chinese) |
| `task04/track_drive.py` | Main entry point; runs vision, control, command sending and recording in threads |
| `task04/continuous_follow.py` | State machine for curves, right angles, T-junctions, black-line stops and final parking |
| `task04/lane_follow_vision.py` | Detects yellow borders, black lines, junction corners and the two parking bays |
| `task04/curve_tracking.py` | Image-based curve PID, plus optional Pure Pursuit in meters |
| `task04/target_engage.py` | YOLOv8 target recognition, 3-of-5 selection, closed-loop aiming and infrared firing |
| `task04/yolo_worker.py` | Separate GPU or CPU inference process |
| `task04/models/best.pt` | Trained YOLOv8 weights for the 5 target classes |
| `task04/RUN_TRACK.md` | Route strategy and run parameters |
| [`task05/`](https://github.com/ogusukunitoki989-svg/robomaster-ep-autonomous-driving/tree/main/task05) | SDK link checks, keyboard driving with video, dataset capture, offline curve checks, unit tests |
| `patches/robomaster-sdk.patch` | Two fixes to the DJI SDK for disconnection and initialization |
| `docs/images/` | 2D and 3D track drawings and target pictures from the task PDF |

## Good to know

- The README gives no measured results: no lap time, course score, detection accuracy or frame rate.
- Lane following pairs left and right borders on 3 scan rows, fits a Bezier centerline and applies PID to the angle error. Large curves use 13 scan rows, tangent feedforward and gap repair, with a single-border fallback.
- Target choice depends on stations left and shots left. Weights: tank 5, armored vehicle 4, bridge 3, bunker 2, tent 1. Best possible shooting score is 60 of 100 points.
- YOLOv8 runs outside the control loop. Multi-frame voting and spatial anchors are used to reject targets in the background.
- Black-line detection is on for the outbound leg and off for the return leg, to avoid false stops. This ties the logic to this course layout.
- The program stops the robot on lost window focus or a feedback timeout, but cannot guarantee immediate braking if Wi-Fi drops or the process is killed. Keep a person watching.
- The code targets the EP through DJI's Python SDK. A custom competition robot would need new camera input and chassis, gimbal and firing commands. The weights only cover the 5 course targets, not armor plates.
- The standalone gimbal re-centering and target demo folder has a Chinese name. Its target demo needs `task04/models/best.pt` copied into that folder as `best.pt`.
- No license is stated. The task PDF, slides and README are in Chinese. The repository was created 2026-12-11 and last changed 2026-12-19.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
