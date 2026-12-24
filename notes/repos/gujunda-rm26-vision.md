# rm26-vision: armor detection, PnP and tracking tryout log in the daedalus simulator

<!-- source: https://github.com/gujunda/rm26-vision -->
<!-- section: vision/armor-detection -->
<!-- about: Vision tryout log with ROS 2 Humble code for YOLOv8n-pose armor detection, PnP and Kalman tracking in the daedalus simulator; no planning or power rune code. -->

One person's record of a RoboMaster 26 autumn vision group tryout: armor plate detection, PnP pose solving and Kalman tracking, run on simulator recordings. Stages S0 to S3 are documented, with large-armor detection below target. Hit-rate planning (S4) and the power rune (S5) are not done. No real-robot test is described.

[Repository](https://github.com/gujunda/rm26-vision) · Python · license: MIT · last change 2026-11-28

## What you need

- Ubuntu 22.04
- ROS 2 Humble
- Intel i7-13700HX used by the author, CPU only
- daedalus simulator (Bevy + ROS 2), from Blackjack200/bevy_robomaster_simulator
- Python 3 with Ultralytics (YOLOv8n-pose)
- OpenVINO, with NNCF for INT8 quantization; ONNX Runtime as second backend
- numpy 1.26.4 (2.2.6 breaks cv_bridge)

## Build and run

1. Install and check the environment: `bash setup/01-root-setup.sh && bash setup/02-user-setup.sh && bash setup/verify-env.sh`
2. Start the simulator in a second terminal: `bash setup/run-daedalus.sh`
3. Start detection and pose solving: `ros2 run vision_detect detect_node --backend openvino`
4. Check pose accuracy against `/tf` ground truth in a bag: `ROS_LOG_DIR=$PWD/log/ros python3 vision/solve/s2_validate.py --backend onnx --bag M07`
5. Check tracking: `ROS_LOG_DIR=$PWD/log/ros python3 vision/solve/s3_validate.py --bag M07 --check`
6. Retrain on CPU, about 3.5 min per epoch: `python3 vision/train/train_s1.py --epochs 20`

## Where things are

| Path | What is there |
|---|---|
| `vision/data/` | Automatic labeling from simulator `/tf` (`autolabel_tf.py`) and frame export |
| `vision/train/` | Dataset preparation, training, OpenVINO export and evaluation scripts |
| `vision/detect/` | `yolo_detector.py`, detector wrapper with OpenVINO and ONNX backends |
| `vision/solve/` | `pnp.py` pose solver, `tracker.py` Kalman tracker, S2 and S3 validation scripts |
| `vision/tools/` | Bag recording, gimbal aiming, camera calibration and spawn-height probe |
| `ros_ws/src/vision_detect/` | `detect_node`: runs detection and PnP, publishes `ArmorObs` |
| `ros_ws/src/vision_interfaces/` | `ArmorObs.msg` with distance, yaw and pitch |
| `ros_ws/src/rm_autoaim/` | Image monitor and manual gimbal nodes |
| [`setup/`](https://github.com/gujunda/rm26-vision/tree/main/setup) | Environment install, check and simulator start scripts |
| [`brief/`](https://github.com/gujunda/rm26-vision/tree/main/brief) | Tryout requirements, gap analysis, recording recipe, multi-class design |
| [`s0/`](https://github.com/gujunda/rm26-vision/tree/main/s0) | S0 acceptance report and the daedalus patch |
| [`s1/`](https://github.com/gujunda/rm26-vision/tree/main/s1) | 12-class model, training and evaluation reports; `s2/` and `s3/` hold the later stage reports |

## Good to know

- Detection mAP@0.5 is 0.801 overall against a 0.85 target: 0.968 for small armor (B3), 0.633 for large armor (B1). Large-armor recall tops out at 0.710 at any confidence threshold, which the author blames on a train/validation distance mismatch.
- Validation is small: 162 images, 355 instances. Only B1 and B3 have positive samples, so scores for the other 10 of 12 classes mean nothing.
- PnP was checked at 1.5, 3 and 6 m: distance error 0.9 to 2.7%, angle error at most 0.5 degrees. Prediction 100 ms ahead is off by 41 to 45 mm.
- The reported 0 ms loss delay counts from the first frame with no detection. Counted from the last valid observation it is 101.3 ms, because the frame rate is only 10 Hz.
- Light-bar matching was dropped: it reached 0.976 precision but 0.250 recall and paired bars from neighboring plates. YOLOv8n-pose predicts the four plate corners directly, with labels projected from simulator `/tf`.
- CPU time per frame fell from 39.7 ms to 5.04 ms (p95 6.09 ms) using OpenVINO, INT8 quantization, preprocessing inside the model graph and 512 input. INT8 can produce duplicate boxes, so a second NMS on the corner boxes is needed.
- Simulator traps: the camera points 25 degrees up at gimbal pitch 0, so the first 20 bags showed mostly sky. The ground is an uneven scanned mesh; the author records near (1, 1, 1), the flattest area found.
- Small armor at 10 m covers about 7.8 x 7.2 pixels and is not detected. The author says higher input resolution is needed. For a real robot, expect to need real images and your own camera calibration, since all results are from simulation.
- The README says MIT, but the listing shows no license file and GitHub states none. The README does not say how to build `ros_ws`, whether bags and weights are included, or which team this is; two reference links are incomplete.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
