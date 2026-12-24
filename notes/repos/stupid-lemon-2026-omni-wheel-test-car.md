# Omni-wheel chassis test car: friction, feedforward and power calibration (RM2027)

<!-- source: https://github.com/stupid-lemon/2026-omni-wheel-test-car -->
<!-- section: embedded/chassis-control -->
<!-- about: C-board firmware and Python bench tools for an X-layout omni chassis with M3508/C620 motors, covering friction identification, feedforward and spin power calibration. -->

STM32F407 firmware and Python bench tools for a four-wheel X-layout omni chassis. It identifies wheel friction and inertia, adds feedforward to the wheel speed loops, and measures spin power. It builds on a colleague's RM2027CB-OMNI project; the team is not named. Straight-line power is not measured.

[Repository](https://github.com/stupid-lemon/2026-omni-wheel-test-car) · C · 2027 · license: not stated · last change 2026-11-30 · **[Code tour](../code-tours/stupid-lemon-2026-omni-wheel-test-car.md)**

## What you need

- RoboMaster C-board (STM32F407IGHx)
- 4 M3508 motors with C620 ESCs, 14:1 reduction ratio
- 4 omni wheels, 75 mm radius, X layout
- SBUS remote control receiver
- Keil MDK (the C51/C251 edition cannot build it)
- STM32CubeProgrammer CLI (author uses STM32CubeCLT 1.22.0) and an SWD probe
- Python 3.9 with pyserial, numpy, matplotlib, opencv-python
- USB connection to the board (CDC serial port) for the bench tools
- Power meter for power calibration; readings are entered by hand or from video frames

## Build and run

1. Choose a branch: `main` is the driving firmware with remote control only; `bench-ident` adds identification commands and 500 Hz telemetry.
2. Check the wheel geometry, current limit, PID and feedforward values at the top of `Application/Src/chassis.c`.
3. Build in Keil with `MDK-ARM/RMCB.uvprojx`, or from the command line: `UV4.exe -b MDK-ARM\RMCB.uvprojx -j0 -o build.log` (`-r` does a full rebuild).
4. Flash over SWD: `STM32_Programmer_CLI.exe -c port=SWD freq=1000 -w MDK-ARM\RMCB\RMCB.hex -v -rst`. Finished hex files are also in `release/`.
5. To calibrate, flash `bench-ident`, connect USB (COM3 on the author's PC) and use `tools/id_bench/identify.py` to confirm which physical wheel is A, B, C and D.
6. Run identification with `host_logger.py` (scenarios `smoke`, `t1` to `t4`, `v`, `all`); it saves npz files. `ARM` takes control from the remote and `DIS` returns it.
7. Run `power_sweep.py --kind spin` (also `line` or `wheel`), enter meter readings with `meter_fill.py`, then fit and plot with `plot_power.py`.
8. Flash `main` again for normal driving.

## Where things are

| Path | What is there |
|---|---|
| `Application/Src/chassis.c` | Kinematics, four wheel speed loops, feedforward; robot parameters at the top |
| `Application/Src/robot_main.c` | Remote control mapping, enable logic, status LED, telemetry |
| `Application/Src/chassis_ident.c` | Identification and calibration firmware, on the bench-ident branch only |
| [`Framework/`](https://github.com/stupid-lemon/2026-omni-wheel-test-car/tree/master/Framework) | Reduced framework: core, CAN/UART/PWM/GPIO/USB drivers, LED, DJI motors, SBUS, PID |
| `tools/id_bench/` | Python tools for identification, power sweeps, video frames, drive logs and plots |
| `tools/id_bench/selftest.py` | Checks the analysis code against synthetic data with known answers |
| [`docs/`](https://github.com/stupid-lemon/2026-omni-wheel-test-car/tree/master/docs) | Method, friction results, power calibration, work summary, and the original project's description |
| [`release/`](https://github.com/stupid-lemon/2026-omni-wheel-test-car/tree/master/release) | Finished firmware hex files and a source diff against the original project |
| [`MDK-ARM/`](https://github.com/stupid-lemon/2026-omni-wheel-test-car/tree/master/MDK-ARM) | Keil project |
| [`RMCB.ioc`](https://github.com/stupid-lemon/2026-omni-wheel-test-car/blob/master/RMCB.ioc) | STM32CubeMX configuration |
| [`CMakeLists.txt`](https://github.com/stupid-lemon/2026-omni-wheel-test-car/blob/master/CMakeLists.txt) | CMake build file; the README does not explain this build |

## Good to know

- Wheel friction is nonlinear: constant plus linear explains 63-85% of the data, constant plus square root of speed 81-96%. The firmware therefore uses a measured 18-point table for feedforward.
- Measured feedforward cut the 10-90% rise time at start from 250-316 ms to 28-36 ms, and the spread between the four wheels from 62 ms to 4 ms.
- Inertia term is 4.73-4.96e-4 A/(deg/s²), within 5% across wheels, cross-checked by step, coast-down and regression. The firmware uses 4.80e-4.
- Spin power fits P = 0.378 x rpm - 2.35 W with R² = 0.9998; the planned test points were 30, 60, 90 and 120 rpm. Straight-line power was not measured because it needs at least 20 m of floor.
- For another robot, change the 75 mm wheel radius, 210 mm wheelbase and track, 10 A per-wheel limit and PID (kp 0.004, ki 0.02), then measure the friction table and inertia again.
- The ESC IDs are not in order: wheel A=1, B=4, C=2, D=3. A/C and B/D are the diagonal pairs. Check this mapping before driving another chassis.
- There is no IMU, so spin angle has no closed loop, and there is no power limit. The car still drifts slightly right; a fixed yaw trim of -0.02 rad/s per m/s was added but not calibrated.
- Known fault: feedback from ESC ID 1 can drop out after 15-20 s. It also happens with the original firmware; the author blames a CAN connector or harness contact.
- In bench mode, current is cut after 250 ms without a valid command, and moving a remote stick past 0.30 ends PC control. No license is stated, and the documentation is in Chinese.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
