# Code tour: Fly me2the Moon (BIT): RMUA 2025-2026 AirSim drone racing stack, ROS Noetic

<!-- source: https://github.com/BIT-Fly-me2the-Moon/IntelligentUAVChampionship2025_FLM -->
<!-- section: autonomy/drone-autonomy -->
<!-- about: ROS Noetic drone racing stack for DJI's AirSim simulator, with GPS, IMU and lidar fusion, SUPER and IPC planning, YOLOv8 detection and an acados MPC that outputs rotor PWM. -->

ROS Noetic workspace that flies a simulated drone through DJI's AirSim race: state estimation, mapping, planning, detection and an acados MPC that outputs rotor PWM. It runs on an Ubuntu PC next to the simulator. It is a working team tree with old variants and personal paths. The state machine and `tracker.py` were not visible for this tour.

[Repository](https://github.com/BIT-Fly-me2the-Moon/IntelligentUAVChampionship2025_FLM) · Fly me2the Moon (Beijing Institute of Technology) · 2025 · license: not stated · commit `415fad2` of 2026-03-15 · [README notes](../repos/bit-fly-me2the-moon-intelligentuavchampionship2025-flm.md)

## How it runs

1. Simulator: start RoboMaster's `IntelligentUAVChampionshipSimulator`. `README.md` lists its topics: cameras, IMU, lidar, GPS, `/airsim_node/initial_pose`, `/airsim_node/end_goal`, and the takeoff service.
2. Control: `control_robomaster_ac.launch` in `uav_control/launch/` starts two nodes: `ekf_robomaster.py` (`pose_estimator`) and `tracking_robomaster_ac.py` (`track_mpc`).
3. Estimation: `EKF_Estimator` in `ekf_robomaster.py` runs a 19-state filter on IMU data plus position fixes, relative to the initial pose. It publishes `/fused_pose` and `/wind_local`.
4. Position source: `ekf_robomaster.py` skips GPS in `/state_machine` codes 26, 27, 36, 37 and takes `/localization_odom` in 23, 26, 27, 33, 36, 37. FAST_LIO's `global_localization.py` probably publishes it (not visible); the README steps do not start it.
5. Local planner: `ipc_robomaster.launch` runs `ipc_node` (`IPC/src/main.cpp`, `PlannerClass`, 6 spinner threads) on raw lidar and `/fused_pose`, with `param_robomaster.yaml`. An old README note says its optimizer is turned off and only the map is used.
6. Second planner: `robomaster_demo.launch` runs SUPER's `fsm_node` with `robomaster.yaml` and also starts `ipc_node`. It takes goals on `/goal`, replans at 15 Hz and limits speed to 12 m/s. The README's three steps do not mention it.
7. Detection: `yolov8.launch` or `onnx.launch` in `numget/launch/` runs YOLOv8 on the `front_left` and `back_right` cameras at 0.85 confidence. The scripts were not visible.
8. Mission: `state_machine_robomaster.py` in `state_machine/scripts/` is started last. The other nodes read an Int8 code on `/state_machine`. The script was not visible, so the meaning of each code is unknown here.
9. Reference: `tracking_robomaster_ac.py` takes `/mpc_trajectory_ipc` in codes 8-14, 23, 26-28, 33, 36-38, sampled from the nearest point. In all other codes it takes `/mpc_trajectory`, sampled by elapsed time. Their publishers were not visible.
10. Output: each `/fused_pose` message calls `timer_callback` in `tracking_robomaster_ac.py`. `TrackerMPC_FULL_AC` solves for four thrusts, which are divided by `quad._T_max` and sent to `/airsim_node/drone_1/rotor_pwm_cmd`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/BIT-Fly-me2the-Moon/IntelligentUAVChampionship2025_FLM/blob/415fad2aa030b0698c7870ad1011c453391bb58f/README.md) | Start commands, Docker and ROS setup, simulator topic list, drone mass, inertia and motor constants |
| [`flm_dev/src/control/uav_control/launch/control_robomaster_ac.launch`](https://github.com/BIT-Fly-me2the-Moon/IntelligentUAVChampionship2025_FLM/blob/415fad2aa030b0698c7870ad1011c453391bb58f/flm_dev/src/control/uav_control/launch/control_robomaster_ac.launch) | Race entry point for the estimator and the MPC tracker |
| [`flm_dev/src/control/uav_control/script/ekf_robomaster.py`](https://github.com/BIT-Fly-me2the-Moon/IntelligentUAVChampionship2025_FLM/blob/415fad2aa030b0698c7870ad1011c453391bb58f/flm_dev/src/control/uav_control/script/ekf_robomaster.py) | `EKF_Estimator`: fuses IMU with GPS or lidar position and converts wind to the local frame |
| [`flm_dev/src/control/uav_control/script/tracking_robomaster_ac.py`](https://github.com/BIT-Fly-me2the-Moon/IntelligentUAVChampionship2025_FLM/blob/415fad2aa030b0698c7870ad1011c453391bb58f/flm_dev/src/control/uav_control/script/tracking_robomaster_ac.py) | Trajectory sampling (`Traj`), MPC call, motor order mapping and PWM output |
| [`flm_dev/src/control/uav_control/script/function_model/`](https://github.com/BIT-Fly-me2the-Moon/IntelligentUAVChampionship2025_FLM/tree/415fad2aa030b0698c7870ad1011c453391bb58f/flm_dev/src/control/uav_control/script/function_model) | `tracker.py`, `quadrotor_control.py` and `quad/` drone parameter files (contents not visible) |
| [`flm_dev/c_generated_code/`](https://github.com/BIT-Fly-me2the-Moon/IntelligentUAVChampionship2025_FLM/tree/415fad2aa030b0698c7870ad1011c453391bb58f/flm_dev/c_generated_code) | Generated acados C solver `quadrotor_mpc` with two example main programs |
| [`flm_dev/src/state_machine/scripts/`](https://github.com/BIT-Fly-me2the-Moon/IntelligentUAVChampionship2025_FLM/tree/415fad2aa030b0698c7870ad1011c453391bb58f/flm_dev/src/state_machine/scripts) | Mission logic: `state_machine_robomaster.py` for the race, `state_machine.py` as the other version (not visible) |
| [`flm_dev/src/state_machine/config/path.yaml`](https://github.com/BIT-Fly-me2the-Moon/IntelligentUAVChampionship2025_FLM/blob/415fad2aa030b0698c7870ad1011c453391bb58f/flm_dev/src/state_machine/config/path.yaml) | Recorded routes, factory detours, node graph `adj_matrix` and 12 start poses, in world coordinates |
| [`flm_dev/src/IPC-3D/IPC/`](https://github.com/BIT-Fly-me2the-Moon/IntelligentUAVChampionship2025_FLM/tree/415fad2aa030b0698c7870ad1011c453391bb58f/flm_dev/src/IPC-3D/IPC) | `ipc_node`: A* search, safe flight corridor and linear MPC. Race settings are in `config/param_robomaster.yaml` |
| [`flm_dev/src/super_planner/`](https://github.com/BIT-Fly-me2the-Moon/IntelligentUAVChampionship2025_FLM/tree/415fad2aa030b0698c7870ad1011c453391bb58f/flm_dev/src/super_planner) | SUPER planner from HKU MaRS Lab. Race settings are in `config/robomaster.yaml`, with Chinese comments on most keys |
| [`flm_dev/src/rog_map/`](https://github.com/BIT-Fly-me2the-Moon/IntelligentUAVChampionship2025_FLM/tree/415fad2aa030b0698c7870ad1011c453391bb58f/flm_dev/src/rog_map) | ROG-Map occupancy grid used by SUPER. Its `config.hpp` lists every parameter and default |
| [`flm_dev/src/FAST_LIO/`](https://github.com/BIT-Fly-me2the-Moon/IntelligentUAVChampionship2025_FLM/tree/415fad2aa030b0698c7870ad1011c453391bb58f/flm_dev/src/FAST_LIO) | Lidar-inertial odometry. Race settings are in `config/mid360_robomaster.yaml` |
| [`flm_dev/src/numget/`](https://github.com/BIT-Fly-me2the-Moon/IntelligentUAVChampionship2025_FLM/tree/415fad2aa030b0698c7870ad1011c453391bb58f/flm_dev/src/numget) | YOLOv8 detection nodes, PyTorch and ONNX versions |
| [`flm_dev/src/waypoint_recorder/`](https://github.com/BIT-Fly-me2the-Moon/IntelligentUAVChampionship2025_FLM/tree/415fad2aa030b0698c7870ad1011c453391bb58f/flm_dev/src/waypoint_recorder) | Waypoint recording tool; its launch file runs `waypoint_mem.py` (script not visible) |
| [`flm_dev/src/airsim_ros/`](https://github.com/BIT-Fly-me2the-Moon/IntelligentUAVChampionship2025_FLM/tree/415fad2aa030b0698c7870ad1011c453391bb58f/flm_dev/src/airsim_ros) | Simulator messages and services, such as `RotorPWM` and `Takeoff` |
| [`flm_dev/src/control/uav_control/script/tracking_gazebo.py`](https://github.com/BIT-Fly-me2the-Moon/IntelligentUAVChampionship2025_FLM/blob/415fad2aa030b0698c7870ad1011c453391bb58f/flm_dev/src/control/uav_control/script/tracking_gazebo.py) | Variant for PX4 in Gazebo that sends body rates and thrust through MAVROS |

## To run it on your robot

- Paths: replace `/home/fractal/IntelligentUAVChampionshipBase/...` in the README commands, `ipc_robomaster.launch` and `robomaster_demo.launch`.
- Drone model: edit `function_model/quad/quad_robomaster.yaml` (contents not visible), then check whether the acados solver must be regenerated. README values: 0.9 kg, 0.18 m motor to center, 11079.03 rpm maximum.
- Motor order: `timer_callback` in `tracking_robomaster_ac.py` maps solver outputs 0-3 to motors 2, 3, 0, 1. AirSim order is 0 front right, 1 rear left, 2 front left, 3 rear right.
- Output: for a real flight controller, replace the `RotorPWM` publisher. `tracking_gazebo.py` shows the MAVROS version, using `AttitudeTarget` body rates and thrust.
- Sensor topics: change `/airsim_node/drone_1/...` in `ekf_robomaster.py`, `ipc_robomaster.launch`, `robomaster_demo.launch`, `robomaster.yaml`, `mid360_robomaster.yaml` and the `numget` launch files.
- Lidar: `mid360_robomaster.yaml` sets `lidar_type` 4, 32 scan lines, 0.5 m blind range, 100 m detection range and a lidar offset of [0, 0, -0.05] m. Change these for another sensor.
- Course: `path.yaml` holds world coordinates for this one map, so record new routes for another. `state_machine_robomaster.launch` has its `path.yaml` load commented out, so check where the race script gets its route.
- Speed and clearance: `robomaster.yaml` sets 12 m/s, 12 m/s^2 and a 0.3 m robot radius. `param_robomaster.yaml` sets `mpc_v` [7.0, 8.0, 9.5], a 1.0 m A* grid and 3.3 m obstacle expansion.

## Worth reusing

- `MPCPlannerClass` (`IPC/include/mpc.h`, `mpc.cpp`): linear MPC with jerk input and corridor constraints. Needs Eigen, OsqpEigen and ROS parameters under `/ipc_node/mpc/`.
- `Traj` in `tracking_robomaster_ac.py`: samples a path by nearest point or by time. Needs NumPy, rospy and the `ius_msgs/Trajectory` message.
- `EKF_Estimator` in `ekf_robomaster.py`: IMU and position fusion in Python. Needs CasADi, SciPy and rospy; remove the race state codes first.
- `rog_map`: sliding occupancy grid that takes a point cloud and odometry topic. Needs PCL and Eigen; the headers state LGPL v3 or later.
- `robomaster.yaml` with `super_core/config.hpp` and `traj_opt/config.hpp`: SUPER settings for simulated flight at up to 12 m/s. Not checked against upstream SUPER.

## Watch out

- No wind message means no motor output: `timer_callback` in `tracking_robomaster_ac.py` reads `wind_local_msg` without a None check. Wind comes from a `/debug/` topic, and the README says the match server opens only topics named in the rules.
- GPS check: `gnss_callback` in `ekf_robomaster.py` reports no signal whenever x, y and z are all below 0.01 m. Valid fixes where all three are negative are dropped, and so is start point 1 before takeoff.
- Motor safety: PWM is capped at 0.99 but has no lower limit. `tracking_robomaster_ac.py` checks no solver status and has no timeout if `/fused_pose` stops.
- Planner values disagree: `robomaster.yaml` uses 1.64 kg while the README gives 0.9 kg. It also sets `penna_max_acc_thr` and `penna_min_acc_thr`, but `traj_opt/config.hpp` reads `penna_thr`, which stays at its -1.0 default.
- Broken or idle variants: `param_real.yaml` still has Git merge conflict markers, so `ipc_real.launch` cannot load it. `tracking.py`, used by `control.launch`, computes commands but its publish line is commented out.
- Possibly missing files: the README links `docs/startup_flow.md`, and `numget` loads `scripts/weights/best.pt` or `best.onnx`. Neither folder appears in the file list.
- Setup: build acados with the flags at the end of `README.md`. The first workspace build fails until you source `devel` and build again (AirSim messages). Docker submissions may not use a GUI, but the IPC, SUPER and YOLO launch files start RViz.
- License: none is stated for the repository, and the README says it is for internal team use. SUPER and ROG-Map headers state LGPL v3 or later; the acados files are BSD 2-Clause. Ask before reusing the team's own code.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
