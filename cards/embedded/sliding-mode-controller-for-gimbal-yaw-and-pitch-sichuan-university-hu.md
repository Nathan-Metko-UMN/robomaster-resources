# Sliding Mode Controller for Gimbal Yaw and Pitch, Sichuan University Huoguo team, 2025

<!-- source: https://github.com/GreenHand314/Sliding -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: Derivation, Simulink tests and tuning advice for open-source sliding mode controllers for gimbal yaw, pitch and motor speed. -->

Companion document to the open-source "Sliding" repository, by an embedded control member of Sichuan University's Huoguo (Hotpot) team, dated May 2025. It derives sliding mode control laws for gimbal yaw, gimbal pitch and motor speed, then covers the Simulink model and tuning.

[Chinese PDF](https://raw.githubusercontent.com/GreenHand314/Sliding/master/Documentation/SMC_Doc.pdf) · [Repo](https://github.com/GreenHand314/Sliding) · 12 pages · Huoguo (Hotpot), Sichuan University · 2025

## Key points

- Motor model: two integrators in series (acceleration to speed to angle), with the torque constant folded into inertia J. So angular acceleration = u/J, where u is the current command. Error e is actual minus target.
- Yaw position: sliding surface s = c*e + de/dt with an exponential reaching law, ds/dt = -k*s - eps*sign(s). Control law: u = J*(target accel - c*de/dt - k*s - eps*sign(s)).
- Speed control uses a different surface, s = e + c*integral(e). Reusing the position surface would require the second derivative of speed, which cannot be measured. Law: u = J*(target speed derivative - c*e - k*s - eps*sign(s)).
- Pitch: gravity leaves a large constant steady-state error with the yaw controller. Adding an integral fixes it: s = c1*e + de/dt + c2*integral(e). In simulation the error then converges to 0, but there are more parameters to tune.
- The code leaves out the target acceleration term. In simulation it caused a large reverse command at a step input, and on hardware it added some chatter with no clear gain. The version with the term is kept commented out, so you can test both.
- To reduce chatter, the main weakness of sliding mode control, both the simulation and the code replace sign(s) with a saturation function.
- Tuning k and c: raising k cuts overshoot and speeds up response, but too much causes high-frequency chatter. Raising c also speeds up response but adds overshoot, and too much gives large, slow oscillation.
- Tuning the rest: get J from the mechanical group, then fine-tune it. Eps is the upper bound on disturbance and has little effect. For pitch, c2 should be much smaller than c1. The author calls these personal experience that may vary by robot.
- Safety lesson: clear the integral terms in the pitch and speed controllers when the robot dies. Otherwise they keep accumulating and can jam the pitch axis or push muzzle speed over the limit.
- The code also has variants with other surfaces or reaching laws, named EXPONENT, POWER and TFSMC (fast terminal sliding mode). Only the exponential version is derived in full.
- Limits the author admits: the motor model is idealized, the simulation is fully continuous, and the controller is first order. Suggested next steps are system identification, a discrete-time model and higher-order sliding mode.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | Motor model and error equations |
| 4-5 | Yaw position control law and reaching law options |
| 5 | Speed control law with integral surface |
| 5-6 | Pitch control law with gravity error correction |
| 7-8 | Simulink (MATLAB R2024a) model layout and yaw result |
| 9 | Plots with and without the target acceleration term |
| 10 | Pitch comparison under gravity, and tuning advice |
| 11 | Known limits and planned improvements |
| 12 | References |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
