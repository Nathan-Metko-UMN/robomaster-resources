# tita_rl: Isaac Gym reinforcement learning code for the TITA wheel-legged robot (DDTRobot)

<!-- source: https://github.com/DDTRobot/tita_rl -->
<!-- section: autonomy/learning -->
<!-- about: Isaac Gym reinforcement learning code from Direct Drive Tech for its TITA wheel-legged robot, with training, playback, ONNX export and an example checkpoint. -->

Trains a reinforcement learning control policy for TITA, a wheel-legged robot, in Isaac Gym. Published by the manufacturer, Direct Drive Tech. Covers training, playback and ONNX export; Webots tests and deployment on the real robot are in a separate repository, tita_rl_sim2sim2real.

[Repository](https://github.com/DDTRobot/tita_rl) · Python · license: MIT · last change 2025-11-04

## What you need

- NVIDIA GPU; the authors tested on an RTX 3060
- Ubuntu with the NVIDIA driver (Ubuntu version not stated)
- CUDA: README table says 12.5, install section says 12.0
- TensorRT 8.6.0 (the authors' choice for CUDA 12.0)
- Isaac Gym, downloaded from NVIDIA
- Anaconda with Python 3.8
- PyTorch 1.10.0+cu113, torchvision 0.11.1+cu113, torchaudio 0.10.0+cu113
- For simulation transfer tests: Webots 2023 and ROS2 Humble
- For the real robot: TITA with Jetson Orin NX and TensorRT

## Build and run

1. Install the NVIDIA driver, Anaconda, CUDA, TensorRT and Isaac Gym. Check the installation with `nvidia-smi`.
2. Create and activate the environment: `conda create -n <env> python=3.8`, then `conda activate <env>`. Add `<path>/anaconda3/envs/<env>/lib` to `LD_LIBRARY_PATH`.
3. `pip3 install torch==1.10.0+cu113 torchvision==0.11.1+cu113 torchaudio==0.10.0+cu113 -f https://download.pytorch.org/whl/cu113/torch_stable.html`, then `pip install -e .` in `isaacgym/python`.
4. Test Isaac Gym from `isaacgym/python/examples`: `python 1080_balls_of_solitude.py`. Balls falling to the ground mean it works.
5. Get the code: `git clone https://github.com/DDTRobot/tita_rl.git`, then `cd tita_rl`.
6. Train without the viewer: `python train.py --task=tita_constraint --headless`. Results are saved under `logs`.
7. Copy a trained file such as `model_10000.pt` from `logs` to the repository root, then run `python simple_play.py --task=tita_constraint`.
8. Convert the ONNX file for Webots tests: `/usr/src/tensorrt/bin/trtexec --onnx=test.onnx --saveEngine=model_gn.engine`. Continue in `tita_rl_sim2sim2real`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/DDTRobot/tita_rl/blob/master/README.md) | Setup, training and playback steps, in Chinese |
| [`maybe_problems.md`](https://github.com/DDTRobot/tita_rl/blob/master/maybe_problems.md) | Notes on setup problems; the README sends readers here when something fails |
| [`train.py`](https://github.com/DDTRobot/tita_rl/blob/master/train.py) | Training entry point |
| [`simple_play.py`](https://github.com/DDTRobot/tita_rl/blob/master/simple_play.py) | Plays back a trained policy |
| [`export_policy_as_onnx.py`](https://github.com/DDTRobot/tita_rl/blob/master/export_policy_as_onnx.py) | ONNX export script |
| [`configs/tita_constraint_config.py`](https://github.com/DDTRobot/tita_rl/blob/master/configs/tita_constraint_config.py) | Configuration for TITA, named like the `tita_constraint` task |
| [`envs/legged_robot.py`](https://github.com/DDTRobot/tita_rl/blob/master/envs/legged_robot.py) | Robot simulation environment; a version named no_constrains is next to it |
| [`algorithm/`](https://github.com/DDTRobot/tita_rl/tree/master/algorithm) | `np3o.py` and `ppo.py`, the training algorithms |
| [`modules/`](https://github.com/DDTRobot/tita_rl/tree/master/modules) | Network code: actor-critic, recurrent, estimator, depth backbone, transformer |
| [`runner/`](https://github.com/DDTRobot/tita_rl/tree/master/runner) | Training loops and rollout storage |
| [`resources/tita/`](https://github.com/DDTRobot/tita_rl/tree/master/resources/tita) | TITA URDF and STL meshes: base plus four parts per leg |
| [`tita_example_10000.pt`](https://github.com/DDTRobot/tita_rl/blob/master/tita_example_10000.pt) | Example trained checkpoint |

## Good to know

- The training code is based on the open-source LocomotionWithNP3O project by zeonsunlightyu.
- This is a commercial robot's code, not a RoboMaster team's. The README does not mention RoboMaster, a gimbal, a shooter or the power limit.
- The included robot model is TITA only. For your own balancing infantry, expect to supply a new URDF and meshes and to change the configuration. The README has no guide for this.
- Training with the viewer open is very slow on an RTX 3060 because GPU memory runs short. The authors recommend `--headless`.
- If Isaac Gym does not respond, the README suggests `sudo prime-select nvidia` and setting `VK_ICD_FILENAMES` to `/usr/share/vulkan/icd.d/nvidia_icd.json`.
- The README gives no training time, reward explanation, walking speed or other measured result.
- The README does not explain when `test.onnx` is created or how to run `export_policy_as_onnx.py`. Read that script and `simple_play.py` before the TensorRT step.
- DDTRobot has separate training repositories for its TITATIT robot: `titatit_rl` (quadruped mode) and `quadruped-wheel-titatit-rl` (four wheeled legs).
- MIT license. Last change 2025-11-04. The README says an English version is planned but not yet available.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
