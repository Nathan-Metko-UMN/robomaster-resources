# PowerControl: chassis power limiter module for LibXR/XRobot, team PLDX (GUET)

<!-- source: https://github.com/GUET-PLDX/PowerControl -->
<!-- section: embedded/chassis-control -->
<!-- about: LibXR/XRobot C++ module from PLDX that fits a motor power model live and splits one chassis power budget across M3508 and GM6020 motors, with supercapacitor support and host tests. -->

C++ module by PLDX (Guilin University of Electronic Technology) that keeps a robot chassis within its power limit. It fits a motor power model from live supercapacitor telemetry, then shares one power budget across all M3508 and GM6020 motors. Two headers plus host tests; no full robot firmware.

[Repository](https://github.com/GUET-PLDX/PowerControl) · C++ · PLDX (Guilin University of Electronic Technology) · license: not stated · last change 2026-12-02

## What you need

- LibXR 2.0 (uses LibXR::PID<float> and LibXR::Timebase)
- xrobot 1.0.1 (module and ordered args configuration)
- PLDX SuperPower module, passed to the constructor; supplies supercapacitor and referee data
- M3508 and/or GM6020 chassis motors with current and speed feedback
- Referee system data 0x0201 (power limit) and 0x0202 (buffer energy)
- For the host tests: Python 3, CMake, Ninja

## Build and run

1. Place the module at `Modules/GUET-PLDX/PowerControl` in an XRobot project; the test commands assume this path.
2. Add a `PowerControl` entry to the robot configuration with `superpower: '@&superpower'`, `chassis_static_power_loss: 4.5`, `motor_count_3508: 4`, `motor_count_6020: 0`, adjusted to your chassis.
3. Each control cycle, call `SetMotorFeedback3508/6020` with actual current command, actual speed and an optional online mask.
4. Then call `SetMotorData3508/6020` with requested current, speed, tracking error and the same online mask.
5. Choose `Normal` or `Boost` with `SetBoostRequested`, call `OutputLimit()` once, and read the limited currents from `GetPowerControlData()`.
6. Python tests: `python3 -m unittest discover -s Modules/GUET-PLDX/PowerControl/tests -v`
7. Build C++ tests: `cmake -S Modules/GUET-PLDX/PowerControl/tests -B /tmp/power-control-tests -G Ninja`, then `cmake --build /tmp/power-control-tests`
8. Run C++ tests: `ctest --test-dir /tmp/power-control-tests --output-on-failure`

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/GUET-PLDX/PowerControl/blob/master/README.md) | Control flow, power model, budget rules, configuration example and test commands (Chinese) |
| [`PowerControl.hpp`](https://github.com/GUET-PLDX/PowerControl/blob/master/PowerControl.hpp) | Power model, energy budget, shared allocation, module interface and the internal default parameters |
| [`RLS.hpp`](https://github.com/GUET-PLDX/PowerControl/blob/master/RLS.hpp) | Recursive least squares estimator with fixed dimensions and fixed storage |
| [`tests/`](https://github.com/GUET-PLDX/PowerControl/tree/master/tests) | Host-side numerical regression and power control integration tests |
| [`CMakeLists.txt`](https://github.com/GUET-PLDX/PowerControl/blob/master/CMakeLists.txt) | CMake file for the module |

## Good to know

- Power model, in the form the README labels RM2024: P = tau*omega + k1*|omega| + k2*tau^2. GM6020 power uses a fixed model and is subtracted, with the static chassis loss, from measured power before fitting.
- Runs synchronously in the chassis control cycle with no background thread or heap allocation. It is meant to be the only owner of the chassis power budget, so other modules should not add their own limits.
- A fitting sample is rejected if any configured motor is offline, excitation is too low, or the error is a one-off outlier. After 32 qualifying large positive errors within 1000 ms, the covariance resets and limited recovery updates begin.
- Covariance starts at 1e-5 I with a trace cap of 1e-3 and a positive-definite margin of 1e-9. The README says these protection thresholds should be calibrated with data from the real robot.
- The energy budget uses two PID loops (P=50, I=0, D=0.2) with output limited to 300 W of extra supercapacitor power. Normal requests the referee limit; Boost requests the maximum the current energy state allows.
- If the supercapacitor is unavailable, it uses referee buffer energy; if both are missing, it falls back to a conservative offline mode. Before any valid referee limit arrives, it assumes 45 W.
- If referee power limit data goes stale, the last valid limit stays in use. This is a deliberate policy, so check that it suits your robot.
- Model coefficients, fitting bounds, energy targets, offline ratios and PD values are defaults inside `PowerControl.hpp`, not configuration options. Expect to edit the header to retune them.
- No license is stated. The README gives no on-robot results, wiring, main controller model or flashing steps. It points to firmware examples in `User/RobotConfig/`, which is not in this repository.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
