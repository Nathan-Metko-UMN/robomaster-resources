# Code tour: WheelLeg_LQR: MuJoCo simulator for wheel-legged chassis firmware, team not known

<!-- source: https://github.com/1772631792/WheelLeg_LQR -->
<!-- section: autonomy/simulation -->
<!-- about: Python and MuJoCo desktop simulator that runs wheel-legged chassis C control code, with the STM32F407 reference firmware, LQR gain design and C code export. -->

A Windows Python desktop program that runs C balance control code, built as DLLs, against MuJoCo or a simpler Python model. It includes the reference STM32F407 (C board, FreeRTOS) firmware for a five-bar wheel-legged robot. The firmware covers chassis, gimbal and shooter; most simulator files were not visible for this tour.

[Repository](https://github.com/1772631792/WheelLeg_LQR) · license: not stated · commit `caf14a6` of 2026-09-30 · [README notes](../repos/1772631792-wheelleg-lqr.md)

## How it runs

1. PC start: `main.py` opens the GUI through `launch()` in `simulation/host_app.py`. With `--headless` it calls `simulate()` from `simulation/chassis_sim.py` and saves data and plots to `outputs/chassis`.
2. MuJoCo page (per `README`): the firmware's five-bar and gain functions are compiled into `firmware.dll` and called every 1 ms, with 1, 2 or 4 physics substeps. Runs export CSV, NPZ and plots to `outputs/mujoco/`.
3. Teaching pages use `controller.dll`: `LQR_Design()` in `controller/lqr_design.c` computes gains, then `Chassis_Update()` in `controller/chassis.c` returns wheel and hip torques to a Python RK4 model.
4. Robot start (chassis board): `Src/main.c` calls `RobotInit()` in `application/robot.c`, which runs `BSPInit()`, `BalanceInit()` and `OSTaskInit()`. `robot_task.h` creates the IMU, motor, daemon, robot and UI tasks.
5. `INS_Task()` in `modules/imu/ins_task.c` runs at 1 kHz: it reads the BMI088, updates a quaternion EKF, and produces attitude, body rates and gravity-free acceleration.
6. `BalanceTask()` in `chassis/balance.c` runs about every 1 ms. It reads `Chassis_Ctrl_Cmd_s` over CAN, forces `CHASSIS_ZERO_FORCE` if a motor is offline, and sets speed, yaw and leg length targets in `WokingStateSet()`.
7. `ParamAssemble()` maps motor and IMU signs. `Link2Leg()` in `linkNleg.h` reduces each five-bar leg to one virtual leg. `NormalForceSolve()` in `fly_detection.h` flags a leg as airborne below 20 N.
8. `SpeedCalc()` in `speed_estimation.h` fuses wheel speed and acceleration in a Kalman filter. `CalcLQR_MPC_Fusion()` in `lqr_calc.h` computes `T_wheel` and `T_hip` from six states and leg length.
9. In `balance.c`, `SynthesizeMotion()` handles steering and leg split, and `LegControl()` handles leg length and roll. `VMCProject()` gives joint torques and `MotorOutputSet()` sends the motor references.
10. `CommNPower()` sends remaining barrel heat, projectile count and muzzle speed to the gimbal board, which runs `RobotCMDTask()`, `GimbalTask()` and `ShootTask()`. `UITask()` in `modules/referee/referee_task.c` draws the operator UI.

## Read in this order

| File | What is there |
|---|---|
| [`main.py`](https://github.com/1772631792/WheelLeg_LQR/blob/caf14a60414f320fe04e3fb23cfb1aaec7057e2a/main.py) | PC entry point and command-line options |
| [`docs/`](https://github.com/1772631792/WheelLeg_LQR/tree/caf14a60414f320fe04e3fb23cfb1aaec7057e2a/docs) | 4 files, including `firmware_port.md` (how the firmware was ported, physics assumptions) and `serial_leg_control.md`; contents not seen here |
| [`balance_chassis-main/application/robot_def.h`](https://github.com/1772631792/WheelLeg_LQR/blob/caf14a60414f320fe04e3fb23cfb1aaec7057e2a/balance_chassis-main/application/robot_def.h) | Board selection, gimbal and feeder constants, modes, and the command structs sent between boards |
| [`balance_chassis-main/application/robot_task.h`](https://github.com/1772631792/WheelLeg_LQR/blob/caf14a60414f320fe04e3fb23cfb1aaec7057e2a/balance_chassis-main/application/robot_task.h) | All FreeRTOS tasks and their periods |
| [`balance_chassis-main/application/chassis/balance.c`](https://github.com/1772631792/WheelLeg_LQR/blob/caf14a60414f320fe04e3fb23cfb1aaec7057e2a/balance_chassis-main/application/chassis/balance.c) | Main chassis loop: motor setup, PID gains, targets, power limit, output |
| [`balance_chassis-main/application/chassis/balance.h`](https://github.com/1772631792/WheelLeg_LQR/blob/caf14a60414f320fe04e3fb23cfb1aaec7057e2a/balance_chassis-main/application/chassis/balance.h) | Robot sizes and masses, plus the `LinkNPodParam` and `ChassisParam` structs |
| [`balance_chassis-main/application/chassis/linkNleg.h`](https://github.com/1772631792/WheelLeg_LQR/blob/caf14a60414f320fe04e3fb23cfb1aaec7057e2a/balance_chassis-main/application/chassis/linkNleg.h) | Five-bar kinematics, Jacobian and `VMCProject()` |
| [`balance_chassis-main/application/chassis/lqr_calc.h`](https://github.com/1772631792/WheelLeg_LQR/blob/caf14a60414f320fe04e3fb23cfb1aaec7057e2a/balance_chassis-main/application/chassis/lqr_calc.h) | `k_lqr` and `k_mpc` tables (cubic in leg length) and their blending |
| [`balance_chassis-main/application/chassis/speed_estimation.h`](https://github.com/1772631792/WheelLeg_LQR/blob/caf14a60414f320fe04e3fb23cfb1aaec7057e2a/balance_chassis-main/application/chassis/speed_estimation.h) | Kalman filter for body speed, and the position integral |
| [`balance_chassis-main/application/cmd/robot_cmd.c`](https://github.com/1772631792/WheelLeg_LQR/blob/caf14a60414f320fe04e3fb23cfb1aaec7057e2a/balance_chassis-main/application/cmd/robot_cmd.c) | Gimbal board: remote, keyboard and vision input turned into commands |
| [`balance_chassis-main/application/gimbal/gimbal.c`](https://github.com/1772631792/WheelLeg_LQR/blob/caf14a60414f320fe04e3fb23cfb1aaec7057e2a/balance_chassis-main/application/gimbal/gimbal.c) | Yaw GM6020 and pitch DM4310 control; the matching shooter code is in `application/shoot/shoot.c` |
| [`balance_chassis-main/modules/`](https://github.com/1772631792/WheelLeg_LQR/tree/caf14a60414f320fe04e3fb23cfb1aaec7057e2a/balance_chassis-main/modules) | Drivers and services: motors, IMU, referee system, CAN link, supercapacitor, remote, algorithms. The STM32 peripheral wrappers are in `bsp/` |
| [`controller/`](https://github.com/1772631792/WheelLeg_LQR/tree/caf14a60414f320fe04e3fb23cfb1aaec7057e2a/controller) | Teaching controller: `lqr_design.c` (Riccati solver), `chassis.c` (PID, LQR, VMC), and `firmware_compat/` headers for building firmware on a PC |
| [`config/robot_params.py`](https://github.com/1772631792/WheelLeg_LQR/blob/caf14a60414f320fe04e3fb23cfb1aaec7057e2a/config/robot_params.py) | Masses, wheel radius and Q/R weights for a fixed-height balance model. Per the `README`, the current simple model keeps its constants in `simulation/chassis_sim.py` |
| [`simulation/`](https://github.com/1772631792/WheelLeg_LQR/tree/caf14a60414f320fe04e3fb23cfb1aaec7057e2a/simulation) | GUI, physics and views (32 files). `robot_settings.py` holds the shared leg settings dialog and default sizes |
| [`portable_control/`](https://github.com/1772631792/WheelLeg_LQR/tree/caf14a60414f320fe04e3fb23cfb1aaec7057e2a/portable_control) | Source for exported C control packages; `wlc_generated_params.h` holds the generated sizes, limits and gains |

## To run it on your robot

- Board role: in `robot_def.h` enable only one of `CHASSIS_BOARD` (the default) or `GIMBAL_BOARD`, and flash each board with its own build. The board link uses `hcan2`, IDs 0x311 and 0x312, set in `balance.c` and `robot_cmd.c`.
- Chassis motors in `BalanceInit()`: four DM8009 joints on `hcan1`, tx 1 to 4 and rx 0x11 to 0x14; two M3508 wheels on `hcan2`, IDs 1 and 2. The supercapacitor is on `hcan1`, tx 0x133 and rx 0x132.
- Sizes in `balance.h`: `THIGH_LEN` 0.135 m, `CALF_LEN` 0.24 m, `JOINT_DISTANCE` 0.12 m, `WHEEL_RADIUS` 0.075 m, `WHEEL_DISTANCE` 0.52 m, `BODY_MASS` 7.645 kg, `WHEEL_REDUCTION_RATIO` 268/17.
- Joint zero and signs in `ParamAssemble()`: `LIMIT_LINK_RAD` (1.047 rad) assumes a fixed encoder zero. Check these, the signs in `MotorOutputSet()`, and the wheel torque-to-current factor 2598.15.
- Gains: replace `k_lqr` and `k_mpc` in `lqr_calc.h` for your masses and sizes. Per the `README`, `mingw32-make design-source` or the GUI writes `regenerated_gains.h` without MATLAB.
- Leg targets in `WokingStateSet()`: 0.18 m mid, 0.26 m high, limited to 0.14 to 0.30 m. Leg length, leg speed, roll, steering and leg-split PID gains are set in `BalanceInit()`.
- IMU mounting degrees in `robot_def.h`: `CHASSIS_YAW_OFFSET_GYRO` 90, `CHASSIS_ROLL_OFFSET_GYRO` 90, `GIMBAL_ROLL_OFFSET_GYRO` 180. Serial ports: chassis board referee `huart6`, lidar `huart1`; gimbal board remote `huart3`.
- Gimbal board in `robot_def.h`: `YAW_CHASSIS_ALIGN_ECD` 6461, pitch limits -22 to 12 degrees, `REDUCTION_RATIO_LOADER` 36, `NUM_PER_CIRCLE` 8. Motor IDs and PID gains are in `gimbal.c` and `shoot.c`.

## Worth reusing

- `controller/lqr_design.c`: discretizes a 4-state, 1-input model and solves LQR with fixed-size arrays. Needs only the C standard library and its header.
- `linkNleg.h`: five-bar forward kinematics, Jacobian and torque mapping. Needs the structs and sizes in `balance.h`, plus `arm_math.h` and `user_lib.h`.
- `speed_estimation.h`: body speed from wheel odometry and IMU acceleration. Needs `kalman_filter.h`, `INS_t` and the leg states from `Link2Leg()`.
- `portable_control/`: per the `README`, the GUI exports separate `five_bar_control` and `serial_leg_control` C packages, to which you connect your own PID functions.
- `controller/firmware_compat/`: small headers, such as an `arm_math.h` that maps to `sinf` and `cosf`, that help build firmware code on a PC.
- `bsp/can/bsp_can.c`: registers CAN devices with receive callbacks and ID filters on two buses. Needs the STM32 HAL, `bsp_dwt` and `bsp_log`.

## Watch out

- Speed is capped at `0.23 * sqrtf(final_power_limit)`. With no referee data and the supercapacitor at or below 11 V, the cap is 0 in fast mode. Slow mode subtracts up to 120 more, with no check for a negative value before `sqrtf`.
- `MotorControlTask()` runs `DJIMotorControl()` on every second call, and its task waits `osDelay(2)`. Wheel commands therefore go out at about 250 Hz, not the 500 Hz in the comment. With `ONE_BOARD` it is never called.
- Robot sizes live in several places and differ. `controller/chassis.c` hard-codes a 0.13 m thigh, 0.20 m calf and 0.36 m track; the firmware uses 0.135, 0.24 and 0.52 m. Changing one does not update the others.
- In `RobotCMDTask()` the switch comments are reversed. The code uses the remote when the left switch is up or middle, and mouse and keyboard when it is down. Both switches down is the emergency stop.
- The simple Python model assumes constant ground contact and no wheel slip. The `README` warns against using it directly on a real robot. MuJoCo results depend on the assumptions in `docs/firmware_port.md`.
- `bsp_iic.c` and `bsp_spi.c` allow more devices than their arrays hold (8 and 4 against 2). `USARTIsReady()` always returns 0. `GetDistance()` in `tfminiplus.c` reads 11 bytes into a 9-byte buffer.
- In `lqr_calc.h`, `ALPHA_WHEEL` is 0, so the MPC table has no effect on wheel torque; `ALPHA_HIP` is 0.3. The MPC part is a fixed gain table, not an online solver.
- No license is stated, and `robot_def.h` carries a 2022 HNU YueLu EC copyright. Over 1,100 files are clangd or Simulink cache. The `README` commands use the author's own Windows paths.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
