# rmcs_rl: ONNX reinforcement learning policy runner for RMCS, Alliance (NJUST)

<!-- source: https://github.com/Alliance-Algorithm/rmcs_rl -->
<!-- section: autonomy/learning -->
<!-- about: Runs ONNX reinforcement learning policies inside Alliance's RMCS framework. YAML mapping, startup checks, threaded inference, sim2sim, and wheel-legged and deformable infantry models. -->

A C++ component package that runs trained ONNX policies inside RMCS, the robot control framework of team Alliance. It reads observations, builds history frames, infers on the CPU and publishes actions. Policies for a wheel-legged robot and a deformable infantry are included. Training code is not part of it.

[Repository](https://github.com/Alliance-Algorithm/rmcs_rl) · C++ · Alliance (Nanjing University of Science and Technology) · license: MIT · last change 2026-12-23

## What you need

- A working RMCS workspace with `rmcs_executor` and its other dependencies already built
- ONNX Runtime 1.20.0 (CMake downloads it on the first build and checks its SHA-256)
- A robot controller that runs under RMCS and exchanges data through its interfaces
- For the offline checker: Python 3 with `pyyaml`, `onnx`, `onnxruntime`, `numpy`; ROS is not needed
- For sim2sim: an external simulator that exchanges data over stdin/stdout

## Build and run

1. Put the package in `rmcs_ws/src/` of an RMCS workspace and build its dependencies, such as `rmcs_executor`, first.
2. Build with `build-rmcs --packages-select rmcs_rl`.
3. If a machine needs the ONNX Runtime libraries, run `./tool/install_rl_deps.sh local` on it, or `./tool/install_rl_deps.sh remote` for the default remote host. Add a host name after `remote` to choose another.
4. In the robot's executor YAML, add `rmcs_rl::RlBridge -> rl_bridge` to `components`. Copy the parameter section from `config/executor.yaml` and set `rl_model_path`.
5. List `observations` in the training order. Provide a `bool` enable interface and a `std::size_t` reset counter, and make the controller fall back safely when actions are NaN.
6. Check offline: `python3 tool/check_policy.py --config "$CONFIG" --model "$MODEL" --deployment-receipt "$DEPLOYMENT_RECEIPT"`.
7. Test sim2sim with `rmcs_rl::PipeFeedback`, the robot controller and `RlBridge`, with the executor set to `clock: stepped`.
8. Start with `set-robot <config name>`, then `launch-rmcs`. Make the first real runs at low speed with an emergency stop ready.

## Where things are

| Path | What is there |
|---|---|
| `config/executor.yaml` | Reference for all component parameters, with comments in Chinese |
| `src/rl_bridge.cpp` | RlBridge component: scheduling, session handling, interface registration |
| `src/rl_bridge/` | Config parsing, observation building, history buffer, action publishing, action delay lookup |
| `src/policy/` | ONNX model loading, metadata checks, background inference worker |
| `src/simulation/` | PipeFeedback component for sim2sim over stdin/stdout |
| `src/mirror/` | StateMirror component: publishes joint, IMU, vector and diagnostic data as ROS messages |
| `tool/check_policy.py` | Offline check of YAML, ONNX model and deployment receipt |
| `tool/simulation/wheel_leg_latency_bench.cpp` | Benchmark for the delay from observation submit to first use of the action |
| `tool/mirror/state_mirror_client.py` | Read-only Foxglove client for StateMirror, with recording playback |
| [`models/`](https://github.com/Alliance-Algorithm/rmcs_rl/tree/main/models) | Published policies: `wheel_leg/` (V28 and V31 series), `deformable/` (SPS and Transformer series) |
| [`model_receipts/`](https://github.com/Alliance-Algorithm/rmcs_rl/tree/main/model_receipts) | Deployment receipts: model hash, training checkpoint, observation contract |
| [`AGENTS.md`](https://github.com/Alliance-Algorithm/rmcs_rl/blob/main/AGENTS.md) | Branch, commit, pull request and folder rules for contributors |

## Good to know

- It depends on RMCS and is not a standalone runner. A team on another framework would have to replace the component and interface layer.
- No robot-specific names or constants are in the components. For another robot, change the YAML observation and action maps and supply a policy trained for that robot.
- Startup checks cover model input and output shapes, expected metadata, `policy_hz`, observation scaling, normalization and clipping. The observation order must match training.
- Executor, policy and history rates must divide evenly at each level. The README example runs the executor at 1000 Hz. If the model declares `policy_hz`, it must equal `policy_rate`.
- Inference runs in its own thread. If the lock is busy, that cycle's submission is skipped, so the control loop does not wait on inference when submitting or fetching.
- Actions older than `max_action_age`, from before a reset, or with non-finite values are not published. The output becomes NaN with `valid = false`, which the controller must handle.
- An inference error latches `healthy` to false until the reset counter changes.
- The README gives no latency figures, robot test results, hardware specifications, or link to the training repository. It says every model has a deployment receipt, but names a receipt folder only for the wheel-legged models.
- MIT license. The repository was created 2026-08-29 and last changed 2026-12-23. The README and parameter comments are in Chinese.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
