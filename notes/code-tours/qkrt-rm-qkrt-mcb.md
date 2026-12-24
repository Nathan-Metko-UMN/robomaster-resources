# Code tour: QKRT qkrt-mcb: infantry, hero and sentry firmware on Taproot, 2026 season

<!-- source: https://github.com/qkrt-rm/qkrt-mcb -->
<!-- section: embedded/robot-code -->
<!-- about: QKRT's 2026 Type C board firmware for infantry, hero and sentry, built on Taproot, with gimbal-relative chassis drive and navigation input from an onboard computer. -->

C++ firmware for the RoboMaster Type C board, built on Taproot and modm. One project builds infantry (`TARGET_STANDARD`), hero or sentry code. It has manual and navigation-driven chassis commands, but chassis power limiting is still a TODO. Most gimbal, shooter and robot setup files exist but were not visible for this tour.

[Repository](https://github.com/qkrt-rm/qkrt-mcb) · Queen's Knights Robotics Team (Queen's University) · 2026 · license: GPL-3.0 · commit `cef9e1c` of 2026-12-05

## How it runs

1. Robot choice: `src/control/robots/robot.hpp` includes `standard.hpp`, `standard_1v1.hpp`, `hero.hpp` or `sentry.hpp` depending on the `TARGET_*` macro. `src/main.cpp` then creates one global `control::Robot`.
2. Start-up: `initializeIo()` in `src/main.cpp` starts CAN, remote, BMI088 IMU (500 Hz, Mahony Kp 0.5, Ki 0), referee system serial, terminal and `visionCoprocessor`. It requests a 2000-sample IMU calibration, waits 1000 ms, then calls `robot.initialize()`.
3. Fast loop: `updateIo()` in `src/main.cpp` runs every pass, with a 10 us delay between passes. It polls CAN, the referee system, remote, IMU and onboard computer serial, and calls `visionCoprocessor.sendData()`.
4. 2 ms loop in `src/main.cpp`: `sendMotorTimeout` triggers `bmi088.periodicIMUUpdate`, `commandScheduler.run`, `djiMotorTxHandler.encodeAndSendCanData` and `terminalSerial.update`, in that order.
5. Manual drive: `HolonomicChassisCommand::execute()` in `src/control/chassis/holonomic_chassis_command.cpp` reads operator X/Y, caps the vector at length 1, scales by max speed and boost, and rotates it by `m_turret.getYaw()`.
6. Navigation drive: `src/control/chassis/auto/auto_holonomic_chassis_command.cpp` uses `getNavData()` `xVel` and `yVel` times 2.0 when `getAutoNavInput()` is true, else the operator sticks. Spinning still comes from `getChassisBeyblade()`.
7. Wheel mixing: both chassis commands compute LF = vx+vy+w, LB = vx-vy+w, RF = vx-vy-w, RB = vx+vy-w and pass them to `setWheelVelocities()` in m/s.
8. Wheel control: `src/control/chassis/holonomic_chassis_subsystem.cpp` converts m/s to motor shaft rad/s. `refresh()` runs one velocity PID per wheel and calls `setDesiredOutput()`. If `isEmergencyStopActive()` is true, the PIDs are reset and fed 0.
9. Motor output: `taproot/src/tap/motor/dji_motor.cpp` limits the value to 16 bits, applies inversion and packs it into the CAN frame. Feedback returns through `can_rx_handler.cpp` to `DjiMotor::processMessage()`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/qkrt-rm/qkrt-mcb/blob/cef9e1c9c1b4f27f13c419404d58db2c49139053/README.md) | Setup, clone with submodules, `scons build`, `scons run robot=TARGET_STANDARD` and debugger links. |
| [`qkrt-mcb-project/src/main.cpp`](https://github.com/qkrt-rm/qkrt-mcb/blob/cef9e1c9c1b4f27f13c419404d58db2c49139053/qkrt-mcb-project/src/main.cpp) | Start-up order, the fast I/O loop and the 2 ms control loop. |
| [`qkrt-mcb-project/src/control/robots/`](https://github.com/qkrt-rm/qkrt-mcb/tree/cef9e1c9c1b4f27f13c419404d58db2c49139053/qkrt-mcb-project/src/control/robots) | `robot.hpp` picks the robot from the `TARGET_*` macro. The per-robot headers it includes are here (9 files, only `robot.hpp` seen). |
| [`qkrt-mcb-project/robot-type/robot_type.hpp`](https://github.com/qkrt-rm/qkrt-mcb/blob/cef9e1c9c1b4f27f13c419404d58db2c49139053/qkrt-mcb-project/robot-type/robot_type.hpp) | Defines the target macro. The committed version sets `TARGET_SENTRY`. |
| [`qkrt-mcb-project/src/control/`](https://github.com/qkrt-rm/qkrt-mcb/tree/cef9e1c9c1b4f27f13c419404d58db2c49139053/qkrt-mcb-project/src/control) | Holds `control_operator_interface.hpp`, the source of stick, boost, spinning and auto-navigation inputs (not seen). |
| [`qkrt-mcb-project/src/control/chassis/holonomic_chassis_command.cpp`](https://github.com/qkrt-rm/qkrt-mcb/blob/cef9e1c9c1b4f27f13c419404d58db2c49139053/qkrt-mcb-project/src/control/chassis/holonomic_chassis_command.cpp) | Manual drive: gimbal-relative rotation, boost and wheel mixing. |
| [`qkrt-mcb-project/src/control/chassis/holonomic_chassis_subsystem.hpp`](https://github.com/qkrt-rm/qkrt-mcb/blob/cef9e1c9c1b4f27f13c419404d58db2c49139053/qkrt-mcb-project/src/control/chassis/holonomic_chassis_subsystem.hpp) | `ChassisConfig` (motor IDs, CAN bus, PID), wheel size and reduction ratio. The `.cpp` holds the wheel PID loop. |
| [`qkrt-mcb-project/src/control/chassis/auto/`](https://github.com/qkrt-rm/qkrt-mcb/tree/cef9e1c9c1b4f27f13c419404d58db2c49139053/qkrt-mcb-project/src/control/chassis/auto) | `AutoHolonomicChassisCommand`, which drives from onboard computer navigation data. |
| [`qkrt-mcb-project/src/communication/`](https://github.com/qkrt-rm/qkrt-mcb/tree/cef9e1c9c1b4f27f13c419404d58db2c49139053/qkrt-mcb-project/src/communication) | `aim_message.hpp` defines `TurretData` (x, y, z floats). `vision_coprocessor.hpp` is the onboard computer link (not seen). `logger/` is the log helper. |
| [`qkrt-mcb-project/src/control/turret/`](https://github.com/qkrt-rm/qkrt-mcb/tree/cef9e1c9c1b4f27f13c419404d58db2c49139053/qkrt-mcb-project/src/control/turret) | Gimbal code, called turret here. `auto/turret_kalman_constants.hpp` holds the 6-state target filter matrices. The other files were not seen. |
| [`qkrt-mcb-project/src/control/agitator/`](https://github.com/qkrt-rm/qkrt-mcb/tree/cef9e1c9c1b4f27f13c419404d58db2c49139053/qkrt-mcb-project/src/control/agitator) | Feeder wheel code, with separate folders for M2006 and M3508 motors (not seen). |
| [`qkrt-mcb-project/src/control/flywheel/`](https://github.com/qkrt-rm/qkrt-mcb/tree/cef9e1c9c1b4f27f13c419404d58db2c49139053/qkrt-mcb-project/src/control/flywheel) | Friction wheel code, with separate folders for M3508 and Snail motors (not seen). |
| [`qkrt-mcb-project/taproot/src/tap/motor/`](https://github.com/qkrt-rm/qkrt-mcb/tree/cef9e1c9c1b4f27f13c419404d58db2c49139053/qkrt-mcb-project/taproot/src/tap/motor) | Taproot DJI motor driver, encoder, CAN IDs, terminal command and motor simulator. Generated code. |
| [`qkrt-mcb-project/taproot/src/tap/communication/serial/`](https://github.com/qkrt-rm/qkrt-mcb/tree/cef9e1c9c1b4f27f13c419404d58db2c49139053/qkrt-mcb-project/taproot/src/tap/communication/serial) | Referee system parser: `dji_serial.cpp` does framing and CRC, `ref_serial.cpp` decodes messages. |
| [`qkrt-mcb-project/taproot/src/tap/control/chassis/`](https://github.com/qkrt-rm/qkrt-mcb/tree/cef9e1c9c1b4f27f13c419404d58db2c49139053/qkrt-mcb-project/taproot/src/tap/control/chassis) | Taproot `PowerLimiter`. The chassis subsystem does not use it. |

## To run it on your robot

- Target: build with `robot=TARGET_STANDARD`, `TARGET_HERO` or `TARGET_SENTRY`. For a new robot, add a branch in `robot.hpp` and a header that defines `control::Robot`. The scripts in `build_tools/` may also need the new name (not seen).
- Chassis motors: fill `ChassisConfig` with four motor IDs, one shared CAN bus and the wheel PID. The struct is in `holonomic_chassis_subsystem.hpp`. The values are not in the files seen, so check `src/control/robots/`.
- Wheel size: `mpsToRps()` in `holonomic_chassis_subsystem.hpp` hard-codes `GEAR_RATIO` 19.0 and `WHEEL_DIAMETER_M` 0.152 m for every target. Change both for other wheels or gearboxes.
- Motor direction: the `HolonomicChassisSubsystem` constructor inverts RB and RF and leaves LF and LB normal. Change these flags if your motors are mounted differently.
- Speeds: set `chassisCommandConfig` in `holonomic_chassis_command.hpp`. Defaults are `maxChassisSpeed` 0.5, `maxRotSpeed` 0.35 and `boostMultiplier` 1.3. The first two are used as wheel speeds in m/s.
- CAN wiring: `taproot/src/tap/communication/can/can.cpp` uses D0/D1 for CAN 1 and B5/B6 for CAN 2, both at 1 Mbps. `MotorId` covers feedback IDs 0x201 to 0x208.
- Target filter: `src/control/turret/auto/turret_kalman_constants.hpp` assumes vision data at 60 Hz (`VISION_DT` 1/60 s). Change it to your camera rate, then retune `KALMAN_Q` and `KALMAN_R`.
- Onboard computer: match your messages to `TurretData` in `aim_message.hpp` and `NavData`, which has at least `xVel` and `yVel`. The serial port and message IDs are not in the files seen.

## Worth reusing

- `HolonomicChassisSubsystem` and `HolonomicChassisCommand`: gimbal-relative four-wheel drive with spinning. Needs Taproot, the project's `Drivers`, `TurretSubsystem` and `ControlOperatorInterface`.
- `src/main.cpp`: a short example of a Taproot main loop with fast I/O and a 2 ms control tick. Needs Taproot and a `control::Robot` class.
- `turret_kalman_constants.hpp`: constant-velocity 3D position filter matrices, laid out for `tap::algorithms::KalmanFilter<6, 3>`.
- Taproot `PowerLimiter`: returns a 0 to 1 ratio to multiply motor outputs by, based on the power buffer. Needs current and voltage sensors. Without referee system data it returns 1 (no limit).
- Taproot `DJISerial` and `RefSerial`: referee system framing, CRC checks and message decoding. Depends on the Taproot UART and `Drivers` classes.
- Taproot `motorsim/`: simulates DJI motor CAN feedback on a PC, with an M3508 configuration included. Only compiled when `PLATFORM_HOSTED` is set.

## Watch out

- No chassis power limit: `refresh()` in `holonomic_chassis_subsystem.cpp` has only a TODO for it. Add one before a match with referee system power rules.
- Wrong-unit clamp: `setWheelVelocities()` limits wheel speed in rad/s to `MAX_CURRENT` (16384), a motor current value. It does not usefully limit speed. The real output cap must come from the PID settings.
- `robot_type.hpp` is committed with `TARGET_SENTRY`. Pass `robot=` on every build and check which target was compiled before flashing. How the build uses this file was not visible.
- Navigation values act like stick input, not m/s: `xVel` and `yVel` are doubled, capped at length 1, then multiplied by `maxChassisSpeed`. The command itself has no check for old data or match stage.
- `AutoHolonomicChassisCommand` has leftovers: it prints "hello bool true" or "hello bool false", reads referee system data without using it, ignores `boostMultiplier`, and keeps unused flags such as `isHardCode`.
- IMU calibration is requested at every boot with 2000 samples, about 4 s at 500 Hz, so keep the robot still after power-on. `main.cpp` waits only 1000 ms before `robot.initialize()`.
- `ref_serial.hpp` targets referee system protocol 1.7.0 (March 2025). The fixed-length decoders seen drop a message of any other length without raising an error, so compare lengths with the current protocol.
- License: the project and Taproot are GPL-3.0, so shared derived firmware must stay GPL. The bundled modm files are MPL 2.0. Taproot files are marked as generated, do not edit.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
