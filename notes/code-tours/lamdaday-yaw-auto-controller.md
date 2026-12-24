# Code tour: YAW_Auto_Controller: gimbal yaw LQR + ESO torque controller (NJUST, 2026)

<!-- source: https://github.com/LamdaDay/YAW_Auto_Controller -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: Standalone C yaw torque controller for auto-aim with LQR, feedforward and a disturbance observer (ESO), plus a MATLAB gain script, from NJUST's 2026 infantry. -->

Standalone C module that turns a yaw reference (angle, speed, acceleration) and gimbal feedback into a motor torque command in N*m. It names no board and has no motor, CAN or auto-aim link code, so it is an algorithm to add to your own firmware. A MATLAB script computes the LQR gains.

[Repository](https://github.com/LamdaDay/YAW_Auto_Controller) · 2026 · license: not stated · commit `665c5b4` of 2026-07-07 · [README notes](../repos/lamdaday-yaw-auto-controller.md)

## How it runs

1. Offline: `yaw_auto_lqr_tune.m` takes inertia `J`, damping `Bv` and weights `Q`, `R`, solves continuous `lqr`, simulates a 5 deg step with torque and slew limits, then prints the two gains and the step results.
2. Start-up: your firmware calls `YawAutoLqrEso_Init()` in `yaw_auto_lqr_eso_controller.c`, which zeroes the state. You fill `YawAutoLqrEsoConfig_t` yourself; no default values are supplied in the .c or .h.
3. Each control cycle: call `YawAutoLqrEso_Calc()` (.c) with config, feedback, reference and `dt_s`. If `feedback_ok` is 0 it resets and outputs 0 torque. The first valid cycle only loads the state and also outputs 0.
4. Observer: `YawAutoUpdateEso()` (.c) runs a third-order ESO on measured angle and the last torque command. `z1` is angle, `z2` speed, `z3` disturbance acceleration. Gains are 3*w0, 3*w0^2 and w0^3.
5. Feedforward (.c): `j_kg_m2` * reference acceleration + `b_nms_rad` * reference speed + Coulomb friction from `YawAutoCoulombComp()`, which uses `tanhf` of the reference speed.
6. Feedback (.c): subtract `k_theta` * angle error, `k_omega` * speed error and `k_i` * clamped angle integral. Error is measured minus reference, with an optional deadband on angle.
7. Disturbance term (.c): `YawAutoCalcEsoComp()` gives -gain * `z3` / `b0`, clamped. It is added only if `eso_enable` and `eso_comp_enable` are set and measured speed and reference acceleration are inside their gates.
8. Torque bias (.c): a slow integrator, `tau_bias_ki`, adds the difference between wanted torque and low-pass filtered measured torque `tau_meas_nm`.
9. Limits (.c): soft limit, then min/max limit, then slew limit. The result is `tau_cmd_nm` in `YawAutoLqrEsoOutput_t`, with every torque term and limit flag exposed for logging. Your code sends it to the motor.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/LamdaDay/YAW_Auto_Controller/blob/665c5b4ab1067d6cb63122c120822f27502953e5/README.md) | Chinese notes: match background, high-inertia infantry gimbal, and three ideas for later work (pitch gravity compensation, tilted yaw axis, parameters by pitch angle). |
| [`yaw_auto_lqr_eso_controller.h`](https://github.com/LamdaDay/YAW_Auto_Controller/blob/665c5b4ab1067d6cb63122c120822f27502953e5/yaw_auto_lqr_eso_controller.h) | The interface: config, feedback, reference, state and output structs with units in the field names, plus four public functions. |
| [`yaw_auto_lqr_eso_controller.c`](https://github.com/LamdaDay/YAW_Auto_Controller/blob/665c5b4ab1067d6cb63122c120822f27502953e5/yaw_auto_lqr_eso_controller.c) | The whole controller. Read `YawAutoLqrEso_Calc()` first, then `YawAutoUpdateEso()` and `YawAutoCalcEsoComp()`. |
| [`yaw_auto_lqr_tune.m`](https://github.com/LamdaDay/YAW_Auto_Controller/blob/665c5b4ab1067d6cb63122c120822f27502953e5/yaw_auto_lqr_tune.m) | MATLAB gain design from `Q` and `R`, step simulation, and printed values to paste into firmware. Holds the only example numbers in the source shown. |
| [`yaw_auto_lqr_eso_controller_usage.md`](https://github.com/LamdaDay/YAW_Auto_Controller/blob/665c5b4ab1067d6cb63122c120822f27502953e5/yaw_auto_lqr_eso_controller_usage.md) | Usage guide. Its text was not available for this tour. |
| Results folder (Chinese name) | The name means result images. Only a `.DS_Store` file is listed in the tree seen here; other contents are unknown. |
| [`.gitignore`](https://github.com/LamdaDay/YAW_Auto_Controller/blob/665c5b4ab1067d6cb63122c120822f27502953e5/.gitignore) | Git ignore rules; contents not shown. |

## To run it on your robot

- Identify `j_kg_m2` and `b_nms_rad` for your gimbal. The script example is 0.039 kg*m^2 and 0.30 N*m*s/rad. The README says to use commanded torque: delay can then be ignored, but the values are not the true physical ones.
- In `yaw_auto_lqr_tune.m` set `J`, `Bv`, `Ts` (0.001 s), `torqueLimit` (7.0 N*m), `torqueSlewRate` (7000 N*m/s), `Q` and `R`. Copy the results to `k_theta` and `k_omega` in your config.
- Write the glue code: read yaw angle in rad, speed in rad/s and motor torque in N*m, set `feedback_ok`, and send `tau_cmd_nm` to the motor. Angle, speed, measured torque and command must share one positive direction.
- Supply `YawAutoLqrEsoReference_t` from your auto-aim: angle, speed and acceleration in rad units. The repository source shown has no receiver or planner for this.
- Set every limit in `YawAutoLqrEsoConfig_t`: `torque_soft_limit_nm`, `torque_min_nm`, `torque_max_nm`, `torque_slew_rate_nm_s`, `eso_comp_limit_nm`, `tau_bias_limit_nm`, `theta_integral_limit_rad_s`.
- Set the switches `eso_enable`, `eso_comp_enable` and `torque_slew_enable`, then `k_i`, `tau_bias_ki`, `theta_deadband_rad` and `tau_meas_lpf_alpha` (0 to 1). An alpha of 0 freezes the filtered torque at its first value.
- Tune `eso_bandwidth_rad_s`, `eso_comp_gain`, the two ESO gates, `tau_coulomb_nm` and `coulomb_smooth_rad_s` on the robot. The .c, .h and .m files give no example values for them.
- Pass the real loop period as `dt_s`. The code accepts 0.00001 to 0.05 s and silently uses 0.001 s for anything outside that range.

## Worth reusing

- The .c/.h pair as a whole: plain C using only `math.h`, `string.h` and `stdint.h`, no HAL or RTOS. State is passed by pointer, so several axes can each have their own instance.
- `YawAutoUpdateEso()` with `YawAutoUpdateEsoGains()`: third-order ESO tuned by one bandwidth value. Depends on the config and state structs.
- `YawAutoCoulombComp()`: smooth friction feedforward from reference speed. Needs two config values and `tanhf`.
- `yaw_auto_lqr_tune.m`: LQR design for any inertia plus damping axis, with a saturated step check. Needs MATLAB with Control System Toolbox.
- `YawAutoLqrEsoOutput_t`: a ready list of torque terms and limit flags to plot while tuning.

## Watch out

- No angle wrapping: the error is `feedback->theta_rad - ref->theta_rad`. If either angle jumps at +/-pi, the error is about 2*pi and torque spikes. Feed continuous multi-turn angles.
- A limit of 0 means no limit, not zero output. This applies to the soft torque, integral, bias and ESO limits; an ESO gate of 0 is always open. The min/max limit works only if min < max.
- The script does not reproduce the gains it calls current. With `Q` = diag(330, 10) and `R` = 1, `K(1)` works out to sqrt(330), about 18.2, while the listed firmware value is 12.0 (from live tuning).
- The script refers to `modules/lqr_eso/lqr_eso.c`, `YawLQRESO_Calc()` and `g_lqr_auto_*` variables. That firmware is not in this repository; map the names to config fields yourself.
- The match firmware may differ from this code. The script says the ESO is observer-only and acceleration feedforward has its own cap; here the ESO can add torque and `tau_ff_alpha_nm` has no cap.
- The angle and bias integrators keep running while torque is saturated; only their own clamps stop windup. Call `YawAutoLqrEso_Reset()` when switching into auto-aim. The next valid cycle then outputs 0 torque.
- There is no check for NaN, stale references or lost auto-aim data. The only safety input is `feedback_ok`, which your code must set. There is also no gravity term for a tilted yaw axis or slopes.
- No license is stated, so ask the author before reusing the code. The header cites `yaw-auto-lqreso-math-summary.docx`, which is not in the file list seen here.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
