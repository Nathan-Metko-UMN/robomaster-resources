# TorqueControllerForRollGimbal: 200 Hz MPC for a dual-yaw gimbal, Transistor (Beihang)

<!-- source: https://github.com/BUAA-Transistor-alg/TorqueControllerForRollGimbal -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: C++17 torque MPC at 200 Hz for a big yaw, small yaw and pitch gimbal with locked roll, with offline simulation, Python bindings and live control, by Transistor (Beihang University). -->

C++17 model predictive torque controller for a vehicle gimbal with big yaw, roll, small yaw and pitch joints. Roll is mechanically locked, so it drives three axes. By Transistor (Beihang University). Includes offline simulation, Python bindings, tests and a live device mode. The README does not name a RoboMaster robot type.

[Repository](https://github.com/BUAA-Transistor-alg/TorqueControllerForRollGimbal) · C++ · Transistor (Beihang University) · license: not stated · last change 2026-12-20

## What you need

- CMake 3.16 or newer and a C++17 compiler
- Python 3 with NumPy for the bindings
- PyBullet for the visual interface
- PyTorch and a policy checkpoint, only for the `rl` mode
- Linux for live control (shared memory and process signals)
- BirdCamLink serial server `bcl_serial_comm_server`, deployed separately, for live control
- Gimbal with big yaw, roll, small yaw and pitch joints, roll mechanically locked
- Motor, IMU and main controller models are not stated in the README

## Build and run

1. Build from the repository root: `cmake -S . -B build -DCMAKE_BUILD_TYPE=Release`, then `cmake --build build -j`.
2. Test without hardware: `ctest --test-dir build --output-on-failure`, then `python3 tests/roll_locked_python_check.py` and the two `tests/ui_mpc_*_check.py` scripts.
3. Simulate with the interface: `python3 python/visualization/ui.py --mode mpc`. Without `--device` it does not touch the robot.
4. Simulate the combined three-axis motion: `build/mpc_rotation --simulate`.
5. To use the C++ library, run `cmake --install build --prefix "$PWD/build/gimbal-control"`, then build the installed `example` folder with `CMAKE_PREFIX_PATH` set to that prefix.
6. Before live use, read `ROLL_LOCKED_BRINGUP.md`, check roll lock, calibration and clear range, confirm the server publishes `/bcl_serial_comm`, set small yaw and pitch to hold, idle the capture channel, and stop other writers.
7. Read the live state without taking control: `python3 python/read_device_state.py --period 0.05 --samples 1`.
8. Take live control: `python3 python/visualization/ui.py --device --mode mpc`. Keep both flags: `--device` alone enters direct torque mode. Return near the takeover pose and stop before pressing `q`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/BUAA-Transistor-alg/TorqueControllerForRollGimbal/blob/main/README.md) | Build steps, interfaces, live-control procedure and warnings |
| [`ROLL_LOCKED_BRINGUP.md`](https://github.com/BUAA-Transistor-alg/TorqueControllerForRollGimbal/blob/main/ROLL_LOCKED_BRINGUP.md) | Live deployment, protection conditions and large-disturbance testing |
| `include/RobotController.h` | Top-level C++ interface: target sequences, capture control, grouped MCU, IMU and MPC state |
| `include/gimbal_control/mpc_controller.hpp` | `MpcController`, which runs the 200 Hz control thread inside the calling process |
| `examples/mpc_controller/` | Three-axis example, combined rotation example, and notes on timing and error handling |
| `src/gimbal_control/` | Control service, three-axis position preview and separate pitch controller |
| `python/visualization/ui.py` | Interface for simulation (`mpc`, `torque`, `pid`, `rl`) and live control |
| `python/mpc/` | Python three-degree-of-freedom MPC and interface settings |
| `python/identification/roll_locked_fit.py` | Offline parameter identification for the locked-roll model |
| `python/params.py` | Inertia values taken from CAD |
| `data/roll_locked_model_real.npz` | Default model parameters for this team's vehicle |
| [`DYNAMICS.md`](https://github.com/BUAA-Transistor-alg/TorqueControllerForRollGimbal/blob/main/DYNAMICS.md) | By its name, the dynamics notes; contents not reviewed |

## Good to know

- Safety: C++ `start()` writes to the real gimbal with no checks on control ownership, data age, target range, temperature, travel or torque limits, and takes no write lock. Close all other control programs first.
- The README titles the project a vehicle-mounted bird photography tracking gimbal and refers to capture control. It never mentions RoboMaster, projectiles or a shooter.
- Big yaw targets are world-frame azimuth; small yaw and pitch targets are joint angles. Roll is always commanded to 0 N·m, so the mechanical lock carries the load.
- The Python preview takes a 20 x 3 array of joint positions in radians at 10 ms spacing, covering 10 to 200 ms ahead. The last point is held afterwards.
- On exit, small yaw and pitch return to the embedded controller with a target of zero. Head pitch rate reached 9.875 rad/s after a release from a raised pose. Zeroing all torques can let pitch drop.
- For another robot, redo the calibration, inertia, load compensation and model parameters. The defaults fit one vehicle, including an equivalent roll lock angle of 0.0092934 rad.
- The default model parameters come from a simplified simulation with CAD inertia. Position mapping, load compensation and short-term prediction correction were set from measured data.
- The README links `FIELD_VALIDATION.md` for measured step response, prediction error and calibration range, but that file is not in the top-level listing.
- No license is stated, so ask the team about reuse terms. The repository was created 2026-11-23 and last changed 2026-12-20.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
