# Tars-Go vision node for the 2020 ICRA RoboMaster AI Challenge (SSD detector + KCF tracker)

<!-- source: https://github.com/lyjslay/Robomaster-2020-Tars-Go-Vision -->
<!-- section: autonomy/ai-challenge -->
<!-- about: Tars-Go's 2020 ICRA AI Challenge vision code: a pruned GoogLeNet-SSD detector with parallel KCF armor plate tracking and PnP pose, for ROS Kinetic. -->

Python vision code by team Tars-Go for its 2020 ICRA RoboMaster AI Challenge robot. It detects enemy robots and armor plates with a neural network, tracks armor plates between detections, and computes gimbal pitch and yaw. The detector and tracker can be tested alone; the ROS node needs files that are not in the listing.

[Repository](https://github.com/lyjslay/Robomaster-2020-Tars-Go-Vision) · C++ · TARS Go (Jilin University) · 2020 · license: MIT · last change 2021-11-10

## What you need

- Ubuntu 16.04
- ROS Kinetic with rospy, cv_bridge and tf, built from source against Python 3
- Python 3.5
- TensorFlow 1.14 (with contrib)
- OpenCV (opencv-python)
- NumPy
- A calibrated camera (model not stated)
- Model weights `robomaster_trt.pb` and a test video from Baidu Netdisk

## Build and run

1. Get the weights and test video from Baidu Netdisk (extraction code `oza7`). The link is missing from the README text supplied for this note, so look for it on the GitHub page.
2. Put `robomaster_trt.pb` in `model_data/` and `test.avi` in the repository root.
3. Install dependencies. The README gives `pip install requirements.txt`; pip needs the `-r` flag: `pip install -r requirements.txt`.
4. Detector only: run `python detector.py` from the repository root.
5. Tracker only: in `KCF/` run `python setup.py build_ext --inplace`, then run `python tracker.py` from the root and drag a box around the armor plate with the mouse.
6. For the ROS node: create a Python 3 virtualenv with TensorFlow and opencv-python, then build ROS Kinetic, cv_bridge and tf from source against Python 3.
7. Build the messages `EnemyDirection.msg` and `GimbalAngle.msg` and the services `ShootCmd.srv` and `FricWhl.srv` for Python 3.
8. Run `armor_detection_node.py` from the repository root.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/lyjslay/Robomaster-2020-Tars-Go-Vision/blob/master/README.md) | Chinese overview: dependencies, algorithm summary, test steps, result figures |
| [`detector.py`](https://github.com/lyjslay/Robomaster-2020-Tars-Go-Vision/blob/master/detector.py) | Neural network detector class; also runs as a standalone test |
| [`tracker.py`](https://github.com/lyjslay/Robomaster-2020-Tars-Go-Vision/blob/master/tracker.py) | Tracker class; also runs as a standalone test with mouse selection |
| [`armor_detection_node.py`](https://github.com/lyjslay/Robomaster-2020-Tars-Go-Vision/blob/master/armor_detection_node.py) | ROS node for the combined armor detection test |
| [`KCF/`](https://github.com/lyjslay/Robomaster-2020-Tars-Go-Vision/tree/master/KCF) | Kernelized correlation filter tracker, compiled as a Python extension through `setup.py` |
| [`model_data/`](https://github.com/lyjslay/Robomaster-2020-Tars-Go-Vision/tree/master/model_data) | Folder where the downloaded network weights belong |
| [`shared_ram.py`](https://github.com/lyjslay/Robomaster-2020-Tars-Go-Vision/blob/master/shared_ram.py) | Not described in the README; the name suggests data sharing between processes |
| [`requirements.txt`](https://github.com/lyjslay/Robomaster-2020-Tars-Go-Vision/blob/master/requirements.txt) | Python dependency list |
| [`pic/`](https://github.com/lyjslay/Robomaster-2020-Tars-Go-Vision/tree/master/pic) | Images, probably the README figures |

## Good to know

- The README reports an average of 80 FPS (12.5 ms per frame) but does not name the computer or GPU used.
- The detector is an SSD network with a GoogLeNet backbone and 300 x 300 RGB input. The team removed the branch for very small targets and pruned the model for speed.
- It has seven classes: red armor plate, blue armor plate, and robot seen from the front, back, left, right or at an angle (labeled `tracking`).
- The KCF tracker runs in parallel with the detector and follows only enemy armor plates, to make up for the slower network.
- Pose comes from PnP with the origin at the armor plate center. Pitch and yaw are then taken from the rotation matrix. For another robot, recalibrate the camera and check the plate dimensions and axis conventions.
- The README lists `gimble_ctrl.py` (camera model and gimbal control), but it is absent from the top-level file list. The message and service files are not visible there either, so the ROS node may not run as published.
- The README does not describe training code or a dataset. Without the Baidu download you would have to train a replacement model.
- The software stack is old: Ubuntu 16.04, Python 3.5 and TensorFlow 1.14. The last repository change was in November 2021, so expect porting work on a current system.
- MIT license: reuse and modification are allowed if the copyright and license notice are kept.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
