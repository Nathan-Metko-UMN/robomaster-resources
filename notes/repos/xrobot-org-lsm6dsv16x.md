# LSM6DSV16X: XRobot / LibXR driver module for the ST 6-axis IMU over SPI

<!-- source: https://github.com/xrobot-org/LSM6DSV16X -->
<!-- section: embedded/drivers -->
<!-- about: C++ LibXR module that polls an ST LSM6DSV16X 6-axis IMU over SPI, publishes gyro (rad/s) and accelerometer (g) topics, and stores a gyro bias from a 13 s calibration. -->

Single-header C++ module from xrobot-org that reads an ST LSM6DSV16X IMU over SPI and publishes gyro and accelerometer topics inside the XRobot / LibXR framework. It is not tied to a robot type. It covers setup, sampling, console commands and gyro bias calibration.

[Repository](https://github.com/xrobot-org/LSM6DSV16X) · C++ · XRobot · license: Apache-2.0 · last change 2026-10-12

## What you need

- One ST LSM6DSV16X connected over SPI
- One GPIO for chip select, set by the module as push-pull output
- SPI configured by the board support package (BSP) to mode 0 (CPOL=0, CPHA=0)
- LibXR
- LibXR Database (stores the gyro bias) and RamFS (hosts the command)
- Eigen, unless `LIBXR_NO_EIGEN` is defined
- The `xrobot` command-line tool, to add the instance as the README shows

## Build and run

1. In the BSP, set the SPI bus to mode 0 and register the SPI, chip-select GPIO, Database and RamFS with `XR_REGISTER`.
2. Add the module to the project: `xrobot instance add xrobot-org/LSM6DSV16X`.
3. In the generated YAML instance, set `spi`, `cs`, `database` and `ramfs` to the names registered in the BSP (example: `spi1`, `lsm6dsv16x_cs`, `database`, `ramfs`).
4. Under `param`, set data rates, ranges, `poll_interval_ms`, topic names and `rotation`, the quaternion {w, x, y, z} from sensor frame to application frame.
5. After start, run `lsm6dsv16x whoami` to print the WHO_AM_I register and check communication.
6. Hold the sensor still and run `lsm6dsv16x cali`. It waits 3 s, averages the gyro for 10 s, then saves the bias.
7. Check with `lsm6dsv16x list_offset` (stored bias) and `lsm6dsv16x show <time_ms> <interval_ms>` (live data, interval 2 to 1000 ms).
8. Subscribe to `lsm6dsv16x_gyro` (rad/s) and `lsm6dsv16x_accl` (g), both `Eigen::Matrix<float, 3, 1>` by default.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/xrobot-org/LSM6DSV16X/blob/master/README.md) | Chinese and English text: behavior, commands, constructor, parameters, topics, YAML example |
| [`LSM6DSV16X.hpp`](https://github.com/xrobot-org/LSM6DSV16X/blob/master/LSM6DSV16X.hpp) | The driver; the only source file in the repository |
| [`CMakeLists.txt`](https://github.com/xrobot-org/LSM6DSV16X/blob/master/CMakeLists.txt) | CMake file of the module |
| [`LICENSE`](https://github.com/xrobot-org/LSM6DSV16X/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- Defaults: 120 Hz output data rate for both sensors, accelerometer range 8 g, gyro range 2000 deg/s, poll interval 2.0 ms, thread stack 1024 bytes.
- The default 2 ms poll is 500 reads per second, but the sensor updates at 120 Hz, so many reads should repeat old data. Raise `gyro_datarate` and `accel_datarate` if a control loop needs faster samples.
- Sampling is by polling in a REALTIME-priority thread, with the interval limited to 1 to 1000 ms. The README describes no data-ready interrupt or FIFO use.
- Register settings are checked by readback during initialization. On failure the constructor retries every 100 ms until it succeeds, so a missing or miswired sensor can block startup.
- A failed SPI read drops that frame and the next cycle tries again. Only the first failure in a run logs a warning, so consumers should check the age of the data. `OnMonitor()` also warns when the latest sample is not finite.
- Both topics carry the same timestamp in microseconds, taken when the frame read finishes, not when the sensor sampled.
- Only the gyro has bias calibration, stored under the key `lsm6dsv16x_gyro_bias`. The README mentions no accelerometer calibration, temperature compensation, heater control or attitude estimation.
- Units differ: topics use rad/s and g, while the `show` command prints mrad/s, mg and 0.01 deg C steps.
- The README gives no supported boards, LibXR version, full build or flash steps, or measured noise and drift. The README is already bilingual, so English readers can use it directly. License: Apache-2.0.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
