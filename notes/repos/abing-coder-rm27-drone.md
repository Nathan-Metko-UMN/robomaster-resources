# RM27 DRONE: autonomous drone simulator for RMUC 2027 (ROS 2, Gazebo), team not stated

<!-- source: https://github.com/abing-coder/RM27_DRONE -->
<!-- section: autonomy/drone-autonomy -->
<!-- about: ROS 2 Humble and Gazebo Classic simulator of one autonomous drone that finds and rams enemy armor plates on the RMUC 2027 field; not flight-tested. -->

C++ simulation of one small quadrotor on the RMUC 2027 field, by GitHub user abing-coder. It takes off, navigates, detects enemy base or outpost armor plates, rams them, retreats, returns and lands by vision. Simulation only: no real flight has been validated, and multi-drone work is not implemented.

[Repository](https://github.com/abing-coder/RM27_DRONE) · C++ · 2027 · license: MIT; EGO-Planner GPL-3.0, OpenVINS GPL-3.0-or-later, default sim weights AGPL-3.0 · last change 2026-10-27 · **[Code tour](../code-tours/abing-coder-rm27-drone.md)**

## What you need

- Ubuntu 22.04 or WSL2
- ROS 2 Humble
- Gazebo Classic 11
- OpenVINO C++ Runtime (YOLO runs on CPU)
- OpenCV, Eigen, yaml-cpp, Ceres, Boost
- OpenVINS, included as a git submodule at a pinned commit
- Hardware OpenGL is optional; Xvfb software rendering is the fallback

## Build and run

1. Install the ROS 2 Humble, Gazebo and library packages with the `sudo apt install` list in `README.md`.
2. Install the OpenVINO C++ Runtime and load its `setupvars.sh`, so that CMake can find `OpenVINOConfig.cmake`.
3. From the repository root, run `git submodule update --init --recursive`.
4. Build: `./build.sh --cmake-args -DCMAKE_BUILD_TYPE=Release --packages-skip ov_eval ov_data`. The script also checks and applies the OpenVINS patch.
5. Load the workspace: `source ws/install/setup.bash`.
6. First look with propellers stopped: `./sim.sh mission_mode:=single auto_start:=false`. To start the mission, run `ros2 topic pub --once /drone/mission/start std_msgs/msg/Empty '{}'` in a second sourced terminal.
7. Debug with simulator ground truth: `./sim.sh gt mission_mode:=single`. For visual odometry use `./sim.sh mono` or `./sim.sh stereo`.
8. Full automatic match with stereo odometry, YOLO and EGO-Planner: `./sim.sh`. Add `team:=blue` to change sides.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/abing-coder/RM27_DRONE/blob/main/README.md) | Setup, launch parameters, package list, ROS topics and limits (Chinese) |
| [`sim.sh`](https://github.com/abing-coder/RM27_DRONE/blob/main/sim.sh) | Simulation launcher; not for a real drone |
| [`build.sh`](https://github.com/abing-coder/RM27_DRONE/blob/main/build.sh) | Build script; also applies the OpenVINS patch |
| `docs/navigation.md` | Online mapping, EGO local planning and safety logic |
| `docs/vision.md` | Detection models, OpenVINO setup and validation results |
| `docs/simulation.md` | Field model, map generation and game props |
| `docs/sim-acceptance.md` | Simulation test scope, results and untested conditions |
| `docs/credits.md` | Third-party code, models, algorithm references and licenses |
| `ws/src/rm_drone_vision` | YOLO11 and light-bar detection, PnP and debug image |
| `ws/src/rm_ego_planner` | EGO-Planner core, depth occupancy map and replanning |
| `ws/src/rm_field_gazebo` | 2027 field model, worlds and planning map generator |
| `ws/src/open_vins` | OpenVINS submodule for visual-inertial odometry |

## Good to know

- An ESKF fuses OpenVINS, IMU, downward ToF and barometer data. Known armor plates and the H landing pad correct the position on the map.
- EGO-Planner replans from a 20 Hz depth point cloud and brakes on lost depth, an expired trajectory or a close obstacle. `planner:=astar` selects the static A* and minimum-snap planner for comparison.
- The author reports about 98.8% precision and 79.1% recall at a 0.7 threshold on separate simulated armor. Median INT8 inference is about 17.5 ms on an i9-14900HX with 2 threads. Neither figure predicts real camera or onboard computer results.
- The automatic target is enemy base armor at a known field position; `target:=` can name another plate, such as `blue_outpost_armor_0`. Ramming needs visual confirmation by default. The power rune, dart target and outpost do not move. A counted contact is not a referee score.
- Not implemented: four-drone cooperation, sending back scouting data, real hangar communication and the official referee protocol.
- A real drone needs new camera, IMU and ToF drivers, Kalibr extrinsic calibration, an onboard inference test, and PX4 with uXRCE-DDS and `px4_msgs`. An optional PX4 bridge is included.
- The author warns that the field model has simplified collision shapes and must not be used as a measurement reference for a real field.
- Licenses are mixed. The author's own code is MIT, but `rm_ego_planner` is GPL-3.0, OpenVINS is GPL-3.0-or-later and the default YOLO weights are AGPL-3.0.
- The 2027 STEP field has no stated license or download link. The training source and license of the older RM27 weights are unverified.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
