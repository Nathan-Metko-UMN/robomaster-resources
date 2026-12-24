# TiltAHRS: gyro and accelerometer attitude estimation module for XRobot / LibXR

<!-- source: https://github.com/xrobot-org/TiltAHRS -->
<!-- section: embedded/state-estimation -->
<!-- about: C++ attitude estimation module for XRobot / LibXR that fuses gyro and accelerometer data, learns gyro bias at rest, handles gyro saturation, and gives relative yaw only. -->

C++ module from xrobot-org that estimates attitude from a gyro and accelerometer in its own high-priority thread, and publishes quaternion and Euler topics. It is a single module, not full firmware, and needs an XRobot 1.0 project around it.

[Repository](https://github.com/xrobot-org/TiltAHRS) · C++ · license: Apache-2.0 · last change 2026-12-02

## What you need

- XRobot 1.0 project; the README example is for `bsp-dev-c` or `bsp-dev-mc02`
- LibXR, with a `LibXR::RamFS` registered as `ramfs` and `LibXR::Timebase` initialized
- An IMU driver module that publishes gyro (rad/s) and accelerometer (g) topics; the example uses `xrobot-org/BMI088`
- Eigen vector type `Eigen::Matrix<float, 3, 1>` for the input topics
- Worker thread stack: 2048 bytes by default, 1024 bytes minimum

## Build and run

1. In `User/xrobot.yaml`, keep the board's existing `xrobot-org/BMI088` hardware settings and note its gyro and accelerometer topic names.
2. Remove `xrobot-org/MadgwickAHRS` if the project uses it. Both modules register the `ahrs` command and the same default output topics.
3. Add module `xrobot-org/TiltAHRS` with `ramfs: ramfs`, and set `gyro_topic_name` and `accl_topic_name` to match the IMU, for example `bmi088_gyro` and `bmi088_accl`.
4. Set `gyro_full_scale_dps` to the gyro's range (default 2000). Defaults for the rest: `tau_acc` 3.0 s, `enable_zaru` true, `rest_accl_limit` 0.05 g.
5. Subscribe to `ahrs_quaternion` and `ahrs_euler` in your control code. Both carry the gyro sample's timestamp.
6. On the device command line, run `ahrs status` to see readiness, sample period, rest and saturation flags, learned bias and Euler angles.
7. Run `ahrs show [time_ms] [interval_ms]` (time 1 to 60000, interval 10 to 5000) to print Euler angles and quaternion, or `ahrs print_quat [time_ms] [interval_ms]` for a CSV stream for VOFA+.
8. Use `ahrs zaru <on|off>` to switch bias learning at runtime (off keeps the learned bias), and `ahrs reset` to clear the filter and bias.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/xrobot-org/TiltAHRS/blob/master/README.md) | Parameters, topics, YAML example, CLI commands and constraints; partly in English, details in Chinese |
| [`TiltAHRS.hpp`](https://github.com/xrobot-org/TiltAHRS/blob/master/TiltAHRS.hpp) | The XRobot module |
| [`TiltFilter.hpp`](https://github.com/xrobot-org/TiltAHRS/blob/master/TiltFilter.hpp) | The filter, with its full `Config` settings; tilt correction derived from BasicVQF |
| [`test/`](https://github.com/xrobot-org/TiltAHRS/tree/master/test) | Tests; contents not described in the README |
| [`CMakeLists.txt`](https://github.com/xrobot-org/TiltAHRS/blob/master/CMakeLists.txt) | CMake build file |
| [`LICENSE`](https://github.com/xrobot-org/TiltAHRS/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- Yaw is relative: there is no magnetometer, so it is integrated from the gyro. Roll and pitch are corrected against gravity.
- Tilt correction low-pass filters acceleration in the inertial frame (BasicVQF structure). Gyro bias is learned while the IMU is at rest, using a Welford online variance.
- Saturation recovery uses thresholds at 0.86 and 0.98 of `gyro_full_scale_dps`. A value of 0 or less turns it off.
- On FreeRTOS or ThreadX, which lack `Thread::Join()`, the instance must have static lifetime and must not be destroyed at runtime.
- Each active instance needs unique output topic names, and its gyro and accelerometer topics must differ. Only the first instance on a given `RamFS` gets the `ahrs` command.
- An optional gyro correction topic is off by default. Set `gyro_corr_topic_name` to enable it; it publishes once every 20 frames.
- The README gives no accuracy, drift or CPU load figures, no performance comparison with MadgwickAHRS, and no build, flash or test instructions.
- The repository was created and last changed on 2026-12-02 and has 2 stars. The README does not mention use on a competition robot.
- Code is Apache-2.0, except the core tilt correction in `TiltFilter.hpp`, which derives from BasicVQF by Daniel Laidig and Thomas Seel (MIT).

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
