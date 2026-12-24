# robomini-vision-2027: YOLO11n plus classical power rune detector, ROBOMINI 2027 contest

<!-- source: https://github.com/samxi666666/robomini-vision-2027 -->
<!-- section: vision/energy-rune -->
<!-- about: Python power rune detector for the ROBOMINI 2027 contest using YOLO11n and classical vision, with an ONNX model, camera calibration and Gazebo tests, but no test on a physical rune. -->

Python software that finds a power rune in 720p camera video or a Gazebo simulation and reads its light state. It is one team's entry for the ROBOMINI 2027 contest (team not named), algorithm version v0.6.0. Simulation runs are reported; recognition on a physical rune was not tested.

[Repository](https://github.com/samxi666666/robomini-vision-2027) · Python · 2027 · license: not stated · last change 2026-12-19

## What you need

- Python 3.12 with the packages pinned in `requirements.lock.txt` (includes NumPy and OpenCV)
- DCXW100 camera module (described as distortion-free) at 1280x720; not needed for the tests
- Inference: ONNX Runtime by default, or OpenCV DNN on CPU; PyTorch not needed
- Training only: extra packages in `requirements-yolo.txt`
- Simulation: Ubuntu 24.04, ROS 2 Jazzy, Gazebo Harmonic, gz-sim8 development files
- Simulation build: ros_gz_bridge, colcon, CMake, C++17, python3-opencv, python3-numpy
- Simulation inference: onnxruntime 1.23.2, flatbuffers, packaging, protobuf
- Separate repo `tianze-dev/robomini_sim` at commit `7cb65610682e4e8ed74bf958864138d2b225c704`

## Build and run

1. Install from the repository root with Python 3.12: `python -m pip install -r requirements.lock.txt`
2. Run the tests: `python -m unittest discover -s tests -v`
3. Start live detection, changing the device number if needed: `python -m energy_aim.app --source 0 --engine opencv`. Add `--color blue` to set the team color.
4. Save video and a per-frame log to new paths: `python -m energy_aim.app --source 0 --output runs/camera.mp4 --log runs/camera.csv`
5. For simulation, clone `https://github.com/tianze-dev/robomini_sim.git` to `../robomini_sim` and check out the commit listed under needs.
6. Install simulation inference packages apart from ROS: `/usr/bin/python3 -m pip install --target runtime_onnx --no-deps onnxruntime==1.23.2 flatbuffers packaging protobuf`
7. Build the ROS side in a new terminal: `bash tools/build_ros.sh ../robomini_sim`
8. Run the scenes: `bash tools/assess.sh ../robomini_sim both`. Use `simple` for the original world or `complex` for the team's stress world. Results go to a new folder under `runs/`.

## Where things are

| Path | What is there |
|---|---|
| `energy_aim/onnx_detector.py` | YOLO inference: input scaling, padding, class check, mapping boxes back to the image |
| `energy_aim/hybrid_detector.py` | Classical light-state detection inside the proposed regions |
| `energy_aim/roi_recovery.py` | Second check of degraded image regions |
| `energy_aim/partial_detection.py` | Reports three-light evidence separately as `PARTIAL_PENDING` |
| `energy_aim/simulation_geometry.py` | Pose calculation for the simulation |
| `energy_aim/ros_node.py` | ROS 2 link to the simulation; works with `sim_controller.py` |
| `config/dcxw100.json` | 720p calibration for the DCXW100 camera |
| [`models/`](https://github.com/samxi666666/robomini-vision-2027/tree/main/models) | ONNX model and a text file describing it |
| [`tools/`](https://github.com/samxi666666/robomini-vision-2027/tree/main/tools) | Build, simulation, benchmark, calibration audit and evidence check scripts |
| [`releases/`](https://github.com/samxi666666/robomini-vision-2027/tree/main/releases) | Earlier comparison results and DCXW100 calibration data |
| [`record_20s.py`](https://github.com/samxi666666/robomini-vision-2027/blob/main/record_20s.py) | Records about 20 s of camera video: R starts, Esc cancels |
| [`REFERENCES.md`](https://github.com/samxi666666/robomini-vision-2027/blob/main/REFERENCES.md) | Projects and sources behind the design |

## Good to know

- YOLO11n normally runs once per frame to propose regions. Classical vision then groups the lights at the original image resolution. Degraded frames can get denoising or exposure compensation first.
- Not proven on hardware: the README says Windows camera frame rate and recognition of physical rune lights had no on-site acceptance test. The camera sample images show a calibration chessboard.
- The camera recording made 198 captures at about 9.9 per second with light recognition off, so it says nothing about detection rate or YOLO speed.
- The two benchmark sets hold 300 synthetic images each from the same generator. The authors say they do not represent real-scene accuracy, and the README gives no accuracy figures.
- Camera and video preview send no control messages. Control exists only for the simulation, so use on a robot needs your own link to the gimbal and embedded controller.
- Calibration used 47 of 50 photos: fit RMS 0.786 px, five-fold held-out RMS 1.291 px, with sparse coverage on the right side. Recalibrate for any other camera, focal length or capture mode.
- The contest package with the technical report, real recordings and simulation evidence is not in the repo. Commands that need `../evidence`, `../checks` or `windows_review.py --self-test` will not work from a clone alone.
- The simulation script checks SHA-256 hashes of the model and 10 upstream files and stops on a mismatch. The README says the public ONNX file has a changed description field and that old logs record the earlier hash.
- No license is stated for the repo. A license file in `tests/data` covers the scene files taken from robomini_sim. Ask the author before reusing the code or model.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
