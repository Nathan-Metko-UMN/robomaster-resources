# SI_Processor: gimbal SMC and LQR-ESO gain tuning from identified parameters (PLDX, GUET)

<!-- source: https://github.com/GUET-PLDX/SI_Processor -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: MATLAB tool that computes sliding-mode and LQR-ESO gimbal gains from identified inertia, damping and friction, checks them in simulation, and prints YAML for firmware. -->

Offline MATLAB tool by GUET-PLDX that turns identified gimbal inertia, damping and friction into sliding-mode (SMC) and LQR-ESO gains, printed as YAML for the team's sentry firmware. It checks gains in a simulated 1 kHz loop. Yaw is the default and has a reference result; pitch is off by default.

[Repository](https://github.com/GUET-PLDX/SI_Processor) · MATLAB · PLDX (Guilin University of Electronic Technology) · license: not stated · last change 2026-10-25

## What you need

- MATLAB, R2019b or later recommended (GUI requires R2019b+ for `uigridlayout`)
- No MATLAB toolboxes; not verified in Octave
- Identified axis values: `J`, `B`, `tau_c`, `residual_ratio`, plus `mgl` for pitch
- Torque limits (hard, soft, slew rate) and motion limits (max speed, max acceleration)
- Angle and angular velocity noise estimates; README suggests sampling 5 s at rest
- Optional replay CSV with columns `t,theta,tau`
- Firmware with matching controllers (not included)

## Build and run

1. In MATLAB, `cd` to the repository root; the scripts find their functions through the current folder.
2. Run `run_gimbal_smc_lqreso_tune` to tune yaw with the built-in baseline values.
3. For your own axis, edit the `YAW` and `PITCH` structs in section 1 (lines 53-101) of `gimbal_smc_lqreso_tune.m`, then run again. Set `PITCH.enabled` to `true` for pitch.
4. For batch use, call `report = gimbal_smc_lqreso_tune(opts)`. `opts.axes` is a cell array of axis structs; `opts.cfg` overrides only the settings you name.
5. For the GUI, run `gimbal_smc_lqreso_ui`. It has parameter tables, plots, YAML output and replay CSV loading.
6. Read the console report for saturation, overshoot, noise and `[!!]` identification warnings before using the gains. Each run also saves a `.mat` report and the YAML text in `out/`.
7. Copy the YAML by hand into the firmware's `User/RobotConfig/sentry_gimbal.yaml`, then flash. `yaw_k` is the damping `B`, not stiffness. Keep torque limits equal in the SMC and LQR-ESO blocks.
8. Load a robot log in the GUI to get RMSE and fit. Below 70% fit, the README sends you back to identification.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/GUET-PLDX/SI_Processor/blob/main/README.md) | Chinese manual: input fields, settings, algorithm derivations, limits, FAQ and yaw reference values |
| [`run_gimbal_smc_lqreso_tune.m`](https://github.com/GUET-PLDX/SI_Processor/blob/main/run_gimbal_smc_lqreso_tune.m) | Command-line entry point; clears the workspace and calls the main function |
| [`gimbal_smc_lqreso_tune.m`](https://github.com/GUET-PLDX/SI_Processor/blob/main/gimbal_smc_lqreso_tune.m) | Core, about 1580 lines: axis inputs, settings, LQR/SMC/ESO design, simulation, report and YAML output |
| [`gimbal_smc_lqreso_ui.m`](https://github.com/GUET-PLDX/SI_Processor/blob/main/gimbal_smc_lqreso_ui.m) | Optional GUI: parameter tables, result cards, four plots, replay loading and YAML box |

## Good to know

- The identification code (`SystemIdentify`) and the controllers (`YawSmc.hpp`, `YawLqrEso.hpp`) are in the team's firmware, not here. Another team must supply its own identification and controllers with the same control laws.
- LQR gains come from a search over 294 Q/R combinations. The best 12 are re-simulated at 27 points with inertia varied by 20% and damping and friction by 50%. SMC gains are then derived from the LQR result.
- The simulation integrates the axis every 0.2 ms and the controller every 1 ms, with one cycle of feedback delay, sensor noise and a 1.5 ms actuator lag. That lag is not measured and should be calibrated on your robot.
- Yaw reference: J 0.03953 kg·m², B 0.19910 N·m·s/rad, friction 0.12996 N·m give LQR K = [3.1623, 0.3618], SMC c 10.835, k 7.383, epsilon 8.219, and ESO bandwidth 35.78 rad/s.
- A wider SMC boundary layer (0.044 to 0.240) cut torque chatter from 0.126 to 0.029 N·m RMS. The cost is a static friction angle error that rises from about 0.12 to 0.54 degrees.
- Trust the identification only if `residual_ratio` is below 0.1. Above that, gains are still printed with a warning, and the README advises against using them directly on a robot.
- ESO compensation needs real-robot checks: the README lists its compensation path as not simulated, though its report also compares LQR+ESO with SMC. `eso_comp_enable` defaults to `false`.
- The tool designs no gravity feedforward. The team's firmware runs pitch on PID, so the pitch output is a fallback for a later switch to SMC or LQR-ESO. Static friction is assumed to be 1.3 times the identified value.
- No license is stated. The repository was split from the team's `PLDX_Template` firmware on 2026-10-25, and later changes are meant to be made here.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
