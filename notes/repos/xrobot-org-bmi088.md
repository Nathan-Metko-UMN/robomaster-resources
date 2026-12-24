# XRobot BMI088: LibXR C++ driver for the Bosch BMI088 IMU over SPI

<!-- source: https://github.com/xrobot-org/BMI088 -->
<!-- section: embedded/drivers -->
<!-- about: LibXR C++ driver for the Bosch BMI088 IMU over SPI, with interrupt-timed sampling, PID heater control, stored gyro offset and shell commands for readout and calibration. -->

A C++ module from xrobot-org that reads a Bosch BMI088 6-axis IMU over SPI, publishes angular velocity and acceleration as LibXR Topics, heats the chip to a set temperature and calibrates gyro offset. It is a single driver, not robot firmware, and is not tied to one robot type.

[Repository](https://github.com/xrobot-org/BMI088) · C++ · XRobot · license: Apache-2.0 · last change 2026-12-13 · **[Code tour](../code-tours/xrobot-org-bmi088.md)**

## What you need

- Bosch BMI088 IMU connected over SPI
- Two output GPIOs for chip select (accelerometer and gyroscope, active low)
- One GPIO wired to gyroscope INT3 (falling-edge interrupt)
- One PWM output driving the IMU heating resistor
- LibXR (no version given)
- A board support package that registers the SPI, GPIOs, PWM, Database and RamFS with `XR_REGISTER`
- The `xrobot` command-line tool, to add the module to a project

## Build and run

1. In an XRobot project, run `xrobot instance add xrobot-org/BMI088` to write a module instance into the YAML configuration.
2. Set `accl_cs`, `gyro_cs`, `gyro_int`, `spi`, `heater_pwm`, `database` and `ramfs` to the names your board support package registers with `XR_REGISTER`.
3. Choose `gyro_freq`, `accl_freq`, `gyro_range` and `accl_range`. The README example uses `GYRO_1000HZ_BW116HZ`, `ACCL_800HZ`, `DEG_2000DPS` and `ACCL_24G`.
4. Set `rotation` to the quaternion {w, x, y, z} that maps the sensor frame to your application frame.
5. Set `pid_param` for the heater. The README example uses k 0.15, p 1.0, i 0.1, d 0, i_limit 0.3, out_limit 1.0.
6. With the firmware running, check live data with `bmi088 show <time_ms> <interval_ms>`.
7. Keep the board still and run `bmi088 cali`: 3 s wait, 120 s averaging, 60 s residual check, then the offset is saved.
8. Run `bmi088 list_offset` to confirm the stored offset, and subscribe to `bmi088_gyro` and `bmi088_accl` in your code.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/xrobot-org/BMI088/blob/master/README.md) | Behavior, constructor, parameters, Topics and a YAML example, in Chinese and English |
| [`BMI088.hpp`](https://github.com/xrobot-org/BMI088/blob/master/BMI088.hpp) | The driver; the only C++ file at the top level |
| [`CMakeLists.txt`](https://github.com/xrobot-org/BMI088/blob/master/CMakeLists.txt) | CMake build file for the module |
| [`LICENSE`](https://github.com/xrobot-org/BMI088/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- The heater does nothing by default: p, i and d are 0, so the PWM duty cycle stays 0. Set `pid_param` to reach the 45 °C default target. The heater PWM runs at 30 kHz and the control loop every 50 ms.
- Check units: gyro output is in rad/s with the zero offset removed, but acceleration is in g, not m/s². Both are rotated into the application frame.
- Defaults are gyro 2000 Hz with 532 Hz bandwidth at 2000 dps, and accelerometer 1600 Hz at 24 g. Each gyro interrupt triggers a read of both sensors.
- Both Topics carry the same microsecond timestamp, captured at the gyro data-ready interrupt. Consumers should take the sampling time from it.
- If initialization or the chip ID check fails, the driver logs an error and retries every 100 ms until it succeeds.
- Diagnostics: it logs `BMI088 wait timeout.` after 50 ms without an interrupt, warns on NaN or Inf data, and logs `BMI088 Frequency Error` when the interrupt interval is off by more than 0.3 ms.
- An all-zero raw reading does not update the output; the previous value is kept. Consumers may therefore see repeated old data.
- It publishes only angular velocity and acceleration. The README describes no attitude estimation, names no supported boards, gives no build or flash steps and reports no measured drift or noise.
- Apache-2.0 license. The README is already bilingual, so no translation is needed.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
