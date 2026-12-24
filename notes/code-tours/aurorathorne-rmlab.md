# Code tour: RMLAB Studio: MuJoCo test bench for C robot controllers, with the RMUC 2027 map

<!-- source: https://github.com/AuroraThorne/RMLAB -->
<!-- section: autonomy/simulation -->
<!-- about: Windows MuJoCo test bench that runs and hot reloads C controllers for a wheel-legged robot and a tunnel-crossing sentry, with the RMUC 2027 map. -->

Windows 10/11 desktop program (Python, PySide6, MuJoCo) that simulates a wheel-legged robot or a tunnel-crossing sentry, driven by a C11 controller built as a DLL. Both robots have controllers and check scripts. Motion and aiming only: no shooter or feeder wheel output. The clone link in the README names `njupt-robomasters`.

[Repository](https://github.com/AuroraThorne/RMLAB) · 2027 · license: MIT · commit `b35d937` of 2026-12-06 · [README notes](../repos/aurorathorne-rmlab.md)

## How it runs

1. `scripts/run_sim.py` reads `--robot`, `--scene`, `--spawn`, `--controller` and `--viewer` (`studio`, `native` or `headless`), then calls `run_studio` or `run_native_viewer`, or steps the simulation itself.
2. `src/rmlab/app.py`: `ensure_controller_dll` calls `build_dll` in `c_controller/build_dll.py` if the DLL is missing. That runs `python -m ziglang cc`, or gcc/clang if ziglang is not installed.
3. `src/rmlab/scene_builder.py`: `build_scene` attaches the robot MJCF to the arena with `mujoco.MjSpec`, sets the spawn pose, and stores sensor addresses and actuator IDs in `RobotHandles`.
4. `src/rmlab/c_bridge.py`: `CControllerBridge.load` copies the DLL to `c_controller/build/_shadow`, loads the copy with ctypes and calls `ctrl_init`. The copy keeps the original unlocked for rebuilds.
5. `src/rmlab/sim_runner.py`: `_physics_loop` runs in its own thread, 4 calls to `step_once` per lock. The step is 0.001 s, or at least 0.002 s on `rmuc2027`. `time_scale` sets the pace.
6. `src/rmlab/input_teleop.py`: `step_command` turns keys and mouse movement into a `SimInputCmd`: ramped velocities, gimbal targets, leg length target, and the arm, jump and spinning flags.
7. `src/rmlab/sim_runner.py`: `_build_sensor_frame` fills `SimSensorFrame`. For the wheel-legged robot, `src/rmlab/actuator_model.py` converts hip and knee angles into T1/T2 motor encoder values.
8. The DLL's `ctrl_step` returns torques in `SimMotorCmd` and 16 debug channels. Code: `c_controller/user_lqr/rm_lqr_core.c`, or `stub_controller.c` and `sentry_controller.c` in `c_controller/src/`.
9. `src/rmlab/sim_runner.py`: `_motor_cmd_to_ctrl` builds the 8 MuJoCo motor torques. `step_once` pushes a `TelemetrySample`, applies any test push to the robot body and calls `mj_step`.
10. `src/rmlab/ui/main_window.py`: an 8 ms timer redraws `viewport.py` and, every fourth tick, `oscilloscope.py` if its tab is open (about 31 Hz, not 60). The reload button rebuilds the DLL and calls `SimRunner.reload_controller`.

## Read in this order

| File | What is there |
|---|---|
| [`c_controller/include/sim_ctrl_api.h`](https://github.com/AuroraThorne/RMLAB/blob/b35d93777c4d2507997222a5637ec5ae06750abe/c_controller/include/sim_ctrl_api.h) | The contract between simulator and controller: `SimRobotConfig`, `SimSensorFrame`, `SimInputCmd`, `SimMotorCmd`, `SimDebugTelemetry`, and `ctrl_init`, `ctrl_reset`, `ctrl_step`. Has units and signs. |
| [`c_controller/src/adapter_user_lqr.c`](https://github.com/AuroraThorne/RMLAB/blob/b35d93777c4d2507997222a5637ec5ae06750abe/c_controller/src/adapter_user_lqr.c) | Thin bridge from the three `ctrl_*` functions to `rm_lqr_*`. Edit this to connect your own controller. |
| [`c_controller/user_lqr/rm_lqr_core.c`](https://github.com/AuroraThorne/RMLAB/blob/b35d93777c4d2507997222a5637ec5ae06750abe/c_controller/user_lqr/rm_lqr_core.c) | Default wheel-legged controller: 10-state LQR with gains fitted to leg length, virtual leg kinematics, jump states, gimbal PD. |
| [`c_controller/src/stub_controller.c`](https://github.com/AuroraThorne/RMLAB/blob/b35d93777c4d2507997222a5637ec5ae06750abe/c_controller/src/stub_controller.c) | Simpler reference balance controller with fixed gains. Easier to read first than the 10-state one. |
| [`c_controller/src/sentry_controller.c`](https://github.com/AuroraThorne/RMLAB/blob/b35d93777c4d2507997222a5637ec5ae06750abe/c_controller/src/sentry_controller.c) | Sentry controller: 4 omni wheels, two yaw axes, folding sequence. The top comment lists how sentry motors map to the leg-named fields. |
| [`c_controller/build_dll.py`](https://github.com/AuroraThorne/RMLAB/blob/b35d93777c4d2507997222a5637ec5ae06750abe/c_controller/build_dll.py) | Compiler call and the source list for each target: `stub`, `user_lqr`, `sentry`. |
| [`configs/`](https://github.com/AuroraThorne/RMLAB/tree/b35d93777c4d2507997222a5637ec5ae06750abe/configs) | `sim_default.yaml` (time step, torque limits, motor signs, delay, noise, VOFA+), `keymap.yaml` (keys, speeds, leg lengths), `spawn_points.yaml`. |
| [`src/rmlab/sim_runner.py`](https://github.com/AuroraThorne/RMLAB/blob/b35d93777c4d2507997222a5637ec5ae06750abe/src/rmlab/sim_runner.py) | `SimRunner`: main loop, sensor frame, torque output, scene loading, controller reload, test pushes. |
| [`src/rmlab/scene_builder.py`](https://github.com/AuroraThorne/RMLAB/blob/b35d93777c4d2507997222a5637ec5ae06750abe/src/rmlab/scene_builder.py) | `ROBOT_PROFILES` and `ARENA_XMLS`: every robot and map the program knows, plus `build_scene`. |
| [`src/rmlab/actuator_model.py`](https://github.com/AuroraThorne/RMLAB/blob/b35d93777c4d2507997222a5637ec5ae06750abe/src/rmlab/actuator_model.py) | `ActuatorTransmissionModel`: T1/T2 motor to hip/knee conversion, torque limits, CAN delay, IMU noise. |
| [`src/rmlab/c_bridge.py`](https://github.com/AuroraThorne/RMLAB/blob/b35d93777c4d2507997222a5637ec5ae06750abe/src/rmlab/c_bridge.py) | ctypes copies of the C structs, and DLL load and unload. |
| [`src/rmlab/input_teleop.py`](https://github.com/AuroraThorne/RMLAB/blob/b35d93777c4d2507997222a5637ec5ae06750abe/src/rmlab/input_teleop.py) | `TeleopController`: keys, mouse aim, speed ramps, sentry fold switch, and `scripted_override` for automated runs. |
| [`src/rmlab/ui/`](https://github.com/AuroraThorne/RMLAB/tree/b35d93777c4d2507997222a5637ec5ae06750abe/src/rmlab/ui) | PySide6 window: 3D view, key editor, scope, and a panel for motor limits, pushes, VOFA+ and CSV recording. |
| [`tools/`](https://github.com/AuroraThorne/RMLAB/tree/b35d93777c4d2507997222a5637ec5ae06750abe/tools) | `verify_model.py` and `verify_sentry.py` check the robots. `convert_urdf_to_mjcf.py` and `convert_sentry_step.py` rebuild the models from URDF and STEP files. |
| [`scripts/run_benchmark.py`](https://github.com/AuroraThorne/RMLAB/blob/b35d93777c4d2507997222a5637ec5ae06750abe/scripts/run_benchmark.py) | Runs the wheel-legged robot with the `stub` controller for 1200 steps on each of the three maps, without a window. Checks for invalid numbers and blank renders. |
| [`assets/`](https://github.com/AuroraThorne/RMLAB/tree/b35d93777c4d2507997222a5637ec5ae06750abe/assets) | Robot MJCF models and meshes, the flat and obstacle scenes, and the `rmuc2027_mjarena` map package. The sentry model was converted from South China University of Technology's open-source 2026 drawings. |

## To run it on your robot

- Your own wheel-legged controller: put the C11 files in `c_controller/user_lqr/` (every `.c` there is compiled) and edit `adapter_user_lqr.c`. Remove `rm_lqr_core.c` if your code defines the same function names.
- New robot: add an entry to `ROBOT_PROFILES` in `src/rmlab/scene_builder.py` with the MJCF path, sensor and actuator names, wheel geoms, wheel radius and spawn height. Add its key to the `--robot` choices in `scripts/run_sim.py`.
- The MJCF needs body `base_link`, free joint `root_free` and cameras `chase_cam` and `fpv`. `sim_runner.py` treats every robot except `tunnel_sentry` as wheel-legged; other layouts need new branches in `_build_sensor_frame` and `_motor_cmd_to_ctrl`.
- New controller target: add it to `resolve_sources` and the `--target` choices in `build_dll.py`, `_resolve_dll_path` in `sim_runner.py` and the robot's `controllers` list. `ensure_controller_dll` needs it only if the DLL is not `<target>.dll`.
- Leg geometry is fixed in C: `THIGH_X` -0.209853 m, `THIGH_Z` -0.007843 m, `CALF_X` 0.209853 m, `CALF_Z` -0.132157 m. Change it in both `rm_lqr_core.c` and `stub_controller.c`.
- Recompute `LQR_FIT` in `rm_lqr_core.c` for your mass and leg. The fitting script is not among the files shown. The fixed gains in `stub_controller.c` were solved for a 21.8 kg robot.
- Set `crank_ratio` (1.60), T1/T2 signs and offsets and torque limits (40 N*m joint, 12 wheel, 6 gimbal) in `configs/sim_default.yaml`. The MJCF `ctrlrange` values also cap torque. Leg length limits (0.12 to 0.30 m) are in `configs/keymap.yaml`.
- Another omni wheel sentry: change `R_chassis` (0.3111 m), `PITCH1_UPRIGHT` (1.32 rad), the wheel equations and the PD gains in `sentry_controller.c`. Wheel radius comes from `robot_info.json`.

## Worth reusing

- `sim_ctrl_api.h`, `c_bridge.py` and `build_dll.py`: run and hot reload C code from Python. Needs ziglang, gcc or clang. The unload code is written for Windows.
- `leg_fk_vmc` in `rm_lqr_core.c`: serial leg length, angle and speeds, plus force to joint torque. Needs only `math.h` and your link offsets.
- `alloc_torque` and `maximum_share` in `rm_lqr_core.c`: keep the balance torque and scale down the motion torque when motors reach their limits. Plain C.
- `ActuatorTransmissionModel` in `actuator_model.py`: two motors on one axis converted to hip and knee, with delay and noise. Needs numpy and `SimMotorCmd`.
- The fold sequence in `sentry_controller.c`: moves yaw2 and pitch1 in a safe order using angle thresholds and rate limits. Thresholds fit this sentry only.
- `assets/arena/rmuc2027_mjarena`: RMUC 2027 map with its own loader and browser viewer, MIT license. Its `pyproject.toml` asks for mujoco 3.15 or newer.

## Watch out

- Motors start armed: `TeleopController.armed` is `True`. The start-up message says to press F to enable balancing, but the first F press disarms the robot.
- In the `native` viewer keys are never released. W stays held, and F, Q and E work only once, until R resets. The fold key C and mouse aim are not connected there.
- An existing DLL is not rebuilt at start-up, even if the C source changed. Use the reload button or run `build_dll.py --target user_lqr`.
- The sentry reuses leg field names: `left_hip` is the front-left wheel and `left_wheel` is yaw1. Its fold command is `leg_len_target` below 0.16 m. Scope labels such as `Tw_L` therefore mislead.
- Both robots get the limits in `sim_default.yaml`, so sentry yaw and pitch torques are cut to 6 N*m, not the 10 and 14 N*m written as defaults in `sentry_controller.c`.
- Results are optimistic: delay and noise default to 0, orientation is exact, and wheel contact flags come from the simulator. The CAN delay setting acts only on the wheel-legged robot.
- Changing limits or `crank_ratio` in the physics panel does not update the C controller until you reload it. `dt_ctrl` also goes stale after a map change, so use `dt_s` from the sensor frame.
- `src/rmlab/telemetry.py` was not in the source shown, and parts of `step_once` and `rm_lqr_core.c` were cut. The scope's `Leg L` is the commanded length. The wheel-legged controllers put measured lengths in `dbg` 5 and 6, which no scope preset shows.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
