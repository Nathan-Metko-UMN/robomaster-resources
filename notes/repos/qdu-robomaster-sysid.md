# SysID: closed-loop system identification for gimbals (QDU-Future, Qingdao University)

<!-- source: https://github.com/QDU-Robomaster/SysID -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: LibXR/XRobot C++ module and Python scripts that fit inertia, damping and friction of a gimbal axis from torque tests; one GM6020 run came within 0.84% of the reference inertia. -->

C++ module for the LibXR/XRobot framework that estimates inertia J, viscous damping b and Coulomb friction fc of one assembled gimbal axis from torque tests, with Python fit scripts. By QDU-Robomaster. The PRBS test has real gimbal data; the README shows no successful hardware run of the friction sweep.

[Repository](https://github.com/QDU-Robomaster/SysID) · C++ · WEILAI (Qingdao University) · license: not stated · last change 2026-12-13

## What you need

- XRobot 1.0.1 and LibXR
- QDU-Robomaster modules: Motor, RMMotor, DMMotor
- xrobot-org modules: BMI088, MadgwickAHRS
- GM6020 (example config) or another RM or DM motor on CAN
- BMI088 IMU for angular velocity; motor encoder for position
- Debug probe with Ozone to start tests and export memory
- Python with the packages in `requirements.txt`
- numpy, scipy and g++ for the tests

## Build and run

1. In `Modules/sources.yaml`, add `url: https://raw.githubusercontent.com/QDU-Robomaster/SysID/main/index.yaml` with `priority: 0`. In `Modules/modules.yaml`, add `QDU-Robomaster/SysID@main`.
2. Following `examples/small_yaw.yaml`, instantiate IMU, AHRS, motor, then SysID. Give the motor `can_bus` as `SysID::Observe(can1)` and SysID the real `can1`.
3. Set absolute position limits, gyro axis and sign, and CAN torque mapping in the YAML. The default limits, +/-1000000, protect nothing. The default friction sweep needs 0.14 rad of room on each side of the start.
4. Run `xrobot setup`, `xrobot format`, `xrobot gen -c User/xrobot.yaml`, then build and flash your firmware as usual.
5. Fix the base and all other axes, with pitch near mechanical zero. In Ozone, wait for `ready_=true`, then set `g_sysid.command_` to 1 (15 s PRBS test) or 2 (friction sweep). Set 0 to abort.
6. Do not pause the CPU during a test. When `done_=true`, check that `status_=2` (normal finish). Code 16 is a manual stop; the README lists the fault codes.
7. Pause the CPU and save memory from `&g_sysid.capture_`, size hex 12080 (73856 bytes), as `capture.bin`.
8. On a PC, run `python -m pip install -r requirements.txt`, then `python identify.py capture.bin --fit`. It writes a CSV, `metadata.json` and `fit.json`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/QDU-Robomaster/SysID/blob/main/README.md) | Full manual in Chinese: wiring into XRobot, parameters, status codes, export format, results |
| [`SysID.hpp`](https://github.com/QDU-Robomaster/SysID/blob/main/SysID.hpp) | Main module header; its depends list pulls in the motor and IMU modules |
| `examples/small_yaw.yaml` | Example configuration for a GM6020 small yaw axis; start here |
| [`Experiment.hpp`](https://github.com/QDU-Robomaster/SysID/blob/main/Experiment.hpp) | PRBS torque sequence, stage switching and sample recording |
| [`FrictionSweep.hpp`](https://github.com/QDU-Robomaster/SysID/blob/main/FrictionSweep.hpp) | By its name, the multi-speed friction test (command 2) |
| [`CanCommandObserver.hpp`](https://github.com/QDU-Robomaster/SysID/blob/main/CanCommandObserver.hpp) | By its name, the CAN layer that records the torque commands actually queued |
| [`ImuFeedback.hpp`](https://github.com/QDU-Robomaster/SysID/blob/main/ImuFeedback.hpp) | By its name, the IMU input handling |
| [`identify.py`](https://github.com/QDU-Robomaster/SysID/blob/main/identify.py) | Decodes the memory capture and runs the fit |
| [`friction_fit.py`](https://github.com/QDU-Robomaster/SysID/blob/main/friction_fit.py) | By its name, the fit for the friction sweep |
| `examples/results/2026-11-17/` | Fit reports, test settings and `summary.json` from the real yaw tests; no raw samples |
| [`tests/`](https://github.com/QDU-Robomaster/SysID/tree/main/tests) | `run_tests.py` runs simulation, CAN, decoder and YAML checks; `reference` holds the original core |

## Good to know

- Model for one axis: tau = J*dw/dt + b*w + fc*sign(w) + k*q + offset. Results hold only for the tested load, mounting and fixing, so repeat with another seed.
- Best inertia match on a GM6020 small yaw axis: 0.005506 kg·m² against 0.005460 from mechanical data, 0.84% apart. This is one run, one input and one 80 ms window, and b hit its zero limit in that fit.
- Another run gave J 0.005136 kg·m², b 0.06796 N·m·s/rad and fc 0.03154 N·m with no parameter at its limit. The b and fc values have no independent reference.
- Those results used the older least-squares fit. The current v3 method averages IMU data over each interval and uses the PRBS signal as an instrumental variable; the README gives no v3 hardware result.
- PRBS defaults: 0.07 N·m amplitude, total torque limit 0.20 N·m, kp 2, kd 0.12. The relative travel limit is off by default (`max_travel_=0`).
- The friction sweep runs 0.10 to 0.40 rad/s over +/-0.12 rad. Its first version timed out on a real robot with no valid data. Gains and speeds were then lowered; the README reports only simulation since.
- SysID needs sole control of the motor and its CAN control group, with one target per CAN bus. A Gimbal module can coexist if it provides `GetYawIdentificationControl()`.
- For another motor or robot, change the CAN frame ID, byte offset, encoding, torque scale, torque constant, feedback sign, gyro axis and position limits. The README covers RM and DM MIT encodings.
- No license is stated. The README names no main controller board. In sweep results, `b_positive_supported=false` means the data does not show positive damping; do not read b near 0 as zero damping.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
