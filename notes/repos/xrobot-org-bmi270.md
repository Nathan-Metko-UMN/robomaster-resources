# BMI270: XRobot/LibXR C++ driver module for the Bosch BMI270 IMU with heater control

<!-- source: https://github.com/xrobot-org/BMI270 -->
<!-- section: embedded/drivers -->
<!-- about: LibXR C++ driver module for the Bosch BMI270 IMU over SPI, with interrupt-driven sampling, PID heater control and stored gyroscope calibration. -->

C++ module from xrobot-org that reads a Bosch BMI270 6-axis IMU over SPI, publishes angular velocity and acceleration, and holds the sensor at a set temperature with a PID-driven heater. It is a component for firmware built on LibXR, not tied to one robot type. The README documents all parameters.

[Repository](https://github.com/xrobot-org/BMI270) · C++ · XRobot · license: Apache-2.0 · last change 2026-12-09

## What you need

- Bosch BMI270 IMU wired over SPI
- Chip-select GPIO (output, active low)
- Interrupt GPIO connected to the BMI270 INT1 pin
- One PWM output driving the IMU heating element
- LibXR framework (version not stated)
- BSP that registers the SPI, GPIOs, PWM, Database and RamFS with `XR_REGISTER`
- `xrobot` command-line tool for adding the module to a project

## Build and run

1. In the BSP, register the SPI bus, chip-select GPIO, INT1 GPIO, heater PWM, Database and RamFS with `XR_REGISTER`.
2. Run `xrobot instance add xrobot-org/BMI270` to write a module instance into the YAML configuration.
3. Set the instance arguments `cs`, `int1`, `spi`, `pwm`, `database` and `ramfs` to the names your BSP registered.
4. Adjust `param` as needed: data rates, ranges, filter bandwidths, `rotation` quaternion `{w, x, y, z}`, heater `pid_param`, topic names, `target_temperature`.
5. Check live data with `bmi270 show <time_ms> <interval_ms>`; the print interval is limited to 2 to 1000 ms.
6. Keep the device still and run `bmi270 cali`: 3 s wait, 60 s averaging, 60 s residual check, then the offset is saved.
7. Run `bmi270 list_offset` to print the current gyroscope zero offset.
8. Subscribe to `bmi270_gyro` (rad/s) and `bmi270_accl` (g), both `Eigen::Matrix<float, 3, 1>`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/xrobot-org/BMI270/blob/master/README.md) | Bilingual Chinese and English documentation: behavior, constructor, parameters, topics, YAML example |
| [`BMI270.hpp`](https://github.com/xrobot-org/BMI270/blob/master/BMI270.hpp) | C++ header of the module |
| [`BMI270.cpp`](https://github.com/xrobot-org/BMI270/blob/master/BMI270.cpp) | C++ source; also holds `BMI270_CONFIG_FILE`, the Bosch sensor configuration data |
| [`CMakeLists.txt`](https://github.com/xrobot-org/BMI270/blob/master/CMakeLists.txt) | CMake file for the module |
| [`NOTICE`](https://github.com/xrobot-org/BMI270/blob/master/NOTICE) | License details for the Bosch configuration file |
| [`LICENSE`](https://github.com/xrobot-org/BMI270/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- Defaults: gyroscope and accelerometer at 800 Hz, ranges 2000 dps and 8 g, heater target 45 °C, sampling thread stack 512 bytes. Maximum data rates are 3200 Hz (gyroscope) and 1600 Hz (accelerometer).
- If any initialization step fails, the module soft-resets the sensor and retries until it succeeds. A missing or miswired sensor could therefore block startup in the constructor.
- Sampling waits on the INT1 data-ready interrupt; after 100 ms without one, it checks a status register and still reads if gyroscope data is ready. `OnMonitor()` logs `BMI270: bad data` for non-finite values, and any interval over 150 us off the ideal period.
- Each register write is read back and tried up to 10 times. `BMI270: write verify failed` in the log means the values never matched, and that initialization step counts as failed.
- The heater loop runs every 1 ms with 30 kHz PWM, duty limited to 0 to 1. Default gains are k 0.2, p 1.0, i 0.1, d 0; check them on your own board, since no thermal test results are given.
- The gyroscope offset is stored in the LibXR Database under `bmi270_gyro_bias`. The calibration command covers only the gyroscope; no accelerometer calibration is described.
- The module publishes angular velocity and acceleration only. The README describes no attitude estimation, so orientation must be computed elsewhere.
- The README gives no build or flash steps, tested boards, LibXR version, wiring diagram or noise and drift measurements.
- The repository is Apache-2.0. The Bosch configuration data in `BMI270.cpp` is BSD-3-Clause; see `NOTICE`.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
