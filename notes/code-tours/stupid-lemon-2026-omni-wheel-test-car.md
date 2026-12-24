# Code tour: Omni-wheel test car: C-board chassis firmware with measured feedforward (season 2027)

<!-- source: https://github.com/stupid-lemon/2026-omni-wheel-test-car -->
<!-- section: embedded/chassis-control -->
<!-- about: STM32F407 C-board firmware for a four-wheel X-layout omni chassis with measured friction and inertia feedforward, plus Python tools for wheel identification and power calibration. -->

FreeRTOS C firmware for a RoboMaster C board (STM32F407) that drives a four-wheel X-layout omni chassis (M3508 + C620) from an SBUS remote, plus Python PC tools that measure wheel friction, inertia and power. The `main` branch is a complete remote-driven chassis only: no gimbal, IMU or referee system code.

[Repository](https://github.com/stupid-lemon/2026-omni-wheel-test-car) · 2027 · license: not stated · commit `7fb9204` of 2026-11-30 · [README notes](../repos/stupid-lemon-2026-omni-wheel-test-car.md)

## How it runs

1. Start-up: `main()` in `Core/Src/main.c` sets up clocks and CubeMX peripherals, then starts FreeRTOS. `default_task` starts USB, calls `framework_init()`, then `robot_main()`.
2. `framework_init()` in `Framework/Src/framework.c` starts the DWT timer, watchdog, GPIO and PWM, then the CAN and UART tasks and the USB buffer.
3. `robot_main()` in `Application/Src/robot_main.c` creates one task, `chassis_task`, with a 2 ms period (500 Hz) and normal priority.
4. Remote: `Framework/Src/remote/sbus.c` decodes 25-byte SBUS frames from `UART_DBUS`. The receiver counts as offline after 100 ms without a valid frame.
5. Enable: `chassis_task` calls `chassis_start()` only when the remote is online, all four ESCs are registered and three stick channels are within 0.10 of center. Losing the remote calls `chassis_stop()`.
6. Stick mapping in `robot_main.c`: 0.05 deadband, full stick 4 m/s and 12 rad/s, cubic curve on turning (`APP_TURN_EXPO` 0.55), plus a small yaw trim proportional to forward speed.
7. `chassis_update()` in `Application/Src/chassis.c` ramps body speed, converts it to wheel targets in deg/s, limits them, then runs one speed PID per wheel.
8. Feedforward in `chassis.c`: an 18-point friction table per wheel plus inertia times target acceleration, added to the PID output. With a zero target and a wheel above 80 deg/s, braking at 2.5 A plus the friction current replaces the PID.
9. Output: `motor_dji_setCurrent()` in `Framework/Src/motor/dji.c` stores the command. The `djiMotor` task sends CAN ID 0x200 about every 1 ms, and a command expires after 20 ms.
10. Telemetry: `telemetry_send()` in `robot_main.c` sends 16 floats over USB CDC at 50 Hz in VOFA+ JustFloat format: sticks, wheel targets, speeds, currents and a feedback flag.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/stupid-lemon/2026-omni-wheel-test-car/blob/7fb920467dcb2514edef3c07bb1a519bb63da99a/README.md) | Results, branches, build and flash commands, bench commands, key parameters and known problems (Chinese). |
| [`Application/Src/chassis.c`](https://github.com/stupid-lemon/2026-omni-wheel-test-car/blob/7fb920467dcb2514edef3c07bb1a519bb63da99a/Application/Src/chassis.c) | Main file: robot sizes, limits, friction table, motor IDs, PID gains, kinematics, braking and feedforward. |
| [`Application/Inc/chassis.h`](https://github.com/stupid-lemon/2026-omni-wheel-test-car/blob/7fb920467dcb2514edef3c07bb1a519bb63da99a/Application/Inc/chassis.h) | Axis and unit rules, wheel layout drawings, `chassis_t` and `chassis_telemetry_t`. |
| [`Application/Src/robot_main.c`](https://github.com/stupid-lemon/2026-omni-wheel-test-car/blob/7fb920467dcb2514edef3c07bb1a519bb63da99a/Application/Src/robot_main.c) | Remote mapping, driving feel constants, enable logic, status light colors and USB telemetry. |
| [`Framework/Inc/motor/dji.h`](https://github.com/stupid-lemon/2026-omni-wheel-test-car/blob/7fb920467dcb2514edef3c07bb1a519bb63da99a/Framework/Inc/motor/dji.h) | Contract of the C610/C620/GM6020 driver: units, timeouts, CAN IDs, offline rules. Code is in `Framework/Src/motor/dji.c`. |
| [`Framework/Src/bsp/can.c`](https://github.com/stupid-lemon/2026-omni-wheel-test-car/blob/7fb920467dcb2514edef3c07bb1a519bb63da99a/Framework/Src/bsp/can.c) | CAN receive and transmit tasks, filters, bus-off recovery and latest-frame send slots. |
| [`Framework/Src/remote/sbus.c`](https://github.com/stupid-lemon/2026-omni-wheel-test-car/blob/7fb920467dcb2514edef3c07bb1a519bb63da99a/Framework/Src/remote/sbus.c) | SBUS frame check and channel decoding. |
| [`Framework/Src/algorithm/pid.c`](https://github.com/stupid-lemon/2026-omni-wheel-test-car/blob/7fb920467dcb2514edef3c07bb1a519bb63da99a/Framework/Src/algorithm/pid.c) | Positional PID with integral limit, integral separation and anti-windup. |
| [`Framework/`](https://github.com/stupid-lemon/2026-omni-wheel-test-car/tree/7fb920467dcb2514edef3c07bb1a519bb63da99a/Framework) | Rest of the small framework: UART, USB, PWM, GPIO, LED, watchdog, OS wrapper and `panic`. |
| [`Core/`](https://github.com/stupid-lemon/2026-omni-wheel-test-car/tree/7fb920467dcb2514edef3c07bb1a519bb63da99a/Core) | CubeMX start-up, clock, pin and FreeRTOS configuration. |
| [`tools/id_bench/scenarios.py`](https://github.com/stupid-lemon/2026-omni-wheel-test-car/blob/7fb920467dcb2514edef3c07bb1a519bb63da99a/tools/id_bench/scenarios.py) | Bench tests: t1 constant speed, t2 coast-down, t3 current step, t4 breakaway current, v body speed step. |
| [`tools/id_bench/id_fit.py`](https://github.com/stupid-lemon/2026-omni-wheel-test-car/blob/7fb920467dcb2514edef3c07bb1a519bb63da99a/tools/id_bench/id_fit.py) | Fits friction and inertia from the recorded tests, with three inertia methods to compare. |
| [`tools/id_bench/power_sweep.py`](https://github.com/stupid-lemon/2026-omni-wheel-test-car/blob/7fb920467dcb2514edef3c07bb1a519bb63da99a/tools/id_bench/power_sweep.py) | Runs spin, wheel or straight-line speed steps. `meter_fill.py` then adds power meter readings taken by eye, and `plot_power.py` fits and plots the curve. |
| [`tools/id_bench/runs/`](https://github.com/stupid-lemon/2026-omni-wheel-test-car/tree/7fb920467dcb2514edef3c07bb1a519bb63da99a/tools/id_bench/runs) | Recorded test data (`.npz`, `.json`) and two spin power CSV files. |
| [`docs/`](https://github.com/stupid-lemon/2026-omni-wheel-test-car/tree/7fb920467dcb2514edef3c07bb1a519bb63da99a/docs) | Chinese reports: friction identification plan and results, power calibration, work summary, original project notes. |
| [`release/`](https://github.com/stupid-lemon/2026-omni-wheel-test-car/tree/7fb920467dcb2514edef3c07bb1a519bb63da99a/release) | Prebuilt `RMCB-2026-11-29.hex` and a patch against the original project. |

## To run it on your robot

- Sizes in `Application/Src/chassis.c`: `CHASSIS_WHEEL_RADIUS_MM` 75, `CHASSIS_HALF_WHEELBASE_MM` 210, `CHASSIS_HALF_TRACK_MM` 210. Integers only. The last two are distances from the center, not full wheelbase and track.
- Motors in `s_motorConfig` (`chassis.c`): all on `CAN_1`, C620 IDs A=1, B=4, C=2, D=3, `reductionRatio` 14.0, `direction` +1. A wrong sign gives positive feedback and a runaway wheel.
- Layout in `chassis.c`: `CHASSIS_LAYOUT_X` 1 means wheels at the four corners, 0 means front, right, rear and left.
- Feedforward in `chassis.c`: `s_ffCurrent` (A) and `CHASSIS_FF_J_A_PER_DEG_S2` 4.80e-4 were measured on this car, wheels off the ground. Re-measure, or set `CHASSIS_FF_ENABLE` and `CHASSIS_BRAKE_FRICTION_ENABLE` to 0 (braking uses the table too).
- Limits and gains in `chassis.c`: 4000 deg/s and 10 A per wheel, 30 m/s^2 acceleration, 80 rad/s^2 angular acceleration, PID kp 0.004, ki 0.02, kd 0, integral limit 2 A.
- Remote in `robot_main.c`: channel 2 is forward, 1 is sideways, 4 is turn, with `APP_SIGN_VX` and `APP_SIGN_VY` at -1 for a T8FB remote. Another remote protocol needs a new decoder beside `sbus.c`.
- Yaw trim in `robot_main.c`: `APP_YAW_TRIM_PER_MPS` -0.02 corrects this car's drift to the right. Set it to 0 first on another robot.
- PC tools: the README expects port `COM3`, and its Keil and STM32 programmer paths belong to the author's PC. `plot_power.py` hard-codes idle draw as 0.16 A and 3.8 W.

## Worth reusing

- Friction table and inertia feedforward in `chassis.c` (`ff_frictionCurrent` and the block in `chassis_update`): plain C, but needs your own measured table.
- `Framework/Src/motor/dji.c`: M2006, M3508 and GM6020 current driver with timeouts. Needs `bsp/can.c`, `core/watchdog.c`, `algorithm/encode.c`, `debug/panic.c` and FreeRTOS.
- `Framework/Src/bsp/can.c`: queued CAN with bus-off recovery and expiring latest-frame slots. Needs STM32 HAL bxCAN and FreeRTOS.
- `Framework/Src/algorithm/pid.c`: self-contained PID. Needs only `tools.h` and `panic`.
- `tools/id_bench/id_fit.py` and `scenarios.py`: friction and inertia test method. Needs numpy and firmware that accepts the `ARM`, `DIS`, `W`, `I`, `V`, `Z` commands.
- `Framework/Src/remote/sbus.c` with `uart_subscribeFrame()` in `bsp/uart.c`: fixed-length SBUS reception by DMA and idle detection.

## Watch out

- The bench tools need the `bench-ident` branch. `main` lacks `chassis_ident.c` and sends 16-float JustFloat frames, while `protocol.py` expects `A5 5A` frames with 19 floats (79 bytes). Its header comment still says 63 bytes.
- No power limit, IMU or separate enable switch. The car arms itself once the remote is online, all ESCs answer and the sticks are centered. Each wheel may draw up to 10 A.
- README reports that the ID1 ESC drops out after 15 to 20 s, blamed on wiring. `dji.c` keeps a motor offline until `motor_dji_reset()`. The part of `chassis_update()` that checks feedback was cut from the source I saw.
- Check the braking: `CHASSIS_BRAKE_FRICTION_ENABLE` adds each wheel's friction current to 2.5 A. Friction already slows the wheel, so this seems to widen the difference between wheels that the comment says it removes.
- `host_logger.py --sim` looks broken: `SimLink` in `plant.py` builds 15-value frames, but `protocol.py` reads the mode from index 18. I did not see `selftest.py`, so its state is unknown.
- `analyze_v.py` passes names ending in `.npz` to `load_run()`, which adds `.npz` again, so its documented usage should fail. Comments in `host_logger.py` are garbled by a wrong text encoding.
- Some comments are stale: braking thresholds are 80 and 40 deg/s, not 40 and 12. Wheel labels say front, right, rear, left, but the X layout puts A front left, B front right, C rear right, D rear left.
- No license is stated. The README builds `MDK-ARM/RMCB.uvprojx`, which is not in the file list I had. `panic()` disables interrupts and loops forever without saving the message, so faults need a debugger.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
