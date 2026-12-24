# Code tour: RM2026 engineer energy unit assembly: vision, planning, simulation, HKUST ENTERPRIZE

<!-- source: https://github.com/hkustenterprize/RM2026-Engineer-Assembly-Algorithm -->
<!-- section: vision/engineer-vision -->
<!-- about: ROS 2 and MuJoCo code that locates the RM2026 exchange station from camera keypoints and plans engineer arm moves, with training and synthetic data tools; no real-robot drivers. -->

Python ROS 2 Humble workspace that finds the exchange station from RGB keypoints and plans 6-joint arm moves; the operator does the insertion. It runs on an onboard computer or PC against a MuJoCo simulation. Training and Blender data tools are included. The real-hardware backend is not published.

[Repository](https://github.com/hkustenterprize/RM2026-Engineer-Assembly-Algorithm) · ENTERPRIZE (Hong Kong University of Science and Technology) · 2026 · license: MIT · commit `7fb7609` of 2026-08-13

## How it runs

1. Setup: copy `system_config.example.yaml` to `system_config.yaml` in `runtime/core/arm_exchange_core/`, then build with the scripts in `runtime/scripts/`. `load_config()` in `__init__.py` reads the file and stops with an error if it is missing.
2. `runtime/host/launch/sim_host.launch.py` starts the simulator, `planning_node` and `task_node`. `perception_node` and `operator_input` start only with `enable_perception:=true` and `enable_operator_input:=true`.
3. `mujoco_engine/simulator.py` reads `simulation_config.yaml`, loads the scene and its five plugins (camera mount, TF, arm, operator, station), and provides two 640x640 cameras at 30 fps plus `/joint_states`.
4. `runtime/host/arm_exchange_host/perception_node.py` takes one camera (`camera_side`, default `left`). `YoloHRNetBackend` finds the station box and 12 keypoints, `PnPEstimator` solves the pose, and TF moves it into `arm_base`.
5. `runtime/host/arm_exchange_host/task_node.py` is the third host node. Its source was not in the part read for this tour; read it with the `.msg` files to see how operator input, station pose and planning requests connect.
6. Approach: `planning_node.py` answers `/host/planning/approach_request` on `/host/planning/approach_result`. It imports `plan_joint_path_bitstar` from `planning/type2.py`; config sets a 1.0 s planner timeout and a 2.0 s move.
7. Constrained move: `/host/planning/type3_request` goes to `Type3Planner` in `planning/type3.py`, set to 5 deg roll samples. The result has a 6.0 s trajectory sampled every 1 ms and a table of joint positions named `q_sweep`.
8. Recovery: `planning_node.py` answers `/host/planning/recovery_request`. Config sets a 0.15 m extraction and a 0.10 m side release, both in 0.01 m steps.
9. Output: `host_output_from_trajectory_point()` in `ros_utils.py` builds `ArmHost2MCUMsg` with host state, 6 positions and 6 velocities. `ArmPlugin` in `arm_exchange_sim/arm.py` is configured for `/host/arm/host_output` with PID and torque limits.
10. Offline model path: `src/blender/pipeline/` renders and composes labelled images, `src/nn/` trains YOLO26-s and LiteHRNet, and the two `export_openvino.py` files export the models that perception loads.

## Read in this order

| File | What is there |
|---|---|
| [`runtime/README.md`](https://github.com/hkustenterprize/RM2026-Engineer-Assembly-Algorithm/blob/7fb7609aa6b5a8b1992d32e14bc17d24d1a15578/runtime/README.md) | Setup and launch guide for the full ROS 2 and MuJoCo workflow; start here |
| [`runtime/core/arm_exchange_core/system_config.example.yaml`](https://github.com/hkustenterprize/RM2026-Engineer-Assembly-Algorithm/blob/7fb7609aa6b5a8b1992d32e14bc17d24d1a15578/runtime/core/arm_exchange_core/system_config.example.yaml) | Main settings: arm geometry, joint limits, masses, collision shapes, cameras, detector, keypoint positions, planning |
| [`runtime/host/launch/sim_host.launch.py`](https://github.com/hkustenterprize/RM2026-Engineer-Assembly-Algorithm/blob/7fb7609aa6b5a8b1992d32e14bc17d24d1a15578/runtime/host/launch/sim_host.launch.py) | Top launch file with the perception, operator input, keyboard and config path arguments |
| [`runtime/interfaces/msg/`](https://github.com/hkustenterprize/RM2026-Engineer-Assembly-Algorithm/tree/7fb7609aa6b5a8b1992d32e14bc17d24d1a15578/runtime/interfaces/msg) | All custom messages: planning requests and results, operator input, arm control, host and embedded controller link |
| [`runtime/host/arm_exchange_host/task_node.py`](https://github.com/hkustenterprize/RM2026-Engineer-Assembly-Algorithm/blob/7fb7609aa6b5a8b1992d32e14bc17d24d1a15578/runtime/host/arm_exchange_host/task_node.py) | Task node, between the operator, perception and planning (source not read for this tour) |
| [`runtime/host/arm_exchange_host/perception_node.py`](https://github.com/hkustenterprize/RM2026-Engineer-Assembly-Algorithm/blob/7fb7609aa6b5a8b1992d32e14bc17d24d1a15578/runtime/host/arm_exchange_host/perception_node.py) | Camera input, detection, pose in `arm_base`, debug overlay window |
| [`runtime/host/arm_exchange_host/planning_node.py`](https://github.com/hkustenterprize/RM2026-Engineer-Assembly-Algorithm/blob/7fb7609aa6b5a8b1992d32e14bc17d24d1a15578/runtime/host/arm_exchange_host/planning_node.py) | Approach, Type III and recovery planning services built on request and result topics |
| [`runtime/host/arm_exchange_host/ros_utils.py`](https://github.com/hkustenterprize/RM2026-Engineer-Assembly-Algorithm/blob/7fb7609aa6b5a8b1992d32e14bc17d24d1a15578/runtime/host/arm_exchange_host/ros_utils.py) | `JOINT_NAMES` and conversions between ROS messages and numpy arrays |
| [`runtime/core/arm_exchange_core/arm_model.py`](https://github.com/hkustenterprize/RM2026-Engineer-Assembly-Algorithm/blob/7fb7609aa6b5a8b1992d32e14bc17d24d1a15578/runtime/core/arm_exchange_core/arm_model.py) | `ArmModel`: analytic inverse kinematics with 8 branches, forward kinematics, inverse dynamics |
| [`runtime/core/arm_exchange_core/planning/`](https://github.com/hkustenterprize/RM2026-Engineer-Assembly-Algorithm/tree/7fb7609aa6b5a8b1992d32e14bc17d24d1a15578/runtime/core/arm_exchange_core/planning) | `type2.py` approach planner, `type3.py` constrained planner, `viterbi.py`, `collision.py` |
| [`runtime/core/arm_exchange_core/perception/`](https://github.com/hkustenterprize/RM2026-Engineer-Assembly-Algorithm/tree/7fb7609aa6b5a8b1992d32e14bc17d24d1a15578/runtime/core/arm_exchange_core/perception) | `detector.py` with the YOLO plus HRNet backend, `pose.py` with the PnP solver |
| [`runtime/core/arm_exchange_core/trajectory.py`](https://github.com/hkustenterprize/RM2026-Engineer-Assembly-Algorithm/blob/7fb7609aa6b5a8b1992d32e14bc17d24d1a15578/runtime/core/arm_exchange_core/trajectory.py) | Quintic trajectory sampling and `FixedDurationParameterizer` |
| [`runtime/sim/arm_exchange_sim/`](https://github.com/hkustenterprize/RM2026-Engineer-Assembly-Algorithm/tree/7fb7609aa6b5a8b1992d32e14bc17d24d1a15578/runtime/sim/arm_exchange_sim) | Arm exchange simulation: plugins, MuJoCo models, `config/simulation_config.yaml`, station panel, keyboard input |
| [`runtime/sim/mujoco_engine/`](https://github.com/hkustenterprize/RM2026-Engineer-Assembly-Algorithm/tree/7fb7609aa6b5a8b1992d32e14bc17d24d1a15578/runtime/sim/mujoco_engine) | Reusable MuJoCo and ROS 2 engine that loads plugins from YAML |
| [`src/nn/`](https://github.com/hkustenterprize/RM2026-Engineer-Assembly-Algorithm/tree/7fb7609aa6b5a8b1992d32e14bc17d24d1a15578/src/nn) | YOLO and LiteHRNet training, inference and OpenVINO export; `hrnet/experimental/` holds side experiments |
| [`src/blender/`](https://github.com/hkustenterprize/RM2026-Engineer-Assembly-Algorithm/tree/7fb7609aa6b5a8b1992d32e14bc17d24d1a15578/src/blender) | Blender 4.5.0 scene, `configs/example.yaml` (Chinese comments) and the rendering pipeline |

## To run it on your robot

- Arm geometry: set `arm.dh`, `tool.tcp_offset_6_tcp` (0.03, 0, 0.12 m), `joint_limits` and per-link `dynamics` in `system_config.yaml`. A `null` limit pair marks a continuous joint (joints 4 and 6 here).
- Inverse kinematics: `ArmModel.solve_ik()` is a closed-form solution that uses only `a[2]`, `a[3]` and `d[3]` as link lengths, with a fixed reach check of 0.055 to 0.92 m. An arm with another joint layout needs a new solver.
- IK branch: `planning.exchange.ik_branches` is `[7]`, and `planning_node.py` requires exactly one entry. Choose the branch that suits your arm's posture and joint limits.
- Collision: replace the three arm capsules (radii 0.03, 0.03, 0.015 m) and the station mesh names under `collision` in `system_config.yaml`.
- Cameras: change topics and `frame_id` under `perception.camera_sources`. Your driver must publish `CameraInfo` with real calibration, and TF must link the camera optical frame to `arm_base`.
- Target: a different station needs new 3D points in `keypoint_schemas.exchange_12pt`, new `planning.type3.exchange_trajectory` sizes, and retrained models.
- Hardware: write your own node or driver for `/host/arm/host_output`, `/joint_states` and `/mcu/arm/state`. In this release the MuJoCo `ArmPlugin` fills that role.
- Simulation: replace the arm XML under `runtime/sim/arm_exchange_sim/model/`, then the joint and motor names, PID gains and torque limits (80, 80, 80, 30, 20, 20) in `simulation_config.yaml`. `JOINT_NAMES` is fixed in `ros_utils.py`.

## Worth reusing

- `trajectory.py`: quintic sampling of positions, velocities and accelerations through waypoints. Needs only numpy.
- `joint_space.py`: joint limits, angle wrapping and trajectory unwrapping for mixed bounded and continuous joints. Needs only numpy.
- `arm_model.py`: batched kinematics and inverse dynamics for a 6-joint arm with this layout. Needs numpy, scipy, `joint_space.py` and `transform.py`.
- `runtime/sim/mujoco_engine/`: ROS 2 package described as a reusable, YAML-driven MuJoCo engine with plugins. Needs MuJoCo and ROS 2.
- `src/nn/yolo/pose2detect.py`: converts a YOLO pose dataset to a box-only dataset, with class filtering. Needs only PyYAML.
- `src/blender/pipeline/` with `configs/example.yaml`: synthetic images with keypoint labels, random pose, lighting and occlusion checks. Needs Blender 4.5.0 and your own scene.

## Watch out

- The default launch starts no vision and no keyboard input: both `enable_perception` and `enable_operator_input` are `false`. Perception also needs model weights downloaded separately.
- Weight names do not match: the example config expects `weights/litehrnet30_v11.0_openvino_model`, but the README release table lists LiteHRNet-30 v9.1. Fix `hrnet_model` after downloading.
- `FixedDurationParameterizer` spaces waypoints evenly over a set time and checks no joint speed or acceleration limits. Add such limits before driving a real arm.
- The wrist capsule covers only 0.05 m along the tool axis, while the tool point is 0.12 m out. The configured arm capsules do not reach the tool point, so check gripper and held-unit clearance yourself.
- In `planning_node.py`, an approach request whose pose is not in `arm_base` raises `ValueError`. `main()` catches only `KeyboardInterrupt`, so a bad request can stop the node.
- `recovery.allow_degraded_release` is `true` by default. Read the recovery code in `planning_node.py` to see which checks it relaxes before using it on hardware.
- Several `hrnet/experimental/configs/` files use absolute paths from the authors' server, and three import `pillar_models`, which is not in the file tree. Use the two configs in `hrnet/configs/` instead.
- Blender `example.yaml` disagrees with itself: `skip_prob` is 0.80 but its comment says 50%, and pillar `min_visible` is 2 in one place and 3 in another. Check `src/blender/pipeline/` for which one applies.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
