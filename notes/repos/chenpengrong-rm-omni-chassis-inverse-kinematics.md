# rm-omni-chassis-inverse-kinematics: omni wheel chassis inverse kinematics module in C

<!-- source: https://github.com/Chenpengrong/rm-omni-chassis-inverse-kinematics -->
<!-- section: embedded/chassis-control -->
<!-- about: Small MIT-licensed C module that turns vx, vy and w into four omni wheel motor speeds, with gimbal-follow and spinning modes. -->

A two-file C module that converts target vx, vy and rotation speed w into four motor speed targets for a RoboMaster omni wheel chassis. It has a gimbal-follow mode and a spinning mode. Published by GitHub user Chenpengrong; it is a math module only, not complete robot firmware.

[Repository](https://github.com/Chenpengrong/rm-omni-chassis-inverse-kinematics) · C · license: MIT · last change 2026-10-25

## What you need

- Four-wheel omni chassis with wheels mounted diagonally at the corners
- DJI M3508 motors by default (ratio 3591/187, about 19.2:1); the ratio can be changed
- Yaw motor encoder reading in the range 0 to 8191 for spinning mode
- Your own position PID for w in follow mode
- Your own motor speed control and CAN sending code

## Build and run

1. Copy `Omni_IK.c` and `Omni_IK.h` into your embedded project and add the .c file to its build.
2. In `Omni_IK.c`, edit `Omni_Chassis_Info`: `chassis_radius` (m, wheel center to chassis center, default 0.2), `wheel_radius` (m, default 0.152) and `torque_ratio` (default 3591/187).
3. Record the yaw encoder value when the gimbal points along chassis forward. This constant is `fixed_chassis_forward_encoder`.
4. Follow mode: compute `w` with a position PID on the gimbal-to-chassis angle error, then call `Omni_Follow_IK(vx, vy, w, output)`.
5. Spinning mode: call `Omni_Spin_IK(vx, vy, w, gimbal_encoder, fixed_chassis_forward_encoder, output)` with vx and vy in the gimbal frame.
6. Check the order of `output[0]` to `output[3]`: front left, rear left, rear right, front right, matching the author's motor IDs 1 to 4. Change the assignments if your wiring differs.
7. Use `output` as motor speed targets in rad/s for your own speed loops.

## Where things are

| Path | What is there |
|---|---|
| [`Omni_IK.c`](https://github.com/Chenpengrong/rm-omni-chassis-inverse-kinematics/blob/main/Omni_IK.c) | Chassis parameter struct and both inverse kinematics functions |
| [`Omni_IK.h`](https://github.com/Chenpengrong/rm-omni-chassis-inverse-kinematics/blob/main/Omni_IK.h) | Struct definition and function declarations |
| [`README.md`](https://github.com/Chenpengrong/rm-omni-chassis-inverse-kinematics/blob/main/README.md) | Chinese documentation: axes, parameters, formulas, function arguments and motor order |
| [`LICENSE`](https://github.com/Chenpengrong/rm-omni-chassis-inverse-kinematics/blob/main/LICENSE) | MIT license text |

## Good to know

- Axes: vx is forward, vy is left, w is positive counterclockwise. Linear speeds are in m/s and w is in rad/s.
- README wheel formulas, with R = chassis radius: FL = -vx + vy + wR; FR = vx + vy + wR; RL = -vx - vy + wR; RR = vx - vy + wR.
- Those formulas show no 1/sqrt(2) factor on vx and vy, which wheels at 45 degrees normally need for true m/s. Check `Omni_IK.c`; without it, translation is about 1.41 times too fast relative to w.
- The default `wheel_radius` of 0.152 m is large for a radius and may actually be a wheel diameter. Measure your wheel before using it.
- Spinning mode takes the yaw encoder difference, converts it to an angle with 2*pi/8191, and rotates vx and vy from the gimbal frame into the chassis frame before solving the wheels.
- The rotation sign depends on your yaw encoder direction. Test at low speed with the robot raised, and flip the angle sign if translation goes the wrong way.
- The README describes no power limit, wheel speed limiting, PID, CAN driver or forward kinematics. It also gives no build instructions, target board, example project or test results.
- MIT license: reuse and modification are allowed if the copyright and license notice are kept.
- This note is based on the README and file list; the C source was not reviewed.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
