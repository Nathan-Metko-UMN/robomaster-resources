# Firmware_flight: PX4-style multirotor flight controller for the RoboMaster A board

<!-- source: https://github.com/piaochenghzang/Firmware_flight -->
<!-- section: embedded/dart-drone-control -->
<!-- about: Experimental PX4-style multirotor flight firmware in C for the RoboMaster A board (STM32F427), with EKF2 attitude estimation and QGroundControl tuning; manual flight not yet verified. -->

Experimental C firmware that turns the STM32F427-based RoboMaster A board into a multirotor flight controller, modeled on PX4's modules. By GitHub user piaochenghzang; no team is named. Estimation, control and tuning code is listed as supported, but basic manual flight is still the goal, not a reported result.

[Repository](https://github.com/piaochenghzang/Firmware_flight) · C · license: not stated · last change 2026-06-30

## What you need

- RoboMaster A board (STM32F427)
- Multirotor airframe with motors and propellers (models not stated)
- Accelerometer, gyroscope and magnetometer (models not stated)
- Remote control for manual flight (model not stated)
- Keil MDK with ARMClang (version not stated)
- Optional: VS Code with the Keil Assistant extension
- QGroundControl (QGC), connected over MAVLink

## Build and run

1. Open `project/Firmware_F427.uvprojx` in Keil MDK, or load it in VS Code through Keil Assistant.
2. Build the target `Firmware_F427` with ARMClang.
3. With propellers off, connect QGC and confirm that it reads the full parameter list. Check roll, pitch and yaw directions and the accelerometer, gyroscope and magnetometer calibration.
4. Still without propellers, arm and check motor output, motor numbering, spin direction, mixing direction and stick directions.
5. On a test stand or held by hand, tilt the frame and confirm the correct side compensates. Check that rate setpoint and actual rate have the same sign and that torque does not saturate abnormally.
6. Tune `MC_*` and `EKF2_*` parameters in QGC. Watch the rate controller curves (`rr_*`, `pr_*`, `yr_*`) in MAVLink Inspector / Analyze.
7. For first liftoff, raise throttle slowly and cut it at any sign of a flip. If it flips, check motor order, spin direction, mixing matrix and axis directions before changing PID. Tune yaw after roll and pitch are stable.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/piaochenghzang/Firmware_flight/blob/main/README.md) | Architecture, data flow, tuning parameters and preflight checks (Chinese) |
| `project/Firmware_F427.uvprojx` | Keil MDK project file |
| `src/main/` | Main entry point |
| `src/drivers/` | System startup and driver layer entry |
| `src/sensors/` | IMU, angular velocity, acceleration and magnetometer processing |
| `src/ekf/` | EKF2 attitude estimation, sensor fusion and output prediction |
| `src/control/` | Attitude control, rate control and control allocation |
| `src/fc/` | Commander, remote control input and runtime state |
| `src/uORB/` | Message definitions and publish/subscribe mechanism |
| `src/communicate/` | USB, MAVLink and ATKP communication |
| `src/config/src/config_param.c` | Default parameter values; metadata is in param.c in the same folder |
| [`lib/`](https://github.com/piaochenghzang/Firmware_flight/tree/main/lib) | Top-level library folder; contents not described in the README |

## Good to know

- The README gives no flight results, test logs or measured performance. Its next step is to finish verifying basic manual flight, so treat the firmware as unproven in the air.
- Not documented: flashing steps, wiring, motor outputs, ESC protocol, sensor models, supported frame layouts and remote control setup. You will need to find these in the source.
- Control chain: manual setpoint and attitude feed the attitude controller, then the rate controller, then the control allocator, which outputs `actuator_motors`. Modules are decoupled through uORB messages.
- Parameter changes from QGC reach the EKF and controllers immediately, even in flight. They are written to flash only while disarmed.
- EKF2 runs as a single instance, with a PX4-style selector and health status publishing. Height and position sources are not connected yet, so the README describes attitude estimation only.
- Tuning curves are sent as `NAMED_VALUE_FLOAT` messages: setpoint, actual rate, error, P/I/D/feedforward terms and torque for each axis. Fuller MAVLink `PID_TUNING` support is planned.
- Adding a parameter means editing four files under `src/config/`: `interface/parameters.h`, `interface/config_param.h`, `src/config_param.c` and `src/param.c`.
- The GitHub description says an onboard computer and a robotic arm for autonomous grasping will come later. The README does not list either as present.
- No license is stated. The repository has 0 stars, was created 2026-05-18 and last changed 2026-06-30.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
