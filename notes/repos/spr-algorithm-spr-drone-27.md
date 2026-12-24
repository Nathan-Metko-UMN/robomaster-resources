# SPR_Drone_27: ROS 2 visual-inertial localization for a drone (SPR, season 2027)

<!-- source: https://github.com/SPR-Algorithm/SPR_Drone_27 -->
<!-- section: autonomy/drone-autonomy -->
<!-- about: SPR's 2027 drone workspace for ROS 2 Jazzy runs OpenVINS on D435i stereo with a camera or PX4 IMU; bench trials only, with navigation packages still skeletons. -->

ROS 2 Jazzy workspace that runs OpenVINS on Intel D435i infrared stereo plus the camera's IMU or a PX4 flight controller IMU, for the 2027 drone of team SPR (China University of Petroleum, Beijing). For offline and bench tests only; localization, perception and planning are interface skeletons.

[Repository](https://github.com/SPR-Algorithm/SPR_Drone_27) · C++ · SPR (China University of Petroleum, Beijing) · 2027 · license: not stated · last change 2026-12-14

## What you need

- Ubuntu 24.04
- ROS 2 Jazzy and the system Python 3
- Intel RealSense D435i camera
- librealsense2 SDK in a version compatible with the camera driver
- colcon, vcstool, rosdep
- OpenVINS (pinned as a Git submodule)
- External ROS packages pinned in dependencies.repos
- Optional: PX4 flight controller on a serial link, with MicroXRCEAgent

## Build and run

1. In the repository root: `source /opt/ros/jazzy/setup.bash`, then `git submodule update --init --recursive` and `vcs import . < dependencies.repos`.
2. Install dependencies: `rosdep install --from-paths src --ignore-src -r -y`.
3. Build and load: `bash build_workspace.sh --packages-up-to drone_bringup`, then `source install/setup.bash`.
4. Camera IMU trial: connect the D435i, point it at a textured scene, run `ros2 launch drone_bringup vio.launch.py` (add `rviz:=true` for a view), hold still for several seconds, then move.
5. Check output in a second sourced terminal: `ros2 topic echo /ov_msckf/odomimu --once`. A message appears once initialization and inertial propagation succeed.
6. Bag replay: add `start_camera:=false` to the launch command and run `ros2 bag play <bag>` in another terminal. The bag needs both infrared image topics and `/camera/camera/imu`.
7. PX4 IMU trial: `ros2 launch drone_bringup vio_px4.launch.py rviz:=true`. Add `start_agent:=false` if a MicroXRCEAgent is already running.
8. Calibration: build the `calibration` package, source the workspace, then see `ros2 run calibration calibrate --help`. Joint calibration and validation are `joinit_calibrate` (spelled this way) and `validate_joint`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SPR-Algorithm/SPR_Drone_27/blob/master/README.md) | Build, launch, bag replay and calibration commands |
| [`Project.md`](https://github.com/SPR-Algorithm/SPR_Drone_27/blob/master/Project.md) | Requirements and architecture |
| `docs/interfaces.md` | Interfaces between modules, draft localization interface, PX4 IMU timing and diagnostics |
| `src/drone_bringup/launch/vio.launch.py` | Launch file for D435i stereo, built-in IMU and OpenVINS |
| `src/drone_bringup/launch/vio_px4.launch.py` | Launch file for D435i stereo with the PX4 IMU |
| `src/drone_bringup/config/estimator_config.yaml` | OpenVINS estimator configuration |
| `src/drone_bringup/config/d435i-nominal-imucam.yaml` | Default camera chain: nominal D435i extrinsics plus calibration results from the team's own unit |
| `src/drone_bringup/config/d435i-imu.yaml` | IMU noise values, taken from a different D435i |
| `src/px4_bridge/README.md` | Serial link, bridge and Kalibr data recording |
| [`dependencies.repos`](https://github.com/SPR-Algorithm/SPR_Drone_27/blob/master/dependencies.repos) | Pinned versions of external ROS packages |
| [`build_workspace.sh`](https://github.com/SPR-Algorithm/SPR_Drone_27/blob/master/build_workspace.sh) | Workspace build script |
| [`AGENTS.md`](https://github.com/SPR-Algorithm/SPR_Drone_27/blob/master/AGENTS.md) | Collaboration rules |

## Good to know

- For offline and bench tests only. Accuracy on a real drone is not verified, and fast motion during initialization can cause severe drift.
- The PX4 IMU configuration tried on 2026-12-14 showed clear position divergence on the bench and is meant for debugging only.
- `drone_localization`, `drone_perception` and `drone_planning` hold only C++17 interface skeletons with no runnable nodes. `/spr/vio/odometry`, `/spr/vio/status` and local trajectories are not published.
- Camera IMU mode uses rectified 848 x 480 mono8 infrared stereo, 60 Hz requested by default, with acceleration interpolated to the 200 Hz gyroscope sample times. The depth stream is off by default.
- PX4 mode runs the infrared stereo at 848 x 480 and 30 Hz, turns the camera IMU off, and starts OpenVINS only after the first `/spr/imu` message.
- For another camera or IMU, supply a matching camera chain, IMU noise file and topics, and pass the absolute path with `config_path:=`. The shipped values are not specific to your unit.
- To replay a PX4 recording with stereo and `/spr/imu`, add `start_camera:=false start_px4_bridge:=false`. This also skips the agent.
- The README does not name the onboard computer, the flight controller model or the drone frame, and gives no accuracy figures.
- No license is stated. The repository was created 2026-10-29 and last changed 2026-12-14, so expect interfaces to change.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
