# RoboMaster Simulator Kit: Bevy simulator with ROS 2 interface for testing auto-aim code

<!-- source: https://github.com/wendy712dot/robomaster-auto-aim-sim-kit -->
<!-- section: autonomy/simulation -->
<!-- about: Rust/Bevy simulator that sends camera images over ROS 2 Humble and takes gimbal angle commands, for testing your own auto-aim code, with two example pipelines. -->

A simulator that renders robot camera images, publishes them over ROS 2, and accepts absolute gimbal angle commands from your own auto-aim program. It includes probe tools, a small-angle adapter and two example auto-aim pipelines. Published by GitHub user wendy712dot; no team or season is stated.

[Repository](https://github.com/wendy712dot/robomaster-auto-aim-sim-kit) · Rust · license: AGPL-3.0 · last change 2026-10-25

## What you need

- Ubuntu 22.04 desktop with a graphical session
- ROS 2 Humble
- GPU with Vulkan support and a working driver
- Rust toolchain 1.95.0 through rustup
- clang, cmake, colcon and the apt packages listed in the README
- OpenCV, Eigen3 and cv_bridge, only for image display or the C++ examples
- Physical or dual-boot machine advised; for cloud, an instance with a discrete GPU such as an NVIDIA T4

## Build and run

1. Install ROS 2 Humble, the apt packages from README section 2, and Rust with `rustup toolchain install 1.95.0 --profile minimal`. Check the GPU with `vulkaninfo --summary`.
2. Clone the repository. In terminal A, from its root, run `bash scripts/build.sh`, then `bash scripts/run.sh`. The first build is slow because it compiles many Rust dependencies.
3. In terminal B run `source scripts/env.sh` and `ros2 topic list`. Expect `/image_raw`, `/camera_info`, `/vision_receive_data` and `/vision_send_data`.
4. Check images with `python3 examples/ros2_tools/image_probe.py`. Add `--ros-args -p show:=true` to see the picture.
5. Click the simulator window, keep `camera=ROBOT` (F3 cycles views), press F5 for `auto-aim=ON`, then run `python3 examples/ros2_tools/gimbal_probe.py --yaw 5 --pitch 0 --seconds 2`.
6. Your code: read `/image_raw`, `/camera_info` and `/vision_receive_data`, then publish absolute gimbal angles to `/vision_send_data`. Test open loop with `auto-aim=OFF` first.
7. Example 1: `bash scripts/build.sh examples`, `source scripts/env.sh`, `ros2 run auto_aim_ros2 auto_aim_open_loop`. To close the loop, add `--ros-args -p enable_control:=true -p max_correction_deg:=0.5`.
8. Example 2: `bash scripts/build.sh armor`, `source scripts/env.sh`, `ros2 launch prm_launch sim_detector.py publish_command:=false show_window:=true`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/wendy712dot/robomaster-auto-aim-sim-kit/blob/main/README.md) | Setup, key bindings, integration order and troubleshooting table (Chinese) |
| `docs/interfaces.md` | Full message fields, units, signs and coordinate conventions |
| `docs/integration-notes.md` | Code origins, licenses and what was verified |
| [`simulator/`](https://github.com/wendy712dot/robomaster-auto-aim-sim-kit/tree/main/simulator) | Simulator source, assets and ROS 2 messages |
| `examples/ros2_tools/` | Python tools: `image_probe.py`, `gimbal_probe.py`, `aim_adapter.py` |
| `examples/simplified_auto_aim/` | Optional single-process C++ auto-aim example |
| `examples/armor_aim/` | Optional multi-node ROS 2 example; its README has the low-speed closed-loop settings |
| [`scripts/`](https://github.com/wendy712dot/robomaster-auto-aim-sim-kit/tree/main/scripts) | `build.sh`, `run.sh` and `env.sh` |
| [`tests/`](https://github.com/wendy712dot/robomaster-auto-aim-sim-kit/tree/main/tests) | Unit tests for the control angle conversion |

## Good to know

- No Rust or Bevy knowledge is needed to connect your own code. The interface is ROS 2 topics only.
- The simulator keeps the last valid target angle, so stopping your publisher does not stop tracking. On target loss, PnP failure or timeout, send `target_state = 0` and `target_distance = -1.0`.
- Commands are absolute gimbal angles, not relative errors. Images are `rgb8`, while OpenCV usually expects BGR. Take intrinsics from `/camera_info`, not from an older video.
- `aim_adapter.py` turns a yaw/pitch error in degrees on `/aim/error` into commands. It suits only small errors with camera and gimbal nearly aligned; otherwise use TF or extrinsics in your own code.
- Run only one publisher on `/vision_send_data`. The two auto-aim examples cannot run at the same time.
- In example 1, start with 0.5 degrees maximum correction per step, then 1.0. The README advises against the default of 2.0 for a first test.
- On laptops with Intel and NVIDIA GPUs, an `Invalid surface` error may need `sudo prime-select on-demand` and a reboot, or `WGPU_ADAPTER_NAME` set to the GPU that drives the desktop.
- The README gives no frame rate, latency or hit-rate results, and does not compare the simulator with a real robot. No test video is included for the video mode of example 1.
- Licenses differ by folder: simulator AGPL-3.0, `examples/simplified_auto_aim` MIT, `examples/armor_aim` GPL-3.0.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
