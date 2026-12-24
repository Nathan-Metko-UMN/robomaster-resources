# RoboMaster EP Task 3: three-class tabletop sorting with YOLO11 and ROS 2

<!-- source: https://github.com/natiisilva438-byte/robomaster-ep-task3-yolo -->
<!-- section: s1-ep/projects -->
<!-- about: RoboMaster EP course project that sorts yogurt, chips and blocks with YOLO11s, the arm and gripper, with weights, offline tests and ROS 2 nodes; no full YOLO robot run is documented. -->

Course project for the DJI RoboMaster EP, not a competition robot. The EP finds yogurt, chips and wooden blocks with YOLO11s, grips them from white paper and places them by matching markers on black paper. Code and weights are included, but no complete real-robot run with YOLO is documented.

[Repository](https://github.com/natiisilva438-byte/robomaster-ep-task3-yolo) · Python · license: see repository · last change 2026-09-27

## What you need

- RoboMaster EP with arm, gripper and onboard camera
- Windows PC linked to the EP by USB/RNDIS, example address 192.168.42.3/24, or a Jetson
- CUDA GPU by default; CPU works with `-Device cpu`
- Windows: two Python environments, `rm_env` (RoboMaster SDK) and `stereo` (Ultralytics)
- Jetson: one Python environment with a PyTorch build that matches the device
- ROS 2 Humble, only for the ROS 2 nodes
- White paper, black paper, 3 yogurts, 2 chips, 1 wooden block, plus one marker object per class

## Build and run

1. Set up the Python environments; dependency lists are `requirements-controller.txt` and `requirements-yolo.txt`.
2. From the project root, check the package without motion: `& "$env:USERPROFILE\.conda\envs\rm_env\python.exe" .\tests\verify_release.py`
3. Test the model on a sample frame: `& "$env:USERPROFILE\.conda\envs\stereo\python.exe" .\tests\offline_model_smoke.py .\sample_frames\01.jpg`
4. Put the 6 objects on white paper and one marker of each class on black paper. Leave room for the robot to turn, approach and back away.
5. Windows, real robot: `powershell -ExecutionPolicy Bypass -File .\scripts\run_windows_split_env.ps1 -AuthorizeMotion`. Add `-Device cpu` if there is no usable GPU.
6. Jetson without ROS: set up the environment and network, then run `./scripts/run_standalone_jetson.sh`.
7. ROS 2 Humble: build with `./scripts/build_ros2.sh`, then start the real robot with `./scripts/run_ros2_real.sh`.
8. After a run, check `summary.json` and `events.jsonl` in `task3_yolo_logs/<timestamp>/`.

## Where things are

| Path | What is there |
|---|---|
| [`EXPERIMENT_REPORT.md`](https://github.com/natiisilva438-byte/robomaster-ep-task3-yolo/blob/main/EXPERIMENT_REPORT.md) | Detailed report: procedure, algorithms, results, limits, Jetson dependencies and run order |
| `ros2_ws/src/task3_yolo_sorting/task3_yolo_runtime/yolo_sorter.py` | Main program: checks arguments and model, feeds detections to the pick-and-place state machine |
| `ros2_ws/src/task3_yolo_sorting/task3_yolo_runtime/proven_sorter.py` | Pick-and-place task: search, approach, grip, place, count |
| `ros2_ws/src/task3_yolo_sorting/task3_yolo_runtime/yolo_worker.py` | Inference process: outputs class, confidence and box for each frame |
| `ros2_ws/src/task3_yolo_sorting/task3_yolo_runtime/surface_routing.py` | Labels each detection as a pickup object (white paper) or placement marker (black paper) |
| `ros2_ws/src/task3_yolo_sorting/task3_yolo_runtime/proven_sdk_base.py` | Part of the low-level SDK, camera, chassis, arm and gripper code, with `proven_hardware_base.py` and `proven_ring_motion.py` |
| `ros2_ws/src/task3_yolo_sorting/task3_yolo_ros/` | ROS 2 nodes: detector (`Detection2DArray`), robot action server, task manager |
| `ros2_ws/src/task3_yolo_interfaces/` | Definition of `SortObject.action` |
| [`config/`](https://github.com/natiisilva438-byte/robomaster-ep-task3-yolo/tree/main/config) | Task, state machine and grid settings |
| `models/best.pt` | Trained YOLO11s weights for the three classes |
| [`model_info/`](https://github.com/natiisilva438-byte/robomaster-ep-task3-yolo/tree/main/model_info) | Summary of training, validation and test metrics |
| [`sample_frames/`](https://github.com/natiisilva438-byte/robomaster-ep-task3-yolo/tree/main/sample_frames) | 8 raw frames from the robot camera for offline tests |

## Good to know

- Detector results on a separate test set: precision 88.64%, recall 77.72%, mAP@0.5 86.40%, mAP@0.5:0.95 55.21%. These are not pick-and-place success rates.
- The README says there is no verifiable log of a full six-object run with YOLO. The earlier complete real-robot record used an HSV color version. The included visualizations are offline replays of old camera frames.
- The ROS 2 nodes provide the interfaces the course required, but the package has no evidence of a completed ROS 2 or Gazebo physics simulation.
- The robot does not move unless motion is explicitly authorized, for example with `-AuthorizeMotion`. Unknown classes, detection timeouts and motion faults lead to a stop, and unfinished objects are not counted.
- On Windows, robot control and YOLO run in separate Python environments and communicate over a temporary TCP port on 127.0.0.1. The weights load once and no external server is contacted.
- Inference defaults: image size 640, confidence 0.20 for normal and placement views, 0.15 at close range, NMS IoU 0.45. Class IDs: 0 block, 1 yogurt, 2 chips.
- The code uses `red`, `yellow` and `green` as internal names for yogurt, chips and block, left from an older motion controller. Classes come from YOLO, not from HSV color thresholds.
- The task order is 3 yogurts, 2 chips, then 1 block. The README does not explain how to train on other objects.
- Source and documents are MIT. The weights are subject to separate terms tied to the training data and base model; read `MODEL_NOTICE.md` before reuse.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
