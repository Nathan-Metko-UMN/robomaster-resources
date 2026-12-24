# Code tour: RP_Balance: wheel-legged robot LQR models and Webots controller (RobotPilots, 2024)

<!-- source: https://github.com/WilliamGwok/RP_Balance -->
<!-- section: embedded/balance-control -->
<!-- about: MATLAB dynamics and leg-length-fitted LQR gains for a five-bar wheel-legged robot, with a C controller for Webots simulation; no real-robot firmware. -->

MATLAB scripts that derive a 10-state model of a five-bar wheel-legged robot and fit LQR gains to leg length, plus a C controller that balances, drives and jumps the robot in Webots on a PC. It covers modeling and simulation only: no firmware for the real robot is included.

[Repository](https://github.com/WilliamGwok/RP_Balance) · RobotPilots (Shenzhen University) · 2024 · license: MIT · commit `f41cc8d` of 2024-12-02

## How it runs

1. Model (offline): `MatlabWorks/SJTU_Model/Model/Bot_Dynamics_Part1.m` writes 15 force and motion equations and eliminates the internal forces. The result is pasted into `Func_Cal_ABCD_Array.m`, which linearizes it into A (10x10) and B (10x4).
2. Gain fit (offline): `K_L_Fitting/Master.m` sweeps 30 x 30 left/right leg poses, calls `Func_Cal_K.m` for an LQR gain at each, fits each of the 40 gains with a `poly22` surface and writes `Will_data.xlsx`. No script copies the gains into the C code.
3. Start-up: `Eva_Test_02.c` calls `wb_robot_init()` and `My_Robot_Init()`, which enables the IMU, motors, encoders and keyboard through `Device/dev_all.c`. It then calls `My_Robot_Work()` every `TIME_STEP` = 4 ms.
4. Commands: `Robot/robot_control.c` reads keys from `Device/dev_keyboard.c`. W/S drive (up to 2.0 m/s), A/D turn (4.2 rad/s), O/P change leg length by 0.0004 m per step, space jumps. Speeds are integrated into position and yaw targets.
5. Leg geometry: `Algorithm/five_link.c` turns the joint encoder angles `phi1` and `phi4` into link coordinates, leg center of mass, virtual leg length `l0` and leg angle `phi0`.
6. State: `Model/state_var.c` fills `My_State_Var` with position, yaw, left leg angle, right leg angle and body pitch, plus the rate of each. Position comes from the wheel encoders. Leg angle is `vir_phi0` plus pitch.
7. Ground check: `My_Robot_Off_Ground_State_Update()` in `robot_control.c` estimates the support force of each leg and marks the leg off the ground at or below `OFF_GROUND_SUPPORT` = 30 N.
8. Leg force: `Model/virtual_leg.c` adds a leg length PID, a roll PID, gravity feedforward and a turning inertia term into `Fbl`, the force along each virtual leg.
9. Balance: `Model/straight_leg.c` multiplies the state error by four gain rows to get wheel torques `Tw_l`, `Tw_r` (limit 4 N m) and hip torques `Tp_l`, `Tp_r` (limit 25 N m). Off the ground, wheel torque is 0 and only that leg's own angle terms remain.
10. Output: `My_Robot_Motor_Output()` maps `Fbl` and `Tp` to joint torques with `five_link.c`. Front motors get `My_Back_Joint_Torque_Cal()` and rear motors `My_Front_Joint_Torque_Cal()`. `dev_motor.c` limits joints to 32 N m and sends all torques.

## Read in this order

| File | What is there |
|---|---|
| [`README_ENG.md`](https://github.com/WilliamGwok/RP_Balance/blob/f41cc8dbb49eb0eb3534826c9b93f1776ed348dc/README_ENG.md) | English version of the README (text not reviewed for this tour) |
| [`Webots/LinkLinkGo/worlds/empty.wbt`](https://github.com/WilliamGwok/RP_Balance/blob/f41cc8dbb49eb0eb3534826c9b93f1776ed348dc/Webots/LinkLinkGo/worlds/empty.wbt) | Webots world for the simulation (contents not reviewed for this tour) |
| [`Webots/LinkLinkGo/controllers/Eva_Test_02/Eva_Test_02.c`](https://github.com/WilliamGwok/RP_Balance/blob/f41cc8dbb49eb0eb3534826c9b93f1776ed348dc/Webots/LinkLinkGo/controllers/Eva_Test_02/Eva_Test_02.c) | `main()`, the 4 ms loop, and a short dated debug log in comments. `Eva_Test_03.c` beside it is a single-file version that the Makefile does not build |
| [`Webots/LinkLinkGo/controllers/Eva_Test_02/Robot/robot_control.c`](https://github.com/WilliamGwok/RP_Balance/blob/f41cc8dbb49eb0eb3534826c9b93f1776ed348dc/Webots/LinkLinkGo/controllers/Eva_Test_02/Robot/robot_control.c) | Top level: key commands, targets, update order, jump sequence, ground check, motor output |
| [`Webots/LinkLinkGo/controllers/Eva_Test_02/Config/config_robot.h`](https://github.com/WilliamGwok/RP_Balance/blob/f41cc8dbb49eb0eb3534826c9b93f1776ed348dc/Webots/LinkLinkGo/controllers/Eva_Test_02/Config/config_robot.h) | Link lengths, masses, wheel radius, leg length limits, ground contact threshold |
| [`Webots/LinkLinkGo/controllers/Eva_Test_02/Model/state_var.c`](https://github.com/WilliamGwok/RP_Balance/blob/f41cc8dbb49eb0eb3534826c9b93f1776ed348dc/Webots/LinkLinkGo/controllers/Eva_Test_02/Model/state_var.c) | Builds the 10-value state from encoders and IMU |
| [`Webots/LinkLinkGo/controllers/Eva_Test_02/Model/straight_leg.c`](https://github.com/WilliamGwok/RP_Balance/blob/f41cc8dbb49eb0eb3534826c9b93f1776ed348dc/Webots/LinkLinkGo/controllers/Eva_Test_02/Model/straight_leg.c) | LQR gains, fitted gain coefficients, wheel and hip torque calculation |
| [`Webots/LinkLinkGo/controllers/Eva_Test_02/Model/virtual_leg.c`](https://github.com/WilliamGwok/RP_Balance/blob/f41cc8dbb49eb0eb3534826c9b93f1776ed348dc/Webots/LinkLinkGo/controllers/Eva_Test_02/Model/virtual_leg.c) | Leg length and roll PID settings, gravity and inertia feedforward |
| [`Webots/LinkLinkGo/controllers/Eva_Test_02/Algorithm/five_link.c`](https://github.com/WilliamGwok/RP_Balance/blob/f41cc8dbb49eb0eb3534826c9b93f1776ed348dc/Webots/LinkLinkGo/controllers/Eva_Test_02/Algorithm/five_link.c) | Five-bar kinematics and the force-to-joint-torque mapping (VMC) |
| [`Webots/LinkLinkGo/controllers/Eva_Test_02/Device/`](https://github.com/WilliamGwok/RP_Balance/tree/f41cc8dbb49eb0eb3534826c9b93f1776ed348dc/Webots/LinkLinkGo/controllers/Eva_Test_02/Device) | Wrappers for Webots motors, encoders, IMU and keyboard |
| [`MatlabWorks/SJTU_Model/Model/`](https://github.com/WilliamGwok/RP_Balance/tree/f41cc8dbb49eb0eb3534826c9b93f1776ed348dc/MatlabWorks/SJTU_Model/Model) | Derivations: `Bot_Dynamics_Part1.m` (dynamics), `Five_Link_Base.m` (five-bar and VMC), `Centroid.m` (leg center of mass and inertia) |
| [`MatlabWorks/SJTU_Model/K_L_Fitting/`](https://github.com/WilliamGwok/RP_Balance/tree/f41cc8dbb49eb0eb3534826c9b93f1776ed348dc/MatlabWorks/SJTU_Model/K_L_Fitting) | `Master.m` fits LQR gains to leg length, `Func_Cal_K.m` holds robot parameters and Q/R weights, `Verify.m` compares fitted and exact gains |
| [`MatlabWorks/SJTU_Model/A_B_Fitting/`](https://github.com/WilliamGwok/RP_Balance/tree/f41cc8dbb49eb0eb3534826c9b93f1776ed348dc/MatlabWorks/SJTU_Model/A_B_Fitting) | Same method for the A and B matrices, meant for the state prediction described in the README |
| [`MatlabWorks/HEU_Model/`](https://github.com/WilliamGwok/RP_Balance/tree/f41cc8dbb49eb0eb3534826c9b93f1776ed348dc/MatlabWorks/HEU_Model) | Simpler 6-state inverted pendulum model with LQR, useful as a first read |
| [`MatlabWorks/Webots_Data_Estimate/Data_Estimate.m`](https://github.com/WilliamGwok/RP_Balance/blob/f41cc8dbb49eb0eb3534826c9b93f1776ed348dc/MatlabWorks/Webots_Data_Estimate/Data_Estimate.m) | Plots 46 columns of logged simulation data from `My_Data.csv` |
| Real-robot debugging folder (Chinese name, repo root) | Two Chinese notes: LQR tuning tips, and position error from wheel motor stator and rotor moving relative to each other as the links rotate (text not reviewed for this tour) |

## To run it on your robot

- `Config/config_robot.h`: set link lengths `l1` to `l5` (0.15, 0.27, 0.27, 0.15, 0.15 m), link masses, center of mass ratios, body mass `mb` (10 kg), `WHEEL_RADIUS` (0.06 m) and `Rl` (0.18 m), half the wheel track, used in the turning inertia term.
- `K_L_Fitting/Master.m`: enter the same link lengths, link masses and link inertias, and choose the sweep with `leg_initial_length` (8, in degrees) and `linear_times` (30).
- `K_L_Fitting/Func_Cal_K.m`: replace the values in `All_3` (wheel radius, half track `Rl`, masses, inertias, center of mass offset `lc`) and retune `Q` and `R`. Link center of mass positions are hard-coded in `Func_Cal_Centroid.m`.
- `Model/straight_leg.c`: copy the gains by hand into `wheell_K`, `wheelr_K`, `sdl_K`, `sdr_K` (`K_L_Fitting/Verify.m` prints one set in C form) and the 4 x 60 fit coefficients into `K_coefficient`. Rows: left wheel, right wheel, left hip, right hip.
- `Model/virtual_leg.c`: retune leg length PID (kp 850, ki 0.1, kd 30000, limit 200 N) and roll PID (kp 500, limit 210 N). `pid.c` does not divide by the time step, so kd is tied to the 4 ms loop.
- `Device/dev_motor.c`, `dev_encoder.c`, `dev_imu.c`: match the Webots device names (such as `R_F_Motor`, `R_F_Pos`, `My_Imu`) and the axis order. On real hardware, replace these files with your own motor, encoder and IMU drivers.
- `Makefile`: replace every `D:/My_Giihub/...` source and include path with your own.
- `Robot/robot_control.c`: set speed limits in `My_Robot_Config` and the jump leg lengths (0.13, 0.36, 0.13, 0.21 m) and stage gains in `My_Jump_Target_Process()`. Torque limits are in `straight_leg.c` and `dev_motor.c`.

## Worth reusing

- `Algorithm/five_link.c`: closed-form five-bar kinematics and joint torque mapping in plain C. Needs link sizes from `config_robot.h` and encoder angles from `dev_encoder.h`.
- `K_L_Fitting` scripts: full path from robot parameters to leg-length-dependent LQR gains. Need the MATLAB symbolic, control system and curve fitting functions (`syms`, `lqr`, `fit`).
- `K_Matrix_Fitting_Update()` in `straight_leg.c`: evaluates 40 gain polynomials from left and right leg length. Needs only the coefficient table and `l0` of each leg.
- `Bot_Dynamics_Part1.m`: symbolic whole-body equations with separate left and right legs, a base for changing the model.
- `Func_Cal_K.m` comments: earlier Q/R sets labeled for flat ground, ramp jump, small slopes and conservative driving, plus Bryson-rule scaling of the states.
- `My_Jump_Target_Process()` in `robot_control.c`: short four-stage jump sequence driven by measured leg length. Depends on the leg length PID.

## Watch out

- Gain scheduling is off: the call to `K_Matrix_Fitting_Update()` is commented out in `straight_leg.c`, so one fixed gain set is used at every leg length. The function also has no prototype in `straight_leg.h`.
- `pid.c` and the yaw wrap code call `abs()` on doubles, but `config_math.h` defines only `my_abs`. With C integer `abs`, PID errors below 1 become 0, which disables leg length and roll control, and yaw wraps only from 4 rad. Use `fabs` or `my_abs`.
- The `Makefile` lists `Model/dev_keyboard.c`, but the file is in `Device/`. With the absolute `D:/` paths, the build fails until both are fixed.
- `Func_Cal_K.m` uses real-robot values (`All_3`: wheel radius 0.075 m, body 21 kg). The Webots robot uses 0.06 m and 10 kg. Switch to `All_2` and the simulation link values before making gains for Webots.
- The K and A/B fits use different robots: body 21 kg and `lc` 0.165 m against 20 kg and 0.0619 m, with different link masses. `K_L_Fitting/Verify.m` also reads `old_dude.xlsx`, not the new `Will_data.xlsx`.
- The README describes MPC-style wheel torque compensation. The repository has the A/B fitting for it, but the modular C controller contains no such step.
- Few safety checks: `LEG_LENGTH_MAX` and `LEG_LENGTH_MIN` are not applied to the O/P target, the jump has no timeout and raises the force limit to 1000 N, and there is no fall detection.
- Keys N and M open and close a log at a hard-coded `C:\Users\Lenovo\...` path, but `robot_control.c` never writes data to it. `fopen` is not checked. `Data_Estimate.m` expects 46 columns and 1281 rows.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
