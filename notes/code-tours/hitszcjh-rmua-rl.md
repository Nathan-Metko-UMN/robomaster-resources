# Code tour: rmua_rl: training and ROS deployment for fast drone flight, RMUA 2026

<!-- source: https://github.com/HITSZcjh/rmua_rl -->
<!-- section: autonomy/drone-autonomy -->
<!-- about: Code tour of an RMUA 2026 drone project: CUDA simulator, differentiable and PPO training, and a ROS 1 workspace that flies an AirSim drone with MPC and a learned policy. -->

Trains a depth-image flight policy in a CUDA quadrotor simulator, then flies it from a ROS 1 workspace in Docker against an AirSim drone. Training needs an NVIDIA GPU; the README recommends Linux and CUDA 11.8. The trainers, simulator internals and policy node were not shown for this tour.

[Repository](https://github.com/HITSZcjh/rmua_rl) · 2026 · license: not stated · commit `9ac9657` of 2026-07-10 · [README notes](../repos/hitszcjh-rmua-rl.md)

## How it runs

1. Build: `Env/src/setup.py` compiles `quadsim.cpp`, `quadsim_kernel.cu` and `dynamics_kernel.cu` into the Python module `quadsim_cuda`, which offers depth rendering, nearest-obstacle search and forward and backward dynamics.
2. Differentiable training: `DiffPhys/learn.py` reads `DiffPhys/configs/`: 196 drones, `dynamics: point`, `keep_grad: true`, 150 timesteps, target speed 10, model `DeepModel` with an `sru` memory of 192 units.
3. RL training: `RL/learn.py` reads `RL/configs/`: PPO, 4096 drones, `dynamics: full`, policy `CustomVisionActorCritic`, start weights `RL/checkpoint3699.pth` with `freeze_stem: true`. `RL/play.py` evaluates and exports ONNX.
4. Deployment start: `basic/launch/basic.launch` starts depth, odometry, MPC and trajectory nodes at once, then `px4controller_node` after 3 s, `stage_manager` after 5 s and `uav_rl_controller_node` after 10 s.
5. State estimate: `imu_gps_odometry.cpp` waits for `/airsim_node/initial_pose`, predicts an error-state Kalman filter on each IMU message, corrects it with GPS, and publishes `/odom_imu_high_freq`.
6. Depth input: `FAST_LIO/src/gps_odom_depth.cpp` motion-corrects each 100 ms lidar scan with that odometry, merges the last 2 scans, and publishes an 80 x 20 range image on `/body_range_image`.
7. Stages: `basic/src/stage.cpp` compares GPS with the last waypoint of the current path file and publishes the stage number on `/mission/current_stage`. Stage 0 ends within 1.5 m after 0.2 s; later stages end within 3.0 m.
8. Stage 0 control: `basic/scripts/uav_mpc_node.py` follows `/uav_mpc/trajectory_cmd` with an acados MPC (30 steps of 0.04 s, 100 Hz loop) and publishes rotor commands on `/uav/px4_cmd` with `pwm_mode` true. It is silent in other stages.
9. Policy control: `basic/src/uav_rl_controller.cpp` is the learned-policy node in the launch file. Its source was not shown, so its inputs, model path and active stages must be checked there.
10. Output: `basic/src/px4controller.cpp` runs at 100 Hz, turns velocity, acceleration, body-rate or direct PWM commands into four rotor values from 0 to 1, and publishes `/airsim_node/drone_1/rotor_pwm_cmd`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/HITSZcjh/rmua_rl/blob/9ac9657334817ad0bac6db3520bca59e5f864bf3/README.md) | Install, training, evaluation and Docker commands (Chinese) |
| [`RL/configs/`](https://github.com/HITSZcjh/rmua_rl/tree/9ac9657334817ad0bac6db3520bca59e5f864bf3/RL/configs) | `config_env.yaml` (simulator) and `config_rl.yaml` (rewards, curriculum, policy, PPO, checkpoint paths) |
| RL/learn.py, RL/play.py, RL/rl_env_wrapper.py | RL training entry, evaluation and ONNX export, and the environment wrapper |
| [`DiffPhys/`](https://github.com/HITSZcjh/rmua_rl/tree/9ac9657334817ad0bac6db3520bca59e5f864bf3/DiffPhys) | Differentiable-physics training: `learn.py`, `play.py`, `model.py` and its own configs |
| [`Env/env_cuda.py`](https://github.com/HITSZcjh/rmua_rl/blob/9ac9657334817ad0bac6db3520bca59e5f864bf3/Env/env_cuda.py) | Python side of the simulator; `Env/vis.py` holds visualization |
| [`Env/src/`](https://github.com/HITSZcjh/rmua_rl/tree/9ac9657334817ad0bac6db3520bca59e5f864bf3/Env/src) | CUDA and C++ kernels; `quadsim.cpp` lists every function exposed to Python |
| [`RL/rsl_rl/rsl_rl/modules/vision_actor_critic.py`](https://github.com/HITSZcjh/rmua_rl/blob/9ac9657334817ad0bac6db3520bca59e5f864bf3/RL/rsl_rl/rsl_rl/modules/vision_actor_critic.py) | The project's vision policy classes, added to a bundled copy of rsl_rl |
| [`path_point/`](https://github.com/HITSZcjh/rmua_rl/tree/9ac9657334817ad0bac6db3520bca59e5f864bf3/path_point) | Waypoint files for three course sections (two training variants and a center line each), plus `8_after_0602.yaml`; `deployments/path_point/` holds the deployment set |
| [`deployments/readme.md`](https://github.com/HITSZcjh/rmua_rl/blob/9ac9657334817ad0bac6db3520bca59e5f864bf3/deployments/readme.md) | Docker build, packaging and image loading notes; see also `Dockerfile` and `run_basic_dev_with_mounts.sh` |
| [`deployments/rmua_ws/src/basic/launch/basic.launch`](https://github.com/HITSZcjh/rmua_rl/blob/9ac9657334817ad0bac6db3520bca59e5f864bf3/deployments/rmua_ws/src/basic/launch/basic.launch) | Deployment start point: shows which nodes run and which are commented out |
| [`deployments/rmua_ws/src/basic/src/`](https://github.com/HITSZcjh/rmua_rl/tree/9ac9657334817ad0bac6db3520bca59e5f864bf3/deployments/rmua_ws/src/basic/src) | `px4controller.cpp`, `stage.cpp`, `uav_rl_controller.cpp`, `uav_diff_controller.cpp`, `keyboard_control.cpp` |
| [`deployments/rmua_ws/src/basic/scripts/`](https://github.com/HITSZcjh/rmua_rl/tree/9ac9657334817ad0bac6db3520bca59e5f864bf3/deployments/rmua_ws/src/basic/scripts) | `uav_mpc_node.py` (acados MPC) and `uav_trajectory_demo.py` |
| [`deployments/rmua_ws/src/basic/msg/`](https://github.com/HITSZcjh/rmua_rl/tree/9ac9657334817ad0bac6db3520bca59e5f864bf3/deployments/rmua_ws/src/basic/msg) | `Px4Controller`, `Stage`, `TrajectoryCommand` and `PositionCommand` messages |
| [`deployments/rmua_ws/src/imu_gps_odometry/`](https://github.com/HITSZcjh/rmua_rl/tree/9ac9657334817ad0bac6db3520bca59e5f864bf3/deployments/rmua_ws/src/imu_gps_odometry) | 15-state error-state Kalman filter for IMU and GPS |
| [`deployments/rmua_ws/src/FAST_LIO/src/`](https://github.com/HITSZcjh/rmua_rl/tree/9ac9657334817ad0bac6db3520bca59e5f864bf3/deployments/rmua_ws/src/FAST_LIO/src) | FAST-LIO plus added nodes: `gps_odom_depth.cpp`, `pointcloud2depth.cpp`, `airsim_to_livox.cpp`, `debug.cpp` |
| [`deployments/rmua_ws/src/airsim_ros/`](https://github.com/HITSZcjh/rmua_rl/tree/9ac9657334817ad0bac6db3520bca59e5f864bf3/deployments/rmua_ws/src/airsim_ros) | AirSim message and service definitions, including `RotorPWM` and `Takeoff` |

## To run it on your robot

- Airframe in `uav_mpc_node.py`: mass `m = 0.9` kg, arm `L = 0.18 / sqrt(2)` m, inertia `J`, torque ratio `km = 0.01329`, and maximum force per rotor `Fmax = 12.537` N.
- Thrust and mixing in `px4controller.cpp`: the factor `0.018145` maps acceleration to throttle, and `mix_mat_` fixes motor order and spin direction. Retune the velocity, attitude and rate gains in the same file.
- Topics: the nodes shown use fixed `/airsim_node/drone_1/...` names in their source. Another simulator or a real drone needs new topics and a replacement for the `airsim_ros/RotorPWM` output.
- Lidar view: `gps_odom_depth.cpp` fixes 80 x 20 pixels, 360 degrees of yaw, and pitch from +40 to -19 degrees. Keep it matched to `width` and `height` in `config_env.yaml` and to the simulator's renderer.
- Lidar timing: `gps_odom_depth.cpp` assumes 10 Hz scans, evenly timed points in array order, and a stamp at scan end. Set `lidar_scan_duration` and `lidar_stamp_at_scan_end` for another sensor.
- Course: edit the waypoint files in `path_point/` and `deployments/path_point/`, `trajectory.paths` in both `config_env.yaml` files, and `traj_files` in `stage.cpp`, which uses absolute `/root/rmua2026/path_point/` paths.
- Frames: gravity is +9.81 on z in the MPC and thrust is negative in `px4controller.cpp`, so z points down. Convert first if your odometry uses z up.
- Filter noise: the `ErrorStateKalmanFilter` constructor call in `imu_gps_odometry.cpp` sets gravity and IMU and GPS noise, including a GPS position value of `0.5*10`.

## Worth reusing

- `px4controller.cpp`: cascaded velocity, attitude and rate controller with velocity, acceleration, body-rate, PWM and default hover modes. Needs ROS 1, Eigen and the `basic` and `airsim_ros` messages.
- `gps_odom_depth.cpp`: motion-corrected lidar scan to range image. Needs ROS 1, PCL, OpenCV, tf and odometry that covers the scan time.
- `imu_gps_odometry/`: small IMU and GPS error-state Kalman filter. `eskf.hpp` itself needs only Eigen; the node needs ROS 1.
- `uav_mpc_node.py`: quadrotor MPC with rotor force rates as inputs. Needs acados, CasADi, SciPy and ROS 1.
- `Env/src/`: batched CUDA depth rendering and drone dynamics with a backward pass. Needs PyTorch and CUDA; the README uses 2.6.0 with CUDA 11.8.
- `stage.cpp`: simple waypoint-file stage switcher. Needs ROS 1, yaml-cpp and the `basic/Stage` message.

## Watch out

- This flies a simulated drone. Despite its name, `px4controller.cpp` does not talk to a PX4 autopilot; it sends rotor PWM to AirSim.
- `px4controller.cpp` has no command or sensor timeout. If a controller node dies, the last command stays active until a new one arrives or the stage changes. A stage change forces a 0.5 s position hold.
- FAST-LIO mapping is commented out in `basic.launch`. By default only `gps_odom_depth` runs from that package, so position comes from GPS and IMU, not lidar odometry.
- `eval.checkpoint` in `config_rl.yaml` points to `RL/log_data/rl/2026-07-09_18-28-18/model_5350.pt`, which is not in the file tree. No `.onnx` file is listed either, so expect to train and export first.
- In `uav_mpc_node.py` the cost matrix `Vx` covers position and angular velocity only. The velocity weight set in `update_Q_weights` therefore does not make the MPC track velocity references.
- `uav_mpc_node.py` and `stage.cpp` use raw GPS position, not the filtered position. The MPC also prints position and error at 100 Hz once it has a trajectory.
- `airsim_to_livox.cpp` says it spreads point times over 0.1 s, but `time_span_ns = 0` gives every point the same time. FAST-LIO then gets no per-point timing for motion correction.
- No top-level license file is listed. The bundled `rsl_rl`, `FAST_LIO` and `onnxruntime` folders each have their own `LICENSE`; ask the author before reusing the project's own code.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
