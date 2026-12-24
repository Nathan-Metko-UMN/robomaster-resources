# MadgwickAHRS: attitude estimation module for the XRobot / LibXR framework

<!-- source: https://github.com/xrobot-org/MadgwickAHRS -->
<!-- section: embedded/state-estimation -->
<!-- about: C++ LibXR module that turns gyroscope and accelerometer topics into quaternion and Euler angles with the Madgwick filter, with shell commands for plotting and a yaw drift test. -->

C++ module from the xrobot-org project that fuses gyroscope and accelerometer data with the Madgwick filter and publishes a quaternion and Euler angles. It is not tied to one robot type. It is a single-header building block for LibXR firmware, not a complete robot program.

[Repository](https://github.com/xrobot-org/MadgwickAHRS) · C++ · XRobot · license: Apache-2.0 · last change 2026-10-11

## What you need

- LibXR (required library, version not stated)
- An IMU module that publishes gyroscope and accelerometer topics, for example `xrobot-org/BMI088`
- A LibXR RamFS instance registered by the board support package with `XR_REGISTER`
- The `xrobot` command-line tool, if you add the module the documented way
- VOFA+ plotter on a PC (optional, for viewing quaternion output)

## Build and run

1. In an existing XRobot project, add an instance: `xrobot instance add xrobot-org/MadgwickAHRS`.
2. In the generated YAML entry, set `ramfs` to the RamFS name your board support package registers with `XR_REGISTER`.
3. Set `gyro_topic_name` and `accl_topic_name` to the names your IMU module publishes, for example `bmi088_gyro` and `bmi088_accl`.
4. Set the filter gain `beta`. The code default is 0.05; the README example uses 0.033. Keep `task_stack_depth` at 2048 bytes or adjust it.
5. Subscribe your own code to `ahrs_quaternion` and `ahrs_euler` (default names, angles in rad).
6. Check the output from the shell with `ahrs show <time_ms> <interval_ms>`, or `ahrs print_quat <time_ms> <interval_ms>` for VOFA+ format. The interval is clamped to 2 to 1000 ms.
7. Hold the board still and run `ahrs test`. It waits 3 s, measures yaw drift over 10 s and prints the result in degrees per minute.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/xrobot-org/MadgwickAHRS/blob/master/README.md) | Chinese and English reference: behavior, shell commands, constructor, topics, YAML example |
| [`MadgwickAHRS.hpp`](https://github.com/xrobot-org/MadgwickAHRS/blob/master/MadgwickAHRS.hpp) | The module's only C++ source file |
| [`CMakeLists.txt`](https://github.com/xrobot-org/MadgwickAHRS/blob/master/CMakeLists.txt) | CMake build file for the module |
| [`.github/`](https://github.com/xrobot-org/MadgwickAHRS/tree/master/.github) | GitHub configuration folder; contents not listed |
| [`LICENSE`](https://github.com/xrobot-org/MadgwickAHRS/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- The README is already bilingual, so an English reader can use it directly.
- The filter runs once per gyroscope message in a high-priority thread named `ahrs` and uses the latest accelerometer message. The time step comes from gyroscope message timestamps, so those must be correct.
- Only gyroscope and accelerometer topics are subscribed; there is no magnetometer input. Yaw therefore has no absolute reference and will drift. The README gives no measured drift figures.
- Gyroscope input must be in rad/s. Accelerometer input can be in any unit because it is normalized. If the accelerometer vector is zero, the module only integrates the gyroscope.
- The default input names are `imu_gyro` and `imu_accl`. If a subscribed topic does not exist, the thread waits for it to be created, so a wrong name means no output.
- The monitor function logs a warning if the quaternion contains NaN or Inf. The README does not describe any automatic reset.
- The README does not cover building, flashing, supported boards, LibXR version, CPU load or gyroscope bias calibration. Set up an XRobot project first.
- License is Apache-2.0. The repository was created 2025-03-30 and last changed 2026-10-11.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
