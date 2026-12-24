# SMC_Controller: sliding mode gimbal yaw controller, Fudan University Nebula EGA, 2025

<!-- source: https://github.com/SadMei/SMC_Controller -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: C++ sliding mode controller for gimbal yaw, used by Fudan University's Nebula EGA on infantry, hero and sentry in 2025, with a design PDF and demo video. -->

A C++ sliding mode control class for the gimbal yaw axis, by Fudan University's Nebula EGA team. The team used it on infantry, hero, and both sentry yaw axes (large and small) at the 2025 University League (RMUL) Shanghai event, where it won the infantry contest and reached the top 8 in 3v3. It is one controller, not full robot firmware.

[Repository](https://github.com/SadMei/SMC_Controller) · C++ · EGA (Fudan University) · 2025 · license: not stated · last change 2025-04-29

## What you need

- GM6020 yaw motor (used on the team's infantry)
- DJI RoboMaster Development Board Type C, with its onboard gyroscope as feedback (used on the team's infantry)
- Your own CAN send function for the motor current command
- Yaw angle in degrees and yaw rate in degrees per second

## Build and run

1. Add the class from the `SMC/` folder to your own firmware project.
2. Create the controller once at startup: `SMC YawSMC(20, 120, 0, 0.001, 25000, 0.8, 0.5);`
3. In the main loop, set the target angle in degrees: `YawSMC.ref = <target angle>;`
4. Run the controller with the measured angle (degrees) and rate (degrees per second): `YawSMC.SMC_Tick(angle_now, angle_vel);`
5. Send the output current with your own CAN function: `YourCanSendFunction(YawSMC.u);`
6. Check the signs of the feedback and of the output current. The README warns that a wrong sign can cause positive feedback.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/SadMei/SMC_Controller/blob/master/readme.md) | Chinese README: reasons for the method, usage calls, limits, references |
| [`SMC/`](https://github.com/SadMei/SMC_Controller/tree/master/SMC) | Controller code folder (its files are not listed individually) |
| Attachments folder (Chinese name) | PDF on the controller design and a demo video of the control result |

## Good to know

- Team-reported results: under 4 degrees error when tracking the remote control signal and under 0.1 degrees steady-state error. No test data appears in the README.
- The README says only 3 key parameters need tuning and that one set worked on three robots with different structures. It does not name those 3 or explain the 7 constructor arguments.
- Not intended for pitch: the yaw model treats angular acceleration as proportional to motor current, while pitch needs gravity torque compensation, which the authors find hard to estimate.
- Sensitive to jittery targets such as raw auto-aim output. The authors suggest a low-pass filter on the target.
- Spinning is not in the model and is treated as an external disturbance. In the team's tests it could add a small steady-state error.
- The code uses first and second differences of the target, which amplify noise. For this reason the authors did not strictly unify units after differencing, which would multiply by another factor.
- The authors suggest nonsingular fast terminal sliding mode control as a future change for faster response and less overshoot. It is not implemented here.
- The README gives no build steps, toolchain or library versions, and does not state the control loop rate.
- No license is stated. The last change was 2025-04-29, six days after the repository was created.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
