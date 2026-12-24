# rmcs_visual_mining: Alliance (NJUST) auto-aim and power rune component for RMCS, 2026

<!-- source: https://github.com/Alliance-Algorithm/rmcs_visual_mining -->
<!-- section: vision/auto-aim -->
<!-- about: C++ auto-aim and power rune component for the RMCS ROS 2 control system by Alliance (NJUST), 2026, with Hikvision capture, recording, replay and browser video. -->

C++ auto-aim system by team Alliance, Nanjing University of Science and Technology. It runs as components inside the team's RMCS robot control system and covers image capture, detection, pose estimation, tracking and fire control. Targets include robots, the base, the outpost and the power rune. It includes recording, replay and browser video.

[Repository](https://github.com/Alliance-Algorithm/rmcs_visual_mining) · C++ · Alliance (Nanjing University of Science and Technology) · 2026 · license: MIT · last change 2026-12-21

## What you need

- RMCS control system with a working `rmcs_executor` build
- ROS 2 (distribution not named)
- Hikvision camera, only for live capture
- Hikvision MVS SDK package `mvs-usb3-core`, usually preinstalled in the RMCS images at `/opt/mvs-usb3-core`, only for live capture
- OpenCV and Eigen
- Onboard computer: the README mentions a container on the robot's NUC; no model given
- Optional: Foxglove with `foxglove-bridge` for topic visualization
- Optional: Google Chrome for the WebRTC video page

## Build and run

1. Build `rmcs_executor` in an RMCS workspace first.
2. In the workspace `src/` folder, clone the code. The README gives `git clone https://github.com/Alliance-Algorithm/rmcs_auto_aim_v2.git`, which is a different repository name from this one.
3. Run `build-rmcs`.
4. Create a robot YAML such as `mock-autoaim.yaml` from `config/executor.yaml`. Offline: `AutoAimPlayerComponent` or `AutoAimVideoPlayerComponent` plus `AutoAimComponent`. On a robot: `AutoAimCapturerComponent` plus `AutoAimComponent`.
5. Put robot-specific algorithm settings in `config/custom.yaml`, which overrides `config.yaml` and is ignored by git. `AUTOAIM_CONFIG` can select another file.
6. Start with `set-robot mock-autoaim` then `launch-rmcs`, or use `ros2 launch rmcs_bringup rmcs.launch.py robot:=mock-autoaim`.
7. For video, run `./tool/install-server.sh local` (or `remote` for the robot), then `start-streamer`, and open `http://<ip>:18080/autoaim`.
8. To check Foxglove, start `ros2 launch foxglove_bridge foxglove_bridge_launch.xml`, connect to `ws://localhost:8765`, and run `./build/see_outpost`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Alliance-Algorithm/rmcs_visual_mining/blob/main/README.md) | Setup, component list, input and output topics, debugging and design notes (Chinese) |
| `config/executor.yaml` | Full RMCS component configuration with parameter explanations |
| [`config/`](https://github.com/Alliance-Algorithm/rmcs_visual_mining/tree/main/config) | Algorithm settings; `config.yaml` is the default file |
| [`doc/`](https://github.com/Alliance-Algorithm/rmcs_visual_mining/tree/main/doc) | Detailed documents and recommended practices; read before modifying the code |
| `doc/streaming.md` | Video streaming details |
| [`src/`](https://github.com/Alliance-Algorithm/rmcs_visual_mining/tree/main/src) | Source code; the README describes `kernel` (runtime logic), `module` (reusable task code) and `utility` (infrastructure) |
| `src/kernel/capturer.cpp` | README's example of combining compile-time and runtime interfaces; its link points to rmcs_auto_aim_v2 |
| [`test/`](https://github.com/Alliance-Algorithm/rmcs_visual_mining/tree/main/test) | Tests, also recommended as usage examples |
| [`tool/`](https://github.com/Alliance-Algorithm/rmcs_visual_mining/tree/main/tool) | Tools, including `install-server.sh` for video streaming |
| [`models/`](https://github.com/Alliance-Algorithm/rmcs_visual_mining/tree/main/models) | Model files, judging by the folder name; the README does not describe them |
| [`plugins.xml`](https://github.com/Alliance-Algorithm/rmcs_visual_mining/blob/main/plugins.xml) | Plugin description file for the package |
| [`AGENTS.md`](https://github.com/Alliance-Algorithm/rmcs_visual_mining/blob/main/AGENTS.md) | Listed at the top level; contents not reviewed |

## Good to know

- The README clones `rmcs_auto_aim_v2`, not `rmcs_visual_mining`, and does not explain how the two differ. Compare them before choosing one.
- The team reports first place in the 2026 RMUC power rune statistics: average ring score 6.4 and average of 9.7 arms on the large rune. No armor plate hit rate, latency or detection speed is given.
- It is not standalone. A team without RMCS must supply camera frames with IMU pose and the robot ID, then handle the `/auto_aim/*` outputs: control and fire flags, aim direction, and feedforward angular velocity and acceleration.
- The frame pose must be the pitch link orientation at mid-exposure. The camera is assumed rigidly fixed to the barrel with no angular offset; its position offset is set by `camera_translation`.
- Both hardware-synchronized and free-running capture are supported. With `use_hardware_sync: false`, `delay_ms` sets how far back from frame arrival the IMU pose is taken.
- Rune tracking needs `enable_rune`. It is toggled with the F key, the right remote switch or a navigation request. `manual_shoot` makes firing require operator intent as well as auto-aim permission.
- Algorithms run in a worker thread within one process, while the RMCS main thread handles the control interface. The sample configuration sets `update_rate` to 1000.0.
- Video uses RTP to port 5000 instead of ROS 2 image topics; the team says it handles over 100 Hz. Firefox may fail to play the page. For OpenCV window faults on NVIDIA GPUs, set `LIBGL_ALWAYS_SOFTWARE=1`.
- MIT license. The README does not name the detection model, ROS 2 distribution, camera model or computer specification, and gives no calibration steps; check `doc/` and `config/`.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
