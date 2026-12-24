# QMI8658: LibXR SPI driver module for the QST 6-axis IMU with heater control (xrobot-org)

<!-- source: https://github.com/xrobot-org/QMI8658 -->
<!-- section: embedded/drivers -->
<!-- about: C++ LibXR driver for the QST QMI8658 6-axis IMU over SPI, with interrupt-driven reads, gyro offset calibration and optional PID heater control. -->

A single-header C++ module from xrobot-org that reads the QST QMI8658 accelerometer and gyroscope over SPI, publishes rotated data as LibXR topics, stores a gyro offset, and can hold chip temperature with a PWM heater. It is a sensor driver, not tied to one robot type, and needs the LibXR framework.

[Repository](https://github.com/xrobot-org/QMI8658) · C++ · license: Apache-2.0 · last change 2026-10-11

## What you need

- QST QMI8658 IMU connected over SPI
- GPIO with rising-edge interrupt, wired to the INT2 pin
- Output GPIO for SPI chip select
- PWM output driving a heater resistor (module sets it to 30 kHz)
- LibXR (no version given)
- LibXR Database for the stored gyro offset
- LibXR RamFS for the terminal command
- `xrobot` command-line tool, used to add the module instance

## Build and run

1. In the BSP, configure the INT2 GPIO as a rising-edge interrupt and register the GPIOs, SPI, PWM, database and RamFS with `XR_REGISTER`.
2. Run `xrobot instance add xrobot-org/QMI8658` to write a module instance into the YAML configuration.
3. Set `int_pin2`, `cs_pin`, `spi`, `pwm`, `database` and `ramfs` to the names registered by your BSP (README example: `qmi8658_int2`, `qmi8658_cs`, `spi1`, `imu_heat_pwm`).
4. Set `rotation` as a `{w, x, y, z}` quaternion from sensor frame to application frame, then choose ranges, output rate and filters.
5. To use the heater, set the `pid_param` gains and `target_temperature` (default 45 °C).
6. Check live data with `qmi8658 show <time_ms> <interval_ms>`; the interval is clamped to 2 to 1000 ms.
7. Keep the device still and run `qmi8658 cali`. It clears the old offset, waits 3 s, averages for 60 s, measures residual error for 60 s, then saves to database key `qmi8658_gyro_offset`.
8. Run `qmi8658 list_offset` to print the current offset in rad/s.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/xrobot-org/QMI8658/blob/master/README.md) | Bilingual Chinese and English documentation: behavior, calibration, parameters, topics and a YAML example |
| [`QMI8658.hpp`](https://github.com/xrobot-org/QMI8658/blob/master/QMI8658.hpp) | The only C++ file at the top level; holds the driver module |
| [`CMakeLists.txt`](https://github.com/xrobot-org/QMI8658/blob/master/CMakeLists.txt) | CMake file for the module |
| [`.github/`](https://github.com/xrobot-org/QMI8658/tree/master/.github) | GitHub configuration; contents not listed |
| [`LICENSE`](https://github.com/xrobot-org/QMI8658/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- The README already has a full English version of its text, so no translation is needed to use the module.
- The heater is off by default because `p`, `i` and `d` are 0. `out_limit` and `i_limit` also default to 0, and the README gives no tuned gains. Final PWM duty is clamped to 0 to 1.
- Each INT2 pulse starts a 14-byte SPI burst read of temperature, acceleration and angular rate. Parsing, offset removal, rotation, publishing and heater PID all run in the SPI completion callback.
- Defaults: 896.8 Hz output rate, 2048 deg/s gyro range, 16 g accelerometer range, low-pass filters disabled. Both sensors share one output rate, selectable from 28.025 Hz to 7174.4 Hz.
- Topics `qmi8658_accl` (in g) and `qmi8658_gyro` (in rad/s) carry `Eigen::Matrix<float, 3, 1>`. Convert acceleration if your code expects m/s^2. No temperature topic is listed; `qmi8658 show` prints it.
- At startup the module retries every 100 ms until `WHO_AM_I` reads `0x05`. The README mentions no timeout, so check wiring first if startup stalls.
- It publishes acceleration and offset-corrected angular rate only; the README describes no attitude estimation. You need a separate filter for roll, pitch and yaw.
- Not stated: supported main controllers, LibXR version, standalone build or flash steps, and measured noise, drift or temperature stability.
- Licensed under Apache-2.0. The repository was created 2025-10-31 and last changed 2026-10-11.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
