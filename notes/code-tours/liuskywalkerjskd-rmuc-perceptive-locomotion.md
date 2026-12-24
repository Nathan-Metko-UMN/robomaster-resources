# Code tour: RMUC-Perceptive-Locomotion: RL driving policy for a wheel-legged robot, RMUC 2027

<!-- source: https://github.com/liuskywalkerjskd/RMUC-Perceptive-Locomotion -->
<!-- section: autonomy/learning -->
<!-- about: Python code to train, test and drive a simulated wheel-legged robot over RMUC 2027 terrain using MID-360 and ToF data. Includes ONNX export and test scripts for Isaac Sim and MotrixSim. -->

Trains and runs a neural policy that drives a simulated wheel-legged robot over RMUC 2027 terrain from Livox MID-360 and 8x8 ToF data. It runs on a Linux PC with an NVIDIA GPU. Training, evaluation, driving and ONNX export are present. The file list has no embedded control or robot deployment code.

[Repository](https://github.com/liuskywalkerjskd/RMUC-Perceptive-Locomotion) · 2027 · license: not stated · commit `24f3edd` of 2026-12-19

## How it runs

1. `wheelleg/env.py` loads `assets/loco_scene.xml`, removes its motors and terrain, and adds PD actuators and simple collision boxes. Physics runs at 0.0025 s with decimation 8, so the policy acts every 20 ms.
2. `wheelleg/field.py` builds the 28 m x 16 m field. Without `WL_FIELD_DIR` it uses `practice_solids()` from `field_layout.py` plus road meshes from `rmuc2027_roads.npz`. When set, it loads external CAD meshes and hulls.
3. `wheelleg/perceived_env.py` adds the `mid360` (512 rays, 8 m) and `tof` (3.5 m) ray sensors. `PerceptionModel` in `perception.py` (not shown) turns them into a delayed 9x25 height map.
4. `wheelleg/field_driver.py` checks the checkpoint format, sets the control interface and jump trigger values, then returns the environment, its wrapper and the policy.
5. `wheelleg/modes.py` turns operator speed, gimbal yaw target and spin button into body `vx` and `wz`. Its modes are `FOLLOW`, `SPIN` and `RECOVER`. It also holds the gimbal heading in the world frame.
6. `AMEPolicy` in `wheelleg/ame.py` reads 925 values: 150 `prop`, 739 map and ToF, 36 `extra`. Map attention and a 2-layer GRU give 6 actions (4 leg joints, 2 wheels) and a speed. Reverse driving and self-righting use separate heads.
7. `scripts/train.sh` (not shown) runs the stages listed in the README: Stage 0, 1, 2, reverse, then evaluation. Stage 1 trains a teacher on exact height maps (`ame2_teacher.py`). Stage 2 trains the student on simulated sensors.
8. Training terrain comes from `wheelleg/ame2_course.py` (8 tracks x 10 difficulty rows) and `wheelleg/ame2_rmuc_env.py` (18 field corridors mirrored to both sides, plus free roaming).
9. `scripts/evaluate.py` runs `Arena` from `tasks/field_arena.py` over 6 routes at 3.6 m/s and writes pass, fail and timeout counts to JSON. `scripts/eval_ame2_suite.py` adds the obstacle course, side slopes and 75% map dropout.
10. `scripts/export_onnx.py` writes a one-step model with inputs `prop`, `pmap`, `extra`, `h_in` and outputs `action`, `speed`, `h_out`. `sim2sim_isaac.py` and `sim2sim_motrix.py` test the `.pt` checkpoint in other simulators.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/liuskywalkerjskd/RMUC-Perceptive-Locomotion/blob/24f3eddd2efce357c051cf503b74d7f1c5c52221/README.md) | Install, evaluation, driving, training and export commands. |
| [`drive_field.py`](https://github.com/liuskywalkerjskd/RMUC-Perceptive-Locomotion/blob/24f3eddd2efce357c051cf503b74d7f1c5c52221/drive_field.py) | Desktop driving window. The docstring lists all keys. Falls and marked points go to `events.csv`. |
| [`drive_web.py`](https://github.com/liuskywalkerjskd/RMUC-Perceptive-Locomotion/blob/24f3eddd2efce357c051cf503b74d7f1c5c52221/drive_web.py) | Same simulation streamed to a browser over HTTP and WebSocket, port 8765. |
| [`wheelleg/field_driver.py`](https://github.com/liuskywalkerjskd/RMUC-Perceptive-Locomotion/blob/24f3eddd2efce357c051cf503b74d7f1c5c52221/wheelleg/field_driver.py) | Shared setup for driving and evaluation. Shows which settings the released policy uses. |
| [`wheelleg/env.py`](https://github.com/liuskywalkerjskd/RMUC-Perceptive-Locomotion/blob/24f3eddd2efce357c051cf503b74d7f1c5c52221/wheelleg/env.py) | Robot model, joint names, actuator limits, collision boxes, base terrain, rewards and jump phases. |
| [`wheelleg/modes.py`](https://github.com/liuskywalkerjskd/RMUC-Perceptive-Locomotion/blob/24f3eddd2efce357c051cf503b74d7f1c5c52221/wheelleg/modes.py) | Operator inputs to chassis commands, spinning, and gimbal stabilization. |
| [`wheelleg/perceived_env.py`](https://github.com/liuskywalkerjskd/RMUC-Perceptive-Locomotion/blob/24f3eddd2efce357c051cf503b74d7f1c5c52221/wheelleg/perceived_env.py) | Simulated MID-360 and ToF sensors, and jump triggers from the perceived map. |
| [`wheelleg/ame.py`](https://github.com/liuskywalkerjskd/RMUC-Perceptive-Locomotion/blob/24f3eddd2efce357c051cf503b74d7f1c5c52221/wheelleg/ame.py) | Networks: `AME2MapEncoder`, `AMEPolicy`, `MultiHeadCritic`, `NeuralElevationMapper`. |
| [`wheelleg/ame2_teacher.py`](https://github.com/liuskywalkerjskd/RMUC-Perceptive-Locomotion/blob/24f3eddd2efce357c051cf503b74d7f1c5c52221/wheelleg/ame2_teacher.py) | Teacher network with exact simulator data, its critic, and checkpoint load and save. |
| [`wheelleg/ame2_course.py`](https://github.com/liuskywalkerjskd/RMUC-Perceptive-Locomotion/blob/24f3eddd2efce357c051cf503b74d7f1c5c52221/wheelleg/ame2_course.py) | Eight generated obstacle tracks, command generator, randomization and environment config. |
| [`wheelleg/ame2_rmuc_env.py`](https://github.com/liuskywalkerjskd/RMUC-Perceptive-Locomotion/blob/24f3eddd2efce357c051cf503b74d7f1c5c52221/wheelleg/ame2_rmuc_env.py) | Training on the RMUC field: corridor list `RMUC_BASE_CORRIDORS`, spawn checks, environment config. |
| wheelleg/field.py, field_layout.py, field_roads.py | Field geometry: CAD loader, simplified practice field, and bundled road meshes. |
| [`tasks/`](https://github.com/liuskywalkerjskd/RMUC-Perceptive-Locomotion/tree/24f3eddd2efce357c051cf503b74d7f1c5c52221/tasks) | `field_arena.py` scores the six routes. `camber_tasks.py` tests roll leveling on slopes up to 18 degrees. |
| [`scripts/`](https://github.com/liuskywalkerjskd/RMUC-Perceptive-Locomotion/tree/24f3eddd2efce357c051cf503b74d7f1c5c52221/scripts) | Training stages, evaluation, ONNX export, and Isaac Sim and MotrixSim checks. |

## To run it on your robot

- Robot model: replace `wheelleg/assets/loco_scene.xml` or set `WL_MJCF`. Keep or edit the names in `LEG_JOINTS`, `WHEEL_JOINTS`, `WHEEL_BODIES` and `WHEEL_GEOMS` in `wheelleg/env.py`.
- Actuators in `wheelleg/env.py`: legs kp 65, kd 2, 40 Nm; wheels kd 1, 5 Nm; gimbal yaw kp 8, kd 0.5, 2 Nm. The same values are typed again in `scripts/sim2sim_motrix.py`.
- Body data in `wheelleg/env.py`: `ROBOT_MASS_KG` = 19.3, the hand-fitted `BASE_BOXES`, and the 0.31 m start height. `tasks/field_arena.py` also uses a fixed 0.058 m wheel height offset.
- Sensor mounting: the simulator uses model sites `mid360_optical_frame` and `tof_front`. Both `sim2sim` scripts repeat the poses as `P_MID360_LOCAL`, `R_MID360_LOCAL`, `P_TOF_LOCAL` and `P_GIMBAL_LOCAL`.
- Speed and action scales come from `wheelleg/wall_course.py` (not shown): `SPEED`, `HIP_SCALE`, `WHEEL_SCALE`, `YAW_MAX`. The 3.6 m/s value is also typed directly in `ame.py`, `export_onnx.py` and the evaluators.
- Another field: set `WL_FIELD_DIR` to a folder with `collision_manifest.json`, `navmap.npz` and meshes. Then update `ROUTES` in `tasks/field_arena.py` and `RMUC_BASE_CORRIDORS` in `wheelleg/ame2_rmuc_env.py`.
- Real robot: you must write code that builds `prop`, `pmap` and `extra` in training order, feeds `h_out` back into `h_in`, runs every 20 ms, and converts 6 actions to motor targets. A changed robot also needs retraining.

## Worth reusing

- `AME2MapEncoder` in `wheelleg/ame.py`: attention over a 9x25 height map. Needs only PyTorch and is written for ONNX export.
- `NeuralElevationMapper` in `wheelleg/ame.py`: fills unseen map cells and gives an uncertainty value. Needs only PyTorch, but must be trained for your sensors.
- `wheelleg/field_layout.py`: simplified RMUC 2027 field as solid prisms. Needs only NumPy. The roads are separate, in `rmuc2027_roads.npz`.
- `CourseTrackCfg` in `wheelleg/ame2_course.py`: walls, stairs, beams, ripples, ramps and side slopes scaled by difficulty. Depends on `mjlab` and MuJoCo.
- `Handover` in `scripts/sim2sim_motrix.py`: plain Python state logic that decides when a fallen robot starts and ends self-righting. The thresholds suit this robot.
- `ModeCommand` in `wheelleg/modes.py`: gimbal-follow and spinning logic with rate limits. Depends on `mjlab`, but the math can be copied.

## Watch out

- Simulation only: the file list has no embedded controller, motor bus, ROS or sensor driver code. Nothing in the source shown tests the policy on hardware.
- The full CAD field is not in the file list. `evaluate.py` uses the simplified practice field unless `WL_FIELD_DIR` is set. `drive_field.py` also looks in `~/rmuc2027_assets/generated`. Compare scores only if `field` in the JSON matches.
- Some `drive_field.py` options do not change the setup: `field_driver()` ignores `--edge-speed` and gets fixed values instead of `--fast-teacher` and `--continuous-student`. Edge speed is always 0 and continuous hips are always on.
- Leg links do not collide in simulation. `env.py` calls this a simplification. Only wheels and chassis boxes touch the terrain, so leg strikes on steps are not modeled.
- `drive_web.py` listens on `0.0.0.0` by default, and no login appears in the code shown. Use it only on a trusted network. Its button labels are in Chinese.
- `field_driver.py` and `ame2_teacher.py` load checkpoints with `weights_only=False`, which can run code hidden in a file. Load only checkpoints you trust.
- Continuous hips are off by default in `env.py`. Custom scripts must set `WL_CONTINUOUS_HIPS=1`, as `field_driver.py` does. The device `cuda:0` is also fixed in several files.
- The library index lists the license as CC BY-NC-SA 4.0: credit the author, no commercial use, share changes under the same license. No license file appears in the file list.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
