# rm_sim_26: ROS 2 Jazzy and Gazebo Harmonic sentry simulation, 2026 season

<!-- source: https://github.com/Neomelt/rm_sim_26 -->
<!-- section: autonomy/simulation -->
<!-- about: ROS 2 Jazzy and Gazebo Harmonic simulation of a 2026 omni wheel sentry on the RMUC 2025 field, with CAD-based inertia and a simulated Livox Mid-360. -->

Gazebo simulation of an omni wheel sentry with a big yaw, small yaw and pitch gimbal on the RMUC 2025 field, made for a vision group's navigation work. Geometry and most masses come from the SolidWorks assembly. It launches with TF, lidar and IMU topics, but joint limits, PID gains and pitch inertia are still estimates. Team not named.

[Repository](https://github.com/Neomelt/rm_sim_26) · Python · 2026 · license: not stated · last change 2026-08-22

## What you need

- Ubuntu 24.04
- ROS 2 Jazzy
- Gazebo Sim Harmonic
- Optional: NVIDIA GPU with driver, for the RGL lidar mode
- Optional: RGLGazeboPlugin (git submodule), for the RGL lidar mode

## Build and run

1. For RGL lidar only: run `git submodule update --init --recursive`, then compile RGLGazeboPlugin. The README gives no compile commands for it.
2. In `config/sim_config.yaml` set `lidar_mode` to `auto` (default, uses RGL if an NVIDIA GPU is found), `rgl` or `gpu_lidar`.
3. In the same file keep `robot_model: "sentry"` (default), or use `mecanum_car` for the older mecanum wheel test car.
4. Build with `colcon build`.
5. Run `source install/setup.bash`.
6. Start with `ros2 launch rm_sim_26 rmuc_2025_sim.launch.py`, the only launch file still maintained.
7. Drive the chassis with Twist messages on `/cmd_vel`. Move the gimbal with Float64 positions on `/gimbal/big_yaw/cmd_pos`, `/gimbal/small_yaw/cmd_pos` and `/gimbal/pitch/cmd_pos`.
8. After changing the model, check inertia with `python3 scripts/check_inertia.py models/sentry/model.sdf`.

## Where things are

| Path | What is there |
|---|---|
| `config/sim_config.yaml` | Lidar mode and robot model selection |
| [`config/`](https://github.com/Neomelt/rm_sim_26/tree/master/config) | Simulation mode and topic bridge settings |
| [`launch/`](https://github.com/Neomelt/rm_sim_26/tree/master/launch) | Launch files; use `rmuc_2025_sim.launch.py` |
| `models/sentry/` | Sentry model with GLB meshes; `model.sdf` has comments on where each mass came from |
| [`models/`](https://github.com/Neomelt/rm_sim_26/tree/master/models) | Robot and field models |
| [`worlds/`](https://github.com/Neomelt/rm_sim_26/tree/master/worlds) | Gazebo world files |
| [`plugin/`](https://github.com/Neomelt/rm_sim_26/tree/master/plugin) | Livox Mid-360 scan pattern files |
| `scripts/omni_drive.py` | Converts `/cmd_vel` to four wheel speeds; holds the `SIGN` direction constant |
| `scripts/check_inertia.py` | Computes inertia about each joint axis from the SDF |
| `scripts/cad/` | CAD processing scripts, own README, and `recolor.py` for model colors |
| [`mujoco/`](https://github.com/Neomelt/rm_sim_26/tree/master/mujoco) | Present in the file list but not explained in the README |

## Good to know

- Mass: the 35.44 kg CAD total is unreliable because it includes non-solid clearance-check parts. The README puts the real CAD structure at 25.59 kg and the simulated model at 27.51 kg. It says to weigh the real robot.
- Purchased parts had wrong CAD masses (M3508 with gearbox 60.7 g against about 365 g real). Corrections are already in `model.sdf`.
- Inertia about each axis: big yaw 0.2368, small yaw 0.0185, pitch 0.0149 kg·m². Pitch is an estimate. Use these as starting values for identification, since CAD leaves out rotor inertia, friction, belt stretch and backlash.
- Layout: four 152 mm omni wheels in an X, 245 mm from the center. Big yaw is a DM4310 with a 1:1 timing belt, slip ring and no hard stop. Small yaw is a direct-drive GM6020. Pitch is a DM4310 with a linkage.
- The Mid-360 is tilted 60° and turns with the big yaw, not the chassis, so navigation code must use the moving TF from `base_link` to `gimbal_link` to `livox_lidar`.
- Still to be measured on the real robot: small yaw and pitch limits, pitch mass and inertia, gimbal PID gains, and the Mid-360 optical center offset (estimated under 50 mm). The README gives pitch mass as 1.2 kg in one place and 1.0 kg in another.
- Collision shapes are coarse: cylinders for chassis and gimbal, spheres for wheels. The startup camera view is also on the to-do list.
- The GitHub description says mecanum chassis, but the default sentry model uses omni wheels. If the robot drives the wrong way, flip `SIGN` in `scripts/omni_drive.py`. Robot arm simulation is out of scope.
- No license is stated, so ask the author about reuse terms. The README lists no ROS package dependencies or install commands, and does not describe shooting or a referee system simulation.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
