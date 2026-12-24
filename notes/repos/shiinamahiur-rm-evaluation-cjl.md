# rm_evaluation_cjl: recruit ROS 2 auto-aim pipeline in the Daedalus simulator (WDR, 2027)

<!-- source: https://github.com/ShiinaMahiur/rm_evaluation_cjl -->
<!-- section: vision/tutorials -->
<!-- about: Recruit-built ROS 2 Humble auto-aim pipeline, from armor plate detection to fire control, tested only in the Daedalus simulator, with tuning notes and measured results. -->

A recruit's assessment project for team WDR, Hefei University of Technology: armor plate detection, PnP pose, EKF tracking, trajectory solving and fire control on ROS 2. It runs closed loop against the Daedalus simulator only; no real-robot test is reported. Power rune support is not implemented.

[Repository](https://github.com/ShiinaMahiur/rm_evaluation_cjl) · Python · Wandering (Hefei University of Technology, Xuancheng) · 2027 · license: not stated · last change 2026-11-28

## What you need

- Ubuntu 22.04.5 LTS, native install (WSL2 gave only 6.3 Hz images)
- ROS 2 Humble (`ros-humble-desktop`)
- Daedalus simulator (`Blackjack200/bevy_robomaster_simulator`), cloned separately
- Rust toolchain via rustup, to compile Daedalus
- Vulkan-capable GPU; author used an RTX 5060 Laptop 8 GB
- NVIDIA driver `nvidia-driver-580-open` for RTX 50 series, plus `vulkan-tools`
- Python with OpenCV; YOLOv8n for the optional learned detector
- ext4 disk for the workspace; `colcon build` fails on NTFS
- Author's CPU: Intel i9-14900HX

## Build and run

1. Install ROS 2 Humble, the NVIDIA driver, `vulkan-tools` and Rust, then `source /opt/ros/humble/setup.bash`.
2. Clone `https://github.com/Blackjack200/bevy_robomaster_simulator.git` and, inside it, run `python3 ../patches/apply_patches.py .` (adjust the path to this repository's `patches/`).
3. Build the simulator with `cargo build --release --features ros2`. The default `talos` feature is the wrong one.
4. Start the simulator with `./target/release/daedalus`.
5. In this repository's `vision_ws`, run `colcon build --symlink-install`, then `source install/setup.bash`.
6. Start all four stages with `ros2 launch rm_vision_probe vision_pipeline.launch.py`. Options: `publish_hz:=30.0`, `debug_image:=true`, `fire_mode:=auto|single|off`, `method:=exact|approx`.
7. Or run the full demo with `bash scripts/demo_live.sh --debug-view`; add `--fire off` to aim without shooting.
8. Regenerate the combined metrics report with `python3 scripts/gen_report.py`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/ShiinaMahiur/rm_evaluation_cjl/blob/main/README.md) | Design reasons, parameter tables, measured results, failure cases and experiment log (Chinese) |
| `vision_ws/src/rm_vision_probe/` | ROS 2 package with the detector, solver, tracker and planner nodes and the launch file |
| [`config/`](https://github.com/ShiinaMahiur/rm_evaluation_cjl/tree/main/config) | Commented settings: `detector.yaml`, `solver.yaml`, `tracker.yaml`, `planner.yaml` |
| [`patches/`](https://github.com/ShiinaMahiur/rm_evaluation_cjl/tree/main/patches) | Daedalus patch script `apply_patches.py`, simulator `config.toml` and patch notes |
| `scripts/demo_live.sh` | One-command demo: simulator, all four stages, target search, firing and hit count |
| [`scripts/`](https://github.com/ShiinaMahiur/rm_evaluation_cjl/tree/main/scripts) | Also bag recording and replay, YOLO dataset and training, and evaluation scripts for each stage |
| [`metrics/`](https://github.com/ShiinaMahiur/rm_evaluation_cjl/tree/main/metrics) | JSON results per stage, the summary `report.json`, and sample detection images |
| `models/s1_yolo_v8n_best.pt` | Trained YOLOv8n armor plate weights, 6.2 MB |
| [`media/`](https://github.com/ShiinaMahiur/rm_evaluation_cjl/tree/main/media) | Videos `demo_aim.mp4` (live firing) and `demo_A-E.mp4` (five test scenes) |
| `ros2_src/rm_interfaces/` | Interface package needed to compile the simulator's ROS 2 bindings (r2r) |
| [`docs/`](https://github.com/ShiinaMahiur/rm_evaluation_cjl/tree/main/docs) | Scene descriptions and method documents |

## Good to know

- Pipeline: HSV light-bar detector, IPPE PnP, 8-state constant-velocity EKF, then an iterative lead solver. Stages pass JSON strings on `/detector/armors`, `/solver/armors` and `/tracker/target`; output is `/rm_gimbal/cmd` in degrees.
- Traditional detector: 7.44 ms per frame on CPU at 1440x1080; relaxing a limit raised oblique detection from 18.3% to 65.7%. YOLOv8n, evaluated offline and not in the live chain: mAP@0.5 0.845 on the held-out oblique scene, 6.9 ms GPU, 22.2 ms CPU.
- Distance error was 0.77% to 1.90% in the static, moving and spinning scenes. The occluded and oblique scenes gave no usable pose results. Plate orientation is unreliable, about 25 degrees off even when static.
- EKF position error is 2.73 cm at 100 ms and 2.76 cm at 200 ms, measured on one spinning scene whose target barely translated (about 0.5 m net in 22 s).
- Live hits: 38/38 for the full chain, then 715/715 after a patch removed a simulator cooldown and raised fire rate from 0.4 to 7 shots/s. Stated live ranges are only 1.2 to 2.4 m, at 25 m/s with no air drag, so this says little about real matches.
- The author's own check found the recorded scenes miss the assessment spec: static range is about 2 m instead of 3, 6 and 10 m, and the translation scene does not meet the steady 2 m/s target.
- For a real robot, redo camera calibration, light-bar scale constants, HSV thresholds, EKF noise, muzzle speed and drag. All plates are solved as 0.15 x 0.125 m, so large armor plates need their own size.
- The README contradicts itself: one table still marks the tracker and planner as not implemented, though later sections document both. Some commands use the author's own paths, such as `/media/chen/RJ`, and need editing.
- No license file is listed; the README only calls the code an assessment work. Daedalus is AGPL v3 and is not included. A bag download link and a full Python dependency list are not given.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
