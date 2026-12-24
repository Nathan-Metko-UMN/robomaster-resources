# ICM20948: XRobot SPI driver module for TDK ICM-20948 and ICM-20648 IMUs

<!-- source: https://github.com/xrobot-org/ICM20948 -->
<!-- section: embedded/drivers -->
<!-- about: LibXR/XRobot C++ module that reads the accelerometer, gyro and temperature of a TDK ICM-20948 or ICM-20648 over SPI, with a 60 s gyro offset calibration command. -->

A single-header C++ module by xrobot-org for the LibXR/XRobot framework. It reads acceleration, angular velocity and temperature from an ICM-20948 or ICM-20648 over SPI and publishes the two motion vectors as Topics. It is not tied to one robot type. The magnetometer is not covered.

[Repository](https://github.com/xrobot-org/ICM20948) · C++ · XRobot · license: Apache-2.0 · last change 2026-10-11

## What you need

- One TDK ICM-20948 or ICM-20648 wired over SPI
- One chip-select GPIO (output, active low)
- One GPIO for the data-ready interrupt (rising edge)
- LibXR, the only listed software dependency
- A BSP that registers the SPI, both GPIOs, a Database and a RamFS with `XR_REGISTER`

## Build and run

1. In the BSP, register the SPI bus, CS pin, INT pin, Database and RamFS with `XR_REGISTER`.
2. Add an instance to the XRobot project: `xrobot instance add xrobot-org/ICM20948`.
3. In the instance YAML, set `cs_pin`, `int_pin`, `spi`, `database` and `ramfs` to the registered names. The README example uses `IMU_CS`, `IMU_INT`, `spi1`, `database` and `ramfs`.
4. Under `param`, set `data_rate`, `accl_range`, `gyro_range`, the mounting `rotation` quaternion in {w, x, y, z} order, the Topic names and `task_stack_depth`.
5. After start-up, run `bin/icm20948 status` to see `WHO_AM_I`, the initialization state and the temperature. Expect `0xEA` for ICM-20948 or `0xE0` for ICM-20648.
6. Keep the device still and run `bin/icm20948 cali`. It waits 3 s, averages the gyro for 60 s and saves the zero offset to the Database.
7. Check the stored gyro offset with `bin/icm20948 list_offset`.
8. Subscribe to `icm20948_gyro` (rad/s) and `icm20948_accl` (m/s²). Both are `Eigen::Matrix<float, 3, 1>`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/xrobot-org/ICM20948/blob/master/README.md) | Chinese and English documentation: behavior, constructor, parameters, Topics, YAML example |
| [`ICM20948.hpp`](https://github.com/xrobot-org/ICM20948/blob/master/ICM20948.hpp) | The only C++ source file listed; contains the driver |
| [`CMakeLists.txt`](https://github.com/xrobot-org/ICM20948/blob/master/CMakeLists.txt) | CMake build file for the module |
| [`.github/`](https://github.com/xrobot-org/ICM20948/tree/master/.github) | GitHub configuration; contents not shown in the file list |
| [`LICENSE`](https://github.com/xrobot-org/ICM20948/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- The README already has full English text beside the Chinese, so no translation is needed.
- Defaults: 281 Hz data rate, 16 g accelerometer range, 2000 deg/s gyro range, identity rotation, 2048-byte thread stack.
- Named data rates include 1125, 281, 141, 70 and 35 Hz. The output rate is 1.125 kHz / (1 + divider) with the digital low-pass filter on.
- The module sets the SPI bus to mode 3 with prescaler `DIV_32`. Check this against your SPI clock and any other device on the same bus.
- If initialization fails, it logs an error with the `WHO_AM_I` value and retries every 100 ms until it succeeds, so a wiring fault shows up as repeated errors.
- Calibration corrects only the gyro zero offset, stored under the Database key `icm20948_gyro_data`. The README describes no accelerometer calibration, temperature compensation or attitude estimation.
- Temperature is shown only by the `status` command; it is not published as a Topic. A monitor function warns when data contains NaN or Inf.
- The README gives no build or flash steps, supported boards, LibXR version, wiring diagram or measured noise and drift results.
- Apache-2.0 license. Created 2026-04-30, last changed 2026-10-11, 0 stars when indexed.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
