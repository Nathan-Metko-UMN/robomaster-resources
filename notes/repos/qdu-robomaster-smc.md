# SMC: five sliding mode controllers for LibXR, QDU-Robomaster (Qingdao University)

<!-- source: https://github.com/QDU-Robomaster/SMC -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: Five sliding mode angle controllers (ESMC, EISMC, TSMC, STSMC, VGESMC) as C++17 headers for LibXR, from QDU-Robomaster; no tuning values or test data. -->

Header-only C++17 collection of five sliding mode control laws for angle control, such as a pitch axis. The laws were collected from source projects labelled SMC1.0 to SMC4.0, with their original logic kept. The gimbal module is not included, and no robot or test results are named.

[Repository](https://github.com/QDU-Robomaster/SMC) · C++ · WEILAI (Qingdao University) · license: not stated · last change 2026-11-18

## What you need

- C++17 or newer
- LibXR, which supplies `app_framework.hpp`, `cycle_value.hpp` and `libxr_def.hpp` (version not stated)
- xrobot, only if you want automatic module discovery and code generation

## Build and run

1. Put the repository in your LibXR project at `Modules/SMC/`; LibXR's module CMake scan loads it.
2. Add `#include "SMC.hpp"` for all five controllers, or include only the header you need, for example `ESMC.hpp`.
3. Create your own controller instance with the `(hw, app, param)` constructor. The module entry class holds no control state.
4. Fill in the `Param` fields for your mechanism. For TSMC, STSMC and VGESMC, set `u_max` explicitly to a positive value.
5. Each cycle, pass target angle, measured angle, measured angular velocity, target angular velocity and target angular acceleration to `Calculate`. EISMC and STSMC also need `dt`.
6. Add gravity, friction and other compensation to the output in your own code.
7. For EISMC and STSMC, call `Reset()` when the output is disabled or the target is realigned, to clear the integral state.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/QDU-Robomaster/SMC/blob/main/README.md) | Controller comparison, parameter lists, reset rules and output limit notes (Chinese) |
| [`SMC.hpp`](https://github.com/QDU-Robomaster/SMC/blob/main/SMC.hpp) | Includes all five controllers and holds the entry class that xrobot discovers |
| [`ESMC.hpp`](https://github.com/QDU-Robomaster/SMC/blob/main/ESMC.hpp) | Linear sliding surface with exponential reaching law; no integral state |
| [`EISMC.hpp`](https://github.com/QDU-Robomaster/SMC/blob/main/EISMC.hpp) | Proportional-integral sliding surface with exponential reaching law; integrates error |
| [`TSMC.hpp`](https://github.com/QDU-Robomaster/SMC/blob/main/TSMC.hpp) | Switches between terminal and linear sliding surfaces, with exponential reaching law |
| [`STSMC.hpp`](https://github.com/QDU-Robomaster/SMC/blob/main/STSMC.hpp) | Super-twisting reaching law with its own integral state |
| [`VGESMC.hpp`](https://github.com/QDU-Robomaster/SMC/blob/main/VGESMC.hpp) | Linear sliding surface with a reaching gain that varies with the state |
| [`SOURCES.md`](https://github.com/QDU-Robomaster/SMC/blob/main/SOURCES.md) | Origin of each controller and checksums of the original files |
| [`CMakeLists.txt`](https://github.com/QDU-Robomaster/SMC/blob/main/CMakeLists.txt) | Build file for use as a LibXR module |

## Good to know

- Sign convention: `e = pos - target`, and velocity error is `vol - target_vol`. All laws already include the feedforward term `J * target_ddot`, so do not add it again.
- The `CycleValue` interface wraps position error. EISMC also accepts plain float angles without wrapping, intended for a pitch axis with travel limits.
- ESMC does not limit its output, so clamp it yourself. `u_max` in TSMC, STSMC and VGESMC limits the output directly; EISMC has `integral_limit` and `output_limit`.
- TSMC switches abruptly between its terminal and linear surfaces, as in the source code.
- STSMC uses a saturated boundary layer, stops integrating when the output saturates, and clears the integral inside the position deadband.
- VGESMC computes its switching gain as `eta * (abs(e) + abs(e_dot))`.
- The authors call these experimental implementations. They do not claim finite-time convergence, freedom from chattering, or that parameters carry over to another mechanism.
- The README gives no tuning procedure, example values, units, test data or complete usage example. It lists parameter names without explaining each one.
- No license is stated. The repository was created and last changed on 2026-11-18 and has 0 stars.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
