# Code tour: Infantry_WheeledBiped: Webots LQR sim of a wheel-legged infantry, McMaster, season 2024

<!-- source: https://github.com/macrobomastercontrolteam/Infantry_WheeledBiped -->
<!-- section: mechanical/balance-infantry -->
<!-- about: Webots C++ simulation of a wheel-legged infantry with LQR balance, five-bar leg control and MATLAB gain scripts; no robot firmware was seen. -->

A C++ Webots controller that balances and drives a simulated two-wheeled robot with five-bar legs, plus MATLAB scripts that compute its LQR gains. It runs on a PC. The README describes the real robot's wiring, but no STM32 firmware appears in the source shown. Balancing and driving are coded; the jump is unfinished.

[Repository](https://github.com/macrobomastercontrolteam/Infantry_WheeledBiped) · MacFalcons (McMaster University) · 2024 · license: not stated · commit `e44f941` of 2023-12-25

## How it runs

1. Offline: `count_coeff.m` steps the leg through 20 poses (joint angle 60 to 79 deg), calls `Zjie`, `Simplify_model` and `model_LQR`, then fits each of the 12 LQR gains as a cubic in leg length. It prints `K_coefficient`.
2. Start-up: `main.cpp` creates `MyRobot`. Its constructor in `MyRobot.cpp` gets the Webots devices by name, enables them at the basic time step, sets the PID gains and loads the hard-coded 12x4 `K_coeff`.
3. Loop: `main.cpp` calls `MyStep()` to advance the simulation, then `run()`. After 0.5 s it appends 19 values per step to `data2.dat`.
4. Inputs: `run()` in `MyRobot.cpp` reads GPS speed, IMU angles and gyro rates, then the keyboard: arrows for speed and yaw rate, End to stop, W/S leg length, A/D roll, J jump. Limits: 2.5 m/s, 2.0 rad/s, leg 0.20 to 0.35 m.
5. Leg state: `status_update()` in `MyRobot.cpp` turns joint encoders into `angle1` and `angle4`. `LegClass::Zjie()` in `Leg.cpp` returns leg length `L0` and leg angle `angle0` for left, right and an averaged leg.
6. LQR: `status_update()` evaluates `K` at the current `L0`, adds speed x dt to the distance target, then computes `u = K(Xd - X)`. X = leg angle, its rate, distance, speed, pitch, pitch rate. Outputs are wheel and hip torque, split equally between sides.
7. PID corrections in `status_update()`: `supportF_pid` holds leg length, `roll_pid` tracks the roll target, `split_pid` keeps both legs at the same angle, `turn_pid` tracks yaw rate through the wheels.
8. Outputs: `LegClass::VMC()` in `Leg.cpp` converts leg force and hip torque into two joint torques per leg. `run()` in `MyRobot.cpp` sends them with `setTorque()` to four joint motors and two wheel motors.
9. Review: `shiyan1.m` in `controllers/Dynamics_LQR_onVS/` loads `data2.dat` and plots wheel torque, speed, leg angles, pitch, roll, yaw rate and leg length. Speed, roll, yaw rate and leg length are drawn with their targets.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/macrobomastercontrolteam/Infantry_WheeledBiped/blob/e44f9413430d7d18b1872fd4193bb857fe5cb3a7/README.md) | Wiring diagram of the real robot: Jetson Nano, Type C board (STM32F407IG), DM-J8006-2EC joint motors, RMD-L-9015 wheel motors, TB47S battery. |
| [`controllers/dynamic_lqr/main.cpp`](https://github.com/macrobomastercontrolteam/Infantry_WheeledBiped/blob/e44f9413430d7d18b1872fd4193bb857fe5cb3a7/controllers/dynamic_lqr/main.cpp) | Entry point: simulation loop and the `data2.dat` log. |
| [`controllers/dynamic_lqr/Robot.h`](https://github.com/macrobomastercontrolteam/Infantry_WheeledBiped/blob/e44f9413430d7d18b1872fd4193bb857fe5cb3a7/controllers/dynamic_lqr/Robot.h) | `MyRobot` class: Webots devices, PID objects, `K_coeff`, left, right and averaged legs. |
| [`controllers/dynamic_lqr/MyRobot.cpp`](https://github.com/macrobomastercontrolteam/Infantry_WheeledBiped/blob/e44f9413430d7d18b1872fd4193bb857fe5cb3a7/controllers/dynamic_lqr/MyRobot.cpp) | Main control file: device names, gains, `status_update()`, keyboard control in `run()`, `myJump()`, `limitVelocity()`. |
| [`controllers/dynamic_lqr/Leg.h`](https://github.com/macrobomastercontrolteam/Infantry_WheeledBiped/blob/e44f9413430d7d18b1872fd4193bb857fe5cb3a7/controllers/dynamic_lqr/Leg.h) | `LegClass` and `DataStructure`: leg geometry, state vector, force and torque targets. |
| [`controllers/dynamic_lqr/Leg.cpp`](https://github.com/macrobomastercontrolteam/Infantry_WheeledBiped/blob/e44f9413430d7d18b1872fd4193bb857fe5cb3a7/controllers/dynamic_lqr/Leg.cpp) | Five-bar leg math: `Zjie()` forward kinematics, `Njie()` inverse kinematics, `VMC()` force to joint torque. |
| [`controllers/dynamic_lqr/MyDefine.h`](https://github.com/macrobomastercontrolteam/Infantry_WheeledBiped/blob/e44f9413430d7d18b1872fd4193bb857fe5cb3a7/controllers/dynamic_lqr/MyDefine.h) | Integer types, constants and helper macros such as `Limit`. |
| [`lqr_matlab_offline_tuning/count_coeff.m`](https://github.com/macrobomastercontrolteam/Infantry_WheeledBiped/blob/e44f9413430d7d18b1872fd4193bb857fe5cb3a7/lqr_matlab_offline_tuning/count_coeff.m) | Gain generator: link sizes, masses, inertias, pose sweep and cubic fit. |
| [`lqr_matlab_offline_tuning/Simplify_model.m`](https://github.com/macrobomastercontrolteam/Infantry_WheeledBiped/blob/e44f9413430d7d18b1872fd4193bb857fe5cb3a7/lqr_matlab_offline_tuning/Simplify_model.m) | Reduces the four leg links to one center of mass and one inertia. |
| [`lqr_matlab_offline_tuning/Zjie.m`](https://github.com/macrobomastercontrolteam/Infantry_WheeledBiped/blob/e44f9413430d7d18b1872fd4193bb857fe5cb3a7/lqr_matlab_offline_tuning/Zjie.m) | MATLAB version of the five-bar forward kinematics. |
| [`lqr_matlab_offline_tuning/VMC.m`](https://github.com/macrobomastercontrolteam/Infantry_WheeledBiped/blob/e44f9413430d7d18b1872fd4193bb857fe5cb3a7/lqr_matlab_offline_tuning/VMC.m) | Symbolic derivation of the force-to-torque matrix used in `Leg.cpp`. |
| [`lqr_matlab_offline_tuning/main.m`](https://github.com/macrobomastercontrolteam/Infantry_WheeledBiped/blob/e44f9413430d7d18b1872fd4193bb857fe5cb3a7/lqr_matlab_offline_tuning/main.m) | Single-pose check of fitted gains at 45 deg joint angles. |
| [`controllers/Dynamics_LQR_onVS/`](https://github.com/macrobomastercontrolteam/Infantry_WheeledBiped/tree/e44f9413430d7d18b1872fd4193bb857fe5cb3a7/controllers/Dynamics_LQR_onVS) | Visual Studio folder. Only its plotting script `shiyan1.m` was shown. |
| [`worlds/`](https://github.com/macrobomastercontrolteam/Infantry_WheeledBiped/tree/e44f9413430d7d18b1872fd4193bb857fe5cb3a7/worlds) | Six files, not shown. By folder name, the Webots worlds. |
| [`Deliverables/`](https://github.com/macrobomastercontrolteam/Infantry_WheeledBiped/tree/e44f9413430d7d18b1872fd4193bb857fe5cb3a7/Deliverables) | Capstone documents: contract, hazard analysis, SRS and system design. Contents not shown. |
| [`eigen-3.4.0/`](https://github.com/macrobomastercontrolteam/Infantry_WheeledBiped/tree/e44f9413430d7d18b1872fd4193bb857fe5cb3a7/eigen-3.4.0) | Bundled Eigen matrix library. Third-party code, no need to read it. |

## To run it on your robot

- Leg geometry: `l1` to `l5` are 0.180, 0.200, 0.200, 0.180, 0.120 m in the `LegClass` constructor (`Leg.cpp`). The same sizes are repeated in mm in `count_coeff.m` and in m in `main.m`. Change all three.
- Mass and inertia: set `ml1` to `ml4` (kg) and `Il1` to `Il4` in `count_coeff.m`, and the link center-of-mass ratios 0.43965 and 0.4752 in `Simplify_model.m`. Check `model_LQR` too; it was not shown.
- LQR gains: rerun `count_coeff.m` and paste the 12x4 result into `K_coeff` in the `MyRobot` constructor (`MyRobot.cpp`). Row order is column of K times 2, plus row, counting from 0.
- Support force: `status_update()` in `MyRobot.cpp` uses 13.17 kg split over two legs. Replace it with your robot's body mass.
- Wheel radius: 0.05 m is written directly in the `dis.now` lines of `status_update()` in `MyRobot.cpp`.
- Device names and zeros: motors `BL_Motor`, `FL_Motor`, `L_Motor` and so on, plus the encoders, must match your Webots world. Encoder zero means `angle1` = 120 deg and `angle4` = 60 deg (`MyRobot.cpp`).
- Tuning in `MyRobot.cpp`: `balance_angle` (-0.0064 rad), `turn_pid`, `split_pid`, `roll_pid` and the speed limit line in `limitVelocity()`. `supportF_pid` is set in `Leg.cpp`.
- Real hardware: replace the Webots calls in `MyRobot.cpp` with CAN motor, IMU and remote control drivers. Gyro index order there is roll 0, yaw 1, pitch 2. The README puts all six motors on CAN1 of the Type C board; no driver code was shown.

## Worth reusing

- `LegClass` in `Leg.cpp` and `Leg.h`: five-bar kinematics and force-to-torque conversion. Needs Eigen, `MyDefine.h` and `Pid.h`, but no Webots calls.
- `count_coeff.m` with `Simplify_model.m`, `Zjie.m` and `model_LQR`: LQR gains as cubics of leg length. Needs MATLAB with symbolic math.
- `VMC.m`: symbolic derivation of the leg Jacobian, useful to check or redo the matrix for another five-bar leg. Needs MATLAB symbolic math.
- `status_update()` in `MyRobot.cpp`: a compact reference for combining LQR with leg length, roll, leg split and yaw PID. Encoder and torque reads are Webots calls.
- `shiyan1.m`: nine-panel plot of a run. Needs only a `data2.dat` with the same 19 columns.

## Watch out

- Do not trust the J key. `myJump()` treats 1000 as ms, but `getTime()` returns seconds, so it loops for 1000 simulated seconds. It never calls `setTorque()` or the balance code. Leg targets are 10 m, then a ramp toward 20 m.
- No fall detection or torque clamp is visible in `run()` or `status_update()`. The space key only sets `stop_flag`, which nothing shown reads. Add both before using this on hardware.
- `limitVelocity()` caps forward speed only (`-30 * L0 + 10.7`, about 0.2 m/s at 0.35 m leg length). Reverse is not reduced for long legs.
- Joint mapping looks crossed: `angle1` comes from `encoder_FL` but its torque goes to `BL_Motor`; `angle4` comes from `encoder_BL` but drives `FL_Motor`. Check the world file. A comment says the `split_pid` sign was found by trial in simulation.
- Small bugs in `MyRobot.cpp`: right wheel torque feedback reads `L_Wheelmotor`, and yaw unwrapping stores `yaw.now` instead of the raw reading. Neither value feeds the control law shown.
- MATLAB `main.m` calls `VMC(F, Tp)`, but the function line in `VMC.m` is commented out, so the call fails. `VMC_tradition.m` uses undefined variables. The gains in `main.m` differ from those in `MyRobot.cpp`.
- `count_coeff.m` doubles `Il3` and `Il4` twice, so matching links get different inertias. Its 60 to 79 deg poses cover leg lengths of about 0.29 to 0.35 m, but `run()` allows 0.20 m. Fix both before generating new gains.
- No project license is stated, and file headers credit `Dandelion` and a `webots_sim` path, so ask about origin before reuse. Not shown: `Pid.h`, `model_LQR`, build files, worlds and the CAD folder whose name ends in `SW2019`.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
