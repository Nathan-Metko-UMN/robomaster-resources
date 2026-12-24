# rmua_rl: learned drone navigation for RMUA 2026 (HITSZcjh)

<!-- source: https://github.com/HITSZcjh/rmua_rl -->
<!-- section: autonomy/drone-autonomy -->
<!-- about: RMUA 2026 drone navigation code with a CUDA quadrotor simulator, differentiable-physics and reinforcement learning training, and ROS/Docker deployment. -->

Simulation, training and ROS/Docker deployment code for an autonomous quadrotor in the RMUA 2026 drone contest. GitHub user HITSZcjh describes it as a national first prize entry. It covers a CUDA simulator, two training methods, a trained checkpoint and an ONNX policy with C++ controller nodes.

[Repository](https://github.com/HITSZcjh/rmua_rl) · C++ · 2026 · license: not stated · last change 2026-07-10 · **[Code tour](../code-tours/hitszcjh-rmua-rl.md)**

## What you need

- Linux with an NVIDIA GPU (recommended); driver must support CUDA 11.8
- Conda with Python 3.11
- PyTorch 2.6.0, torchvision 0.21.0, torchaudio 2.6.0 (cu118 builds)
- numpy 1.26.4, opencv-python 4.6.0.66, setuptools 81.0.0
- tensorboard, tqdm, pyyaml
- `rsl_rl`, installed from the copy in `RL/rsl_rl`
- Docker for deployment; the ROS workspace builds with `catkin_make`
- ONNX Runtime 1.16.3 (library included in the ROS workspace)

## Build and run

1. Create the environment: `conda create -n py311_rmua python=3.11 -y`, then `conda activate py311_rmua`.
2. Install PyTorch: `python -m pip install torch==2.6.0 torchvision==0.21.0 torchaudio==2.6.0 --index-url https://download.pytorch.org/whl/cu118`
3. Build the simulator: in `Env/src` run `python -m pip install -e . --no-build-isolation`. From the root: `python -m pip install tensorboard tqdm pyyaml`, then `python -m pip install --force-reinstall "setuptools==81.0.0"`.
4. In `RL/rsl_rl` run `python -m pip install -e .`, then `python -m pip install --force-reinstall "numpy==1.26.4" "opencv-python==4.6.0.66"`.
5. From the repository root, train with `python DiffPhys/learn.py` (differentiable physics) or `python RL/learn.py` (reinforcement learning). Settings are in each folder's `configs/`.
6. Set `eval: checkpoint:` in `config_diff.yaml` or `config_rl.yaml`, then run `python DiffPhys/play.py` or `python RL/play.py`. For ONNX output, also set `export_onnx` in `config_rl.yaml`.
7. View logs with `tensorboard --logdir RL/log_data` or `tensorboard --logdir DiffPhys/log_data`.
8. Deploy: `cd deployments`, `docker build -t basic_test:latest .`, `./run_basic_dev_with_mounts.sh`. Prefix the script with `BUILD_IMAGE=0` or `COMPILE_WS=0` to skip a build, or append `bash` for a shell.

## Where things are

| Path | What is there |
|---|---|
| [`Env/`](https://github.com/HITSZcjh/rmua_rl/tree/master/Env) | CUDA quadrotor simulator and visualization; kernels are in `Env/src/*.cu` |
| [`DiffPhys/`](https://github.com/HITSZcjh/rmua_rl/tree/master/DiffPhys) | Differentiable-physics training (`learn.py`), evaluation (`play.py`) and configs |
| [`RL/learn.py`](https://github.com/HITSZcjh/rmua_rl/blob/master/RL/learn.py) | Reinforcement learning entry point; `RL/play.py` evaluates and exports ONNX |
| [`RL/configs/`](https://github.com/HITSZcjh/rmua_rl/tree/master/RL/configs) | Environment and RL settings, including checkpoint and export paths |
| [`RL/checkpoint3699.pth`](https://github.com/HITSZcjh/rmua_rl/blob/master/RL/checkpoint3699.pth) | Included trained checkpoint |
| [`RL/rsl_rl/`](https://github.com/HITSZcjh/rmua_rl/tree/master/RL/rsl_rl) | Bundled `rsl_rl` library, with PPO, MDPO and distillation code |
| [`path_point/`](https://github.com/HITSZcjh/rmua_rl/tree/master/path_point) | Waypoint YAML files for training and testing, split by course section |
| [`deployments/readme.md`](https://github.com/HITSZcjh/rmua_rl/blob/master/deployments/readme.md) | Further deployment, packaging and image loading instructions |
| [`deployments/rmua_ws/src/basic/`](https://github.com/HITSZcjh/rmua_rl/tree/master/deployments/rmua_ws/src/basic) | Flight control nodes: RL, differentiable-physics, PX4 and MPC controllers, stage logic, and `v12.onnx` |
| [`deployments/rmua_ws/src/FAST_LIO/`](https://github.com/HITSZcjh/rmua_rl/tree/master/deployments/rmua_ws/src/FAST_LIO) | FAST-LIO lidar-inertial odometry, plus files named for AirSim-to-Livox and point-cloud-to-depth conversion |
| [`deployments/rmua_ws/src/imu_gps_odometry/`](https://github.com/HITSZcjh/rmua_rl/tree/master/deployments/rmua_ws/src/imu_gps_odometry) | IMU and GPS odometry with an ESKF |
| [`deployments/rmua_ws/src/airsim_ros/`](https://github.com/HITSZcjh/rmua_rl/tree/master/deployments/rmua_ws/src/airsim_ros) | AirSim ROS message and service definitions |

## Good to know

- No license is stated for the repository as a whole. The bundled `rsl_rl`, FAST_LIO and ONNX Runtime folders carry their own license files, so ask the author before reusing the rest.
- The README gives no flight speeds, success rates, training times or GPU memory needs. It links a Bilibili video: https://www.bilibili.com/video/BV1rtNn6GEmQ/
- The README does not explain the network inputs, rewards or controller design. Expect to read the code and YAML configs.
- The deployment workspace uses AirSim ROS messages, which points to a simulator target. The README names no real airframe, flight controller or onboard computer.
- Waypoint files appear tied to numbered sections of the RMUA course (1-3, 3-5, 5-8, after 8). Another course would need new waypoints and probably retraining.
- Run training and evaluation from the repository root; `checkpoint` and `resume` paths are normally relative to it.
- If importing `quadsim_cuda` fails, check PyTorch and CUDA first, then repeat the install in `Env/src`.
- On a machine without a display, set `show_depth` to `false` in the config before evaluation.
- The README credits DiffPhysDrone, rsl_rl, acados and sru-navigation-learning as support or inspiration.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
