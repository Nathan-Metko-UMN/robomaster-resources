# Code tour: XRobot BMI088: LibXR driver for the Bosch BMI088 IMU with heater and gyro calibration

<!-- source: https://github.com/xrobot-org/BMI088 -->
<!-- section: embedded/drivers -->
<!-- about: Single-header C++ LibXR driver for the Bosch BMI088 IMU over SPI, with timestamped gyro and accelerometer Topics, PID heater control and shell-based gyro calibration. -->

A single-header C++ module that reads a Bosch BMI088 6-axis IMU over SPI, publishes angular velocity and acceleration as LibXR Topics, and controls the IMU heater. It names no specific board: you pass in LibXR hardware objects. It looks complete as a driver, but heater gains are 0 by default.

[Repository](https://github.com/xrobot-org/BMI088) · XRobot · license: Apache-2.0 · commit `e4e64d7` of 2026-10-04 · [README notes](../repos/xrobot-org-bmi088.md)

## How it runs

1. `BMI088.hpp`: the `BMI088` constructor stores `Param`, creates the two Topics, loads the gyro offset key `bmi088_gyro_data` (zeros if unset) and adds the `bmi088` shell command to RamFS.
2. `BMI088.hpp`: the constructor sets `gyro_int` as a falling-edge interrupt with no pull. Its callback saves a microsecond timestamp, computes `dt_gyro_` and posts the `new_data_` semaphore.
3. `BMI088.hpp`: `Init()` runs until it succeeds, with a 100 ms wait between tries. Per the README it soft-resets both sensors, checks chip IDs (`0x1E` accel, `0x0F` gyro), writes ranges and rates, and maps data-ready to INT3.
4. `BMI088.hpp`: the heater PWM is set to 30 kHz at duty 0 and enabled, then the sampling thread is created with `ThreadFunc`.
5. `BMI088.hpp`: per the README, thread `bmi088_thread` (REALTIME priority) waits up to 50 ms for the interrupt, then reads the gyro, then the accelerometer and temperature. A timeout logs `BMI088 wait timeout.`
6. `BMI088.hpp`: per the README, raw values are scaled, the gyro offset is subtracted, and both vectors are multiplied by `rotation`. An all-zero raw reading keeps the previous value.
7. `BMI088.hpp`: results go out on `bmi088_gyro` (rad/s) and `bmi088_accl` (g), both `Eigen::Matrix<float, 3, 1>` and both stamped with the time of the same gyro interrupt.
8. `BMI088.hpp`: per the README, a 50 ms LibXR timer task runs the heater PID toward `target_temperature` and clamps the PWM duty cycle to 0..1.
9. `BMI088.hpp`: per the README, `OnMonitor()` warns on NaN or Inf data and logs `BMI088 Frequency Error` when the gyro interrupt interval is more than 0.3 ms off the ideal period.
10. `BMI088.hpp`: `CommandFunc` serves `bmi088 show <time_ms> <interval_ms>`, `bmi088 list_offset` and `bmi088 cali`. Calibration waits 3 s, averages for 120 s, checks the residual for 60 s, then saves the offset.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/xrobot-org/BMI088/blob/e4e64d705f5b61685e629a91e123ad2febe75fc7/README.md) | Start here. Bilingual Chinese and English: behavior, shell commands, timestamp rule, constructor arguments, all `Param` options and Topics. |
| [`BMI088.hpp`](https://github.com/xrobot-org/BMI088/blob/e4e64d705f5b61685e629a91e123ad2febe75fc7/BMI088.hpp) | The whole driver in one header. The rows below list its parts in file order. |
| BMI088.hpp: manifest and #define block | XRobot module manifest (no module dependencies listed), LibXR includes, accelerometer and gyro register addresses, chip IDs and receive buffer lengths. |
| BMI088.hpp: GyroRange, AcclRange, GyroFreq, AcclFreq | Enums whose values are the sensor codes for range, output rate and bandwidth. |
| BMI088.hpp: Select, Deselect, WriteSingle, ReadSingle, Read | SPI access with manual chip select. `ReadSingle` skips the accelerometer dummy byte, and `WriteSingle` waits 1 ms after each write. |
| BMI088.hpp: Param and the BMI088 constructor | All settings with defaults, the gyro interrupt callback, the init retry loop and heater PWM setup. |
| BMI088.hpp: CommandFunc | Shell command handler: live readout, offset printout and gyro calibration. |
| BMI088.hpp: data members | State at the end of the class: calibration sums, timestamps, `rw_buffer_[20]`, Topics, PID, semaphores and the Database key. |
| [`CMakeLists.txt`](https://github.com/xrobot-org/BMI088/blob/e4e64d705f5b61685e629a91e123ad2febe75fc7/CMakeLists.txt) | Build file for the module. Its contents were not shown for this tour. |
| [`.github/workflows/build.yml`](https://github.com/xrobot-org/BMI088/blob/e4e64d705f5b61685e629a91e123ad2febe75fc7/.github/workflows/build.yml) | CI on push, pull request or manual start. Calls the shared `module-ci.yml@v1` workflow in `xrobot-org/XRobot`. |
| [`LICENSE`](https://github.com/xrobot-org/BMI088/blob/e4e64d705f5b61685e629a91e123ad2febe75fc7/LICENSE) | License text. The library index lists it as Apache-2.0. |

## To run it on your robot

- Wiring, in your own application code: pass the constructor your `accl_cs`, `gyro_cs`, `gyro_int`, `spi` and `heater_pwm` objects. Chip selects are active low, and `gyro_int` must be wired to the gyro INT3 pin.
- Storage and shell, in your application code: supply a `LibXR::Database` for the gyro offset and a `LibXR::RamFS` for the `bmi088` command. The constructor requires both.
- Custom `Param`: fill in every field, including both Topic names and `task_stack_depth` (default 2048 bytes). The defaults belong to the constructor's default argument, not to the struct, so omitted fields do not get them.
- Mounting: set `Param.rotation` to the quaternion `{w, x, y, z}` from sensor frame to application frame. The default is identity, so a rotated board gives wrong axes.
- Heater: set `Param.pid_param` gains and limits and `target_temperature` (default 45 °C) for your board. Defaults are `k = 1` with `p`, `i`, `d`, `i_limit` and `out_limit` all 0.
- Rates and ranges: defaults are gyro 2000 Hz, 532 Hz bandwidth, 2000 dps; accelerometer 1600 Hz, 24 g. Lower the rates if the SPI bus or CPU cannot keep up. Lower the ranges for finer resolution.
- Topic names: change `gyro_topic_name` and `accl_topic_name` in `Param` if your consumers expect names other than `bmi088_gyro` and `bmi088_accl`.
- Gyro offset: run `bmi088 cali` on each new board with the robot still. Until then the offset defaults to zero on all axes.

## Worth reusing

- BMI088 register map, chip IDs and rate and range enums in `BMI088.hpp`: plain C++ constants, usable without LibXR.
- SPI helpers `WriteSingle`, `ReadSingle` and `Read`: show chip-select handling and the accelerometer dummy byte. They depend on `LibXR::SPI`, `LibXR::GPIO` and `LibXR::Thread`.
- Interrupt timestamp pattern in the constructor: the callback stamps the sample and posts a semaphore to wake the thread. Depends on LibXR `GPIO`, `Timebase` and `Semaphore`.
- Calibration routine in `CommandFunc`: averages integer sums, then measures the residual on a second data set. Depends on LibXR `STDIO`, `RamFS` and `Database`.

## Watch out

- The heater does nothing by default: with `p`, `i` and `d` at 0 the duty cycle stays 0. No error is mentioned for this, so check the temperature with `bmi088 show`.
- The constructor blocks forever if the sensor never answers. `while (!Init())` retries every 100 ms with no limit, so a wiring fault can stop the rest of start-up.
- Acceleration is published in g, not m/s². Convert it if your attitude filter expects m/s².
- `bmi088 cali` takes just over 3 minutes and blocks its caller. The visible code saves the new offset whatever the residual is, so read the printed error and repeat if the robot moved.
- The command name `bmi088` and Database key `bmi088_gyro_data` are hard-coded. Two instances sharing one Database and RamFS would use the same names, even with different Topic names.
- Both sensors are read on the gyro interrupt. At default rates (gyro 2000 Hz, accelerometer 1600 Hz) some accelerometer messages will repeat a sample, stamped with the gyro interrupt time.
- An all-zero raw reading keeps the previous output, so a sensor fault can look like steady data. Watch the log as well as the Topics.
- About 12,000 characters in the middle of `BMI088.hpp` were not shown for this tour, including `Init()`, `ThreadFunc` and the heater task. Those steps rely on the README. Check there for any over-temperature cutoff.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
