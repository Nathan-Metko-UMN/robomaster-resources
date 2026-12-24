# TorqueController: MPC yaw torque control for a gimbal, Transistor (Beihang University)

<!-- source: https://github.com/BUAA-Transistor-alg/TorqueController -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: C++17 library that controls gimbal yaw torque by MPC from a Linux onboard computer, with IMU and MCU data fusion, demos and PyTorch parameter identification. -->

C++17 library for a Linux onboard computer that controls gimbal yaw torque on a RoboMaster robot. It fuses a separate high-rate IMU with slower MCU data over USB serial, solves an MPC problem and sends commands from a background thread. By Beihang's Transistor team, with demos, a self-test and parameter identification scripts.

[Repository](https://github.com/BUAA-Transistor-alg/TorqueController) · C++ · Transistor (Beihang University) · license: not stated · last change 2026-12-14

## What you need

- Linux onboard computer
- Embedded controller (MCU) connected over USB serial; board model not stated
- Separate IMU on USB serial; model not stated
- g++ with C++17, CMake, libudev
- Ceres Solver (version not stated)
- For the `test_control` viewer, on by default in a standalone build: `libsdl2-dev`, `libgl-dev`, `libfreetype6-dev`, `fonts-dejavu-core`
- For Python scripts: `pygame`, `numpy`; `torch` only for parameter identification

## Build and run

1. Install the dependencies, then build with `bash ./build.sh` (runs cmake and `make -j$(nproc)`). Outputs go to `build/`.
2. If the IMU is mounted rotated 180 degrees about Y, build with `cmake -S . -B build -DIS_INFANTRY_2=ON` then `cmake --build build -j2`. The option is off by default.
3. Test without hardware: `ctest --test-dir build --output-on-failure`, and `./build/test_control --demo` to view a simulated chassis and gimbal pose.
4. With hardware connected, run `./build/tcs_test_serial` to check that yaw, pitch, temperature and chassis IMU data arrive from the MCU.
5. Run `./build/pitch_calibration` to get the linear pitch mapping. Record motion with `python/scripts/collect_sysid_data.py`, then fit J, tau_c, b and tau_d with `python/scripts/param_ident.py`.
6. Put the fitted values into `src/control_demo.cpp`, `pygame_control_mpc.py` and your `tcs::RobotController` constructor call, then rebuild.
7. Run `./build/control_demo`: 3 s sine motion, yaw +/-30 degrees, pitch -10 to +20 degrees. For mouse control: `PYTHONPATH=python python3 python/scripts/pygame_control_mpc.py`.
8. In your own program, include `tcs/RobotController.h`, link `tcs::robot_comm_c`, wait for `getState().fused.valid`, then call `set(...)` with new targets.

## Where things are

| Path | What is there |
|---|---|
| `include/tcs/RobotController.h` | Main class: communication, fusion, MPC and background sending |
| `src/control_demo.cpp` | Sine demo for yaw and pitch; the best usage example |
| `include/tcs/communication/` | Headers for packet protocol, serial port, MCU data preprocessing and fusion filter |
| `include/tcs/mpc/` | Headers for the solver, yaw MPC and MCU control wrapper |
| `src/communication/` | Serial, protocol and fusion implementation |
| `src/mpc/` | MPC implementation |
| `include/tcs/c_api/RobotCommunicationC.h` | C interface used by the Python wrapper |
| [`mcu_code_demo/`](https://github.com/BUAA-Transistor-alg/TorqueController/tree/main/mcu_code_demo) | MCU-side demo code by its name; the README does not describe it |
| `python/scripts/` | Mouse control, data collection, parameter identification and trajectory plots |
| `python/torque_controller/` | Python ctypes wrapper for the shared library |
| [`tests/`](https://github.com/BUAA-Transistor-alg/TorqueController/tree/main/tests) | Self-test programs run by ctest |
| [`data/`](https://github.com/BUAA-Transistor-alg/TorqueController/tree/main/data) | Data folder; the collection script saves samples to `data/sysid_samples/` |

## Good to know

- Yaw follows its target about 0.2 s late by design: targets pass through a buffer of `dt_control` x N (0.01 s x 20). Change N or `dt_control` to alter it. Pitch, fire and mode flags pass through with no delay.
- MPC covers yaw only. Pitch is sent to the MCU as a target angle. Both targets are in radians, and `set()` shifts `target_yaw` to the equivalent angle nearest the current multi-turn yaw.
- Example constructor values: J 0.016541, tau_c 0.097297, b 0.0321, tau_d 0, torque limit 1.0 N·m, torque rate limit 40 N·m/s, 100 Hz loop. Identify J, tau_c, b and tau_d again for another gimbal.
- The fusion filter assumes the chassis is parallel to the ground, so slopes and bumpy road fall outside its model.
- `feedback_delay_s` (default 0, 0.010 s in the demo) extrapolates yaw at constant speed to offset sensor lag. It does not measure the delay or model the lag between command and actuation.
- Your MCU firmware must match this repository's packet format. The README does not give the packet layout, the MCU board or the IMU model, so read the protocol headers and `mcu_code_demo/`.
- It can be added to a parent CMake project with `add_subdirectory()`. The `tcs` prefix lets it load beside the team's related two-stage yaw library, `TorqueControllerForBigSmallYaw`.
- The authors say the README is AI-generated and that they looked it over and found it basically correct. They advise using `RobotController`; the C API and Python parts are for testing.
- No license is stated, and the README gives no tracking error or solve time measurements.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
