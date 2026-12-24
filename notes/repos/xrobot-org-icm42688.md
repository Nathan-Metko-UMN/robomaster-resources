# ICM42688: XRobot/LibXR driver module for the TDK ICM42688 6-axis IMU over SPI

<!-- source: https://github.com/xrobot-org/ICM42688 -->
<!-- section: embedded/drivers -->
<!-- about: LibXR/XRobot C++ driver for the ICM42688 IMU over SPI, with interrupt-driven sampling, PID heater control and a console command for gyro offset calibration. -->

C++ module from xrobot-org that reads a TDK ICM42688 IMU over SPI, publishes angular velocity and acceleration, heats the sensor to a set temperature and calibrates gyro zero offset. It is a sensor driver for the XRobot framework, not tied to one robot type, and does not compute attitude.

[Repository](https://github.com/xrobot-org/ICM42688) · C++ · license: Apache-2.0 · last change 2026-10-11

## What you need

- One TDK ICM42688 connected over SPI
- Chip-select GPIO (output, active low)
- INT1 data-ready GPIO, set up by the BSP as a falling-edge interrupt
- PWM output driving the IMU heating resistor
- LibXR (version not stated)
- A BSP that registers SPI, GPIOs, PWM, Database and RamFS with `XR_REGISTER`
- XRobot command-line tool `xrobot` to add the module

## Build and run

1. In the BSP, register the SPI bus, both GPIOs, the heater PWM, the Database and the RamFS with `XR_REGISTER`. Configure the INT1 pin as a falling-edge interrupt.
2. Add the module to the project with `xrobot instance add xrobot-org/ICM42688`.
3. In the generated YAML instance, set `cs`, `interrupt`, `spi`, `heater_pwm`, `database` and `ramfs` to the names your BSP registered.
4. Under `param`, set `data_rate`, `accl_range`, `gyro_range`, `target_temperature`, and `rotation` (quaternion w, x, y, z from sensor frame to application frame).
5. With the robot held still, run `icm42688 cali`. It waits 3 s, averages for 60 s, measures the residual for 60 s, then saves the offset.
6. Check the result with `icm42688 list_offset`, and print live data with `icm42688 show <time_ms> <interval_ms>` (interval limited to 2 to 1000 ms).
7. Subscribe to the topics `icm42688_gyro` (rad/s) and `icm42688_accl` (g). Both are `Eigen::Matrix<float, 3, 1>`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/xrobot-org/ICM42688/blob/master/README.md) | Bilingual Chinese and English: behavior, filter data, constructor, parameters, topics, example YAML |
| [`ICM42688.hpp`](https://github.com/xrobot-org/ICM42688/blob/master/ICM42688.hpp) | The only C++ source file listed; holds the driver |
| [`CMakeLists.txt`](https://github.com/xrobot-org/ICM42688/blob/master/CMakeLists.txt) | CMake build file for the module |
| [`.github/`](https://github.com/xrobot-org/ICM42688/tree/master/.github) | GitHub configuration; contents not listed |
| [`LICENSE`](https://github.com/xrobot-org/ICM42688/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- Defaults: 1 kHz output data rate, 16 g and 2000 dps ranges, 45 °C heater target, 512-byte sampling thread stack. Data rates from 12.5 Hz to 32 kHz are selectable.
- At 1 kHz the gyro UI filter has 195.8 Hz bandwidth (3 dB) and 2.7 ms group delay at DC; the gyro anti-alias filter is 213 Hz. The README takes these from the datasheet, not from tests. Account for the delay in gimbal control loops.
- The accelerometer anti-alias filter is turned off, so check for vibration aliasing on your robot.
- Acceleration is published in g, not m/s². Gyro data has the zero offset removed before the `rotation` quaternion is applied.
- Startup checks that `WHO_AM_I` is `0x47` and retries every 100 ms on failure. A wiring fault or a different chip therefore shows up as endless retries.
- Heater control is a PID loop every 10 ms on a 30 kHz PWM, duty limited to 0 to 1. Default gains are k 0.2, p 1.0, i 0.1, d 0; retune them for a different board or heater.
- The monitor warns on NaN or Inf data, and logs `ICM42688 Frequency Error` when the interrupt interval is more than 150 µs off the ideal period.
- The README names no tested board, gives no standalone build or flash steps, and reports no measured noise or drift. Using it outside LibXR would mean porting the hardware and storage interfaces.
- Apache-2.0 license. The README is already fully in English alongside the Chinese. Created 2025-04-01, last changed 2026-10-11.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
