# SMC: five sliding-mode controllers for LibXR / XRobot, ported from QDU-Robomaster/SMC

<!-- source: https://github.com/KaMi-0932/SMC -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: Five C++20 sliding-mode controllers for LibXR 2 / XRobot 1.0.1 firmware, migrated from QDU-Robomaster/SMC, with parameter lists but no tuned values. -->

C++20 header library with five sliding-mode controllers for angle control of a motor-driven axis such as a gimbal. KaMi-0932 migrated it from QDU-Robomaster/SMC to the XRobot 1.0.1 / LibXR 2 module interface. It is a source library only: no robot application and no tuned parameters.

[Repository](https://github.com/KaMi-0932/SMC) · C++ · 2027 · license: not stated · last change 2026-12-08

## What you need

- C++20 compiler
- LibXR 2 (uses `cycle_value.hpp` and `libxr_def.hpp`)
- XRobot 1.0.1 (provides the `xrobot` command used for installation)

## Build and run

1. Create `Modules/smc-index.yaml` in your firmware project. Under `modules:` add an entry with `id: QDU-Robomaster/SMC` and `repo: https://github.com/KaMi-0932/SMC.git`.
2. In `Modules/sources.yaml`, add `{url: smc-index.yaml, priority: -100}` to the `sources` list.
3. Run `xrobot module add QDU-Robomaster/SMC@dev`, then `xrobot setup`. The code lands in `Modules/QDU-Robomaster/SMC/` and the commit is pinned in `xrobot.lock`.
4. Do not add an SMC instance to the robot YAML; the module is marked `standalone: false`.
5. Include `SMC.hpp` for all five controllers, or only the header you need, such as `EISMC.hpp`.
6. Fill in the controller's `Param` struct for your mechanism and construct it, for example `EISMC controller(param);`. A zero-initialized `Param` only demonstrates the interface.
7. Call `Calculate` with target angle, measured angle, measured angular velocity, target angular velocity and target angular acceleration. EISMC and STSMC also need `dt`.
8. For EISMC and STSMC, call `Reset()` when the motor is disabled or the target is realigned, to clear the integral state.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/KaMi-0932/SMC/blob/dev/README.md) | Controller comparison, installation, parameter lists and implementation notes (Chinese) |
| [`SMC.hpp`](https://github.com/KaMi-0932/SMC/blob/dev/SMC.hpp) | Umbrella header that includes all five controllers; holds the `standalone: false` module setting |
| [`ESMC.hpp`](https://github.com/KaMi-0932/SMC/blob/dev/ESMC.hpp) | Linear sliding surface with exponential reaching law; no integral state |
| [`EISMC.hpp`](https://github.com/KaMi-0932/SMC/blob/dev/EISMC.hpp) | PI sliding surface with exponential reaching law; integrates the error |
| [`TSMC.hpp`](https://github.com/KaMi-0932/SMC/blob/dev/TSMC.hpp) | Switches between terminal and linear sliding surfaces, exponential reaching law |
| [`STSMC.hpp`](https://github.com/KaMi-0932/SMC/blob/dev/STSMC.hpp) | Super-twisting reaching law with its own integral state |
| [`VGESMC.hpp`](https://github.com/KaMi-0932/SMC/blob/dev/VGESMC.hpp) | Linear surface with exponential reaching law and state-dependent switching gain |
| [`SOURCES.md`](https://github.com/KaMi-0932/SMC/blob/dev/SOURCES.md) | Source projects and checksums of the original files |
| [`CMakeLists.txt`](https://github.com/KaMi-0932/SMC/blob/dev/CMakeLists.txt) | CMake build file |

## Good to know

- Sign convention: position error is `pos - target`, velocity error is `vol - target_vol`. The `CycleValue` interface wraps position error. EISMC also accepts plain float angles, meant for a pitch axis with travel limits.
- ESMC does not limit its output, so clamp it yourself. In TSMC, STSMC and VGESMC, `u_max` is the direct output limit and must be set to a positive value. EISMC has `integral_limit` and `output_limit`.
- All control laws already include the feedforward term `J * target_ddot`. Gravity and friction compensation must be added by the caller.
- Parameters: ESMC takes J, K, c, eta, phi, pos_eps. EISMC takes J, K, c1, c2, eta, phi, pos_eps, integral_limit, output_limit. STSMC takes J, c, lambda, alpha, phi, u_max, pos_eps.
- TSMC takes J, K, c, eta, phi, u_max, pos_eps, q, p, e_lin. VGESMC takes J, K, c, eta, phi, u_max, pos_eps, and its switching gain is `eta * (abs(e) + abs(e_dot))`.
- TSMC switches abruptly between its two surfaces. STSMC uses a saturated boundary layer, stops integrating when the output saturates, and clears the integral inside the position deadband.
- The README calls the implementations experimental and does not claim finite-time convergence, chatter-free output or parameters that transfer between mechanisms. It gives no test results or tuning procedure.
- Projects using the original `Gimbal_SMC` must change its old hardware-container constructor call to `EISMC(const Param&)`. Installing this library alone does not switch the running gimbal controller.
- Migrated from QDU-Robomaster/SMC commit `d59fc49ad405c2db6324e092c0d8ffda6748edde`. No license is stated. Parameter units and supported motors or boards are not given in the README.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
