# Zhuo-RM-Main: parent repo for a sentry vision and obstacle avoidance project

<!-- source: https://github.com/zhuo001/Zhuo-RM-Main -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: Parent repo for an unfinished sentry project using a Berxel P100R depth camera for YOLOv8 person detection and obstacle avoidance; most code is in linked repos. -->

Parent repository by GitHub user zhuo001 that ties together separate vision and decision repositories for a sentry. The README claims person detection, depth ranging and obstacle avoidance work with a Berxel P100R depth camera. Auto-aim, gimbal control and chassis control are unfinished.

[Repository](https://github.com/zhuo001/Zhuo-RM-Main) · license: MIT (stated in README; no license file) · last change 2026-01-29

## What you need

- Berxel P100R 3D camera and the Berxel SDK
- Ubuntu 22.04 LTS
- ROS2 Humble
- Python 3.10+
- CUDA 11.8+ (optional, for GPU acceleration)
- Ultralytics YOLOv8 with a weights file such as `yolov8n.pt`
- OpenCV
- C++ compiler for the Berxel SDK wrapper

## Build and run

1. Clone with submodules: `git clone --recurse-submodules https://github.com/zhuo001/Zhuo-RM-Main.git`
2. If a subproject folder is missing or empty, clone it by hand: `git clone https://github.com/zhuo001/Zhuo-RM-vision.git` and `git clone https://github.com/zhuo001/Zhuo-RM-decision.git`
3. Download or train YOLOv8 weights, for example `yolov8n.pt`.
4. In `Zhuo-RM-vision`, install the Python packages: `python3 -m pip install -r requirements.txt`
5. In the same folder, build the C++ extension that wraps the Berxel SDK: `python3 setup.py build_ext --inplace`
6. From the ROS2 workspace root, load the environment: `source install/setup.bash`
7. Start detection: `ros2 run vision person_detector`. The README marks this node name as an example, so check it against the vision repository.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/zhuo001/Zhuo-RM-Main/blob/main/README.md) | Feature status, requirements, setup commands and roadmap |
| [`QUICKSTART.md`](https://github.com/zhuo001/Zhuo-RM-Main/blob/main/QUICKSTART.md) | Quick start guide, by file name; contents not reviewed |
| [`PROJECT_STRUCTURE.md`](https://github.com/zhuo001/Zhuo-RM-Main/blob/main/PROJECT_STRUCTURE.md) | Project layout document, by file name; contents not reviewed |
| [`INTEGRATION_REPORT.md`](https://github.com/zhuo001/Zhuo-RM-Main/blob/main/INTEGRATION_REPORT.md) | Integration report, by file name; contents not reviewed |
| [`PROJECT_PROGRESS_20251015.md`](https://github.com/zhuo001/Zhuo-RM-Main/blob/main/PROJECT_PROGRESS_20251015.md) | Progress report dated 2025-10-15, by file name; contents not reviewed |
| [`docs/`](https://github.com/zhuo001/Zhuo-RM-Main/tree/main/docs) | Project documents; the README lists architecture, hardware and API pages here |
| [`Zhuo-RM-decision`](https://github.com/zhuo001/Zhuo-RM-Main/blob/main/Zhuo-RM-decision) | Entry for the decision subproject, which covers depth-based obstacle avoidance |
| [`.gitmodules`](https://github.com/zhuo001/Zhuo-RM-Main/blob/main/.gitmodules) | Git submodule settings; check which subprojects are really linked |
| [`zhuo-rm-workspace.code-workspace`](https://github.com/zhuo001/Zhuo-RM-Main/blob/main/zhuo-rm-workspace.code-workspace) | VS Code workspace file |

## Good to know

- The detector finds people with YOLOv8. The README lists no armor plate detection, so it is not a ready auto-aim system for matches.
- The top level holds mostly documents. The working code is in the separate `Zhuo-RM-vision` and `Zhuo-RM-decision` repositories, so judge those before deciding.
- `Zhuo-RM-vision` is described as a submodule but does not appear in the top-level file list. A recursive clone may not fetch it.
- Listed as done: camera integration, person detection, depth ranging, obstacle detection, navigable area detection and an avoidance decision system. No accuracy, frame rate or latency figures are given.
- Listed as in progress: auto-aim, gimbal control, chassis movement, A* and DWA path planning, and multi-target tracking. Trajectory prediction and power rune recognition are only planned.
- The control and hardware repositories are marked as planned, with no links. The README names no motors, main controller or chassis type.
- The setup steps use `source install/setup.bash` but never show how to build the ROS2 workspace that creates that file.
- The README says MIT and points to a `LICENSE` file, but no such file is in the file list and GitHub shows no license. Ask the author before reusing code.
- Created 2025-10-08 and last changed 2026-01-29. The team and season are not stated, and the repository has 0 stars.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
