# RL_aim: learned auto-aim, simulation training plus C++ robot code (team not stated)

<!-- source: https://github.com/cocla009/cod_vision_rl -->
<!-- section: vision/auto-aim -->
<!-- about: Learned auto-aim with a GRU policy, Kalman filter and drag trajectory model, including simulation training, C++17 robot code, weights and gimbal identification tools. -->

Auto-aim system that pairs simulation training (`SIM/`) with a C++17 robot program (`REAL/`). A GRU network with a Kalman filter and drag trajectory model outputs gimbal aim and fire decisions. Trained weights are referenced; the README describes live shooting tests but names no team or robot type.

[Repository](https://github.com/cocla009/cod_vision_rl) · C++ · license: not stated · last change 2026-12-23

## What you need

- Onboard computer able to run OpenVINO; the README sources `/opt/intel/openvino_2023/setupvars.sh`
- C++17 compiler and CMake
- ONNX Runtime for the aiming policy
- Python 3 for the tools, with PyTorch for training and export
- For training: an RTX 4090, local or cloud, is what the README names; the launch script adapts batch size to GPU memory
- Calibrated camera, IMU and gimbal encoders (models not stated in the README)
- Embedded controller that speaks the project's serial protocol v1 or v2

## Build and run

1. Build in `REAL/`: `cmake -B build -DCMAKE_BUILD_TYPE=Release`, then `cmake --build build -j"$(nproc)"` and `ctest --test-dir build --output-on-failure`.
2. Calibrate with `calib_camera`, `calib_handeye` and `calib_imu_encoders` from `REAL/build/`. Results go in `REAL/configs/robot_calib.yaml`.
3. In `REAL/`, with firing disabled, identify gimbal dynamics: `./build/gimbal_sysid --config configs/robot_calib.yaml --protocol 2 --enable-ff`, then `python3 tools/sysid/fit_gimbal_sysid.py logs/sysid/<session_dir>`.
4. Copy the measured values into the robot and train YAML files in `SIM/configs/`, then run `tests/test_real2sim_foundation.py` and `tests/test_v3_pipeline.py` from `SIM/`.
5. If retraining is needed: `bash SIM/train/launch_real2sim_v24_cloud.sh`. It starts from `REAL/model/best/v3_final.pt` and fits batch size to GPU memory.
6. Export from `SIM/` with `PYTHONPATH=. python3 -u -m train.export_v3_onnx_cli`; the README lists the full flags. Muzzle speed, delays and fire threshold can change here without retraining.
7. In `REAL/`, run `./build/calib_preflight_check --config configs/robot_calib.yaml`, source the OpenVINO script, then `./build/real_aim_app --config configs/robot_calib.yaml`. Add `--debug-view` for a display.
8. After shooting, analyze the logs: `python3 SIM/tools/bbx_to_real2sim_sysid.py REAL/logs/blackbox/blackbox_*.bbx`.

## Where things are

| Path | What is there |
|---|---|
| `REAL/README.md` | Detailed build and tool manual for the robot side |
| `REAL/docs/01_OVERALL_PLAN.md` | Overall project plan |
| `REAL/docs/02_MODULES_OVERVIEW.md` | Summary of all modules |
| `REAL/docs/03_DEV_WORKFLOW.md` | Development workflow |
| `REAL/docs/04_MY_FIELD_TODO.md` | Open tasks that need a person at the robot |
| `REAL/docs/05_MCU_SYNC_SPEC.md` | Specification the embedded controller must follow |
| `REAL/model/best/` | Best robot-tested model: ONNX files, `.pt` weights, baked scalars and robot metrics |
| `REAL/configs/robot_calib.yaml` | Robot calibration and configuration file |
| `REAL/tools/sysid/` | Gimbal system identification tools |
| `SIM/configs/` | Robot and training configurations for simulation |
| `SIM/train/` | Training launch script and ONNX export |
| `SIM/tools/bbx_to_real2sim_sysid.py` | Reads `.bbx` logs and reports muzzle speed, plate visibility and firing delay |

## Good to know

- The policy combines a 2x320 GRU, a Kalman filter aligned to camera exposure time, a differentiable four-plate trajectory with air drag, and residual and fire-control heads. Hidden state is 686 values.
- YOLO on OpenVINO handles detection and an SJTU-style hybrid reprojection PnP step estimates pose. The README gives about 0.7 ms per policy inference on one thread, in a 100 Hz loop.
- Training uses DAgger, which imitates an oracle, although the GitHub description says RL. Stage A trains the whole network; Stage B freezes the backbone and physical estimation heads and tunes only the fire residual.
- Example values are for the authors' robot: pitch limits -24 to +28 degrees, nominal muzzle speed 24.0 m/s, firing delay 52 ms warm and 67 ms cold. Another robot needs its own calibration and gimbal identification.
- Export checks PyTorch against ONNX Runtime over 10 recurrent steps and requires error below 1e-4.
- When updating code on the robot computer, do not overwrite its local `tunables.aim_trim` values, such as `yaw_bias_rad` and `pitch_bias_rad`.
- The README gives no hit rate. It says robot metrics are stored in `REAL/model/best/`; this note is based on the README and top-level file list only.
- No license is stated, so ask the author about reuse terms. Team, season, camera model and onboard computer model are also not given.
- The repository was created 2026-12-15 and last changed 2026-12-23. It has 0 stars, and its docs include a task list for the next AI agent, so expect changes.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
