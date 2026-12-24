# AK8975: SPI magnetometer driver module for the LibXR/XRobot framework (xrobot-org)

<!-- source: https://github.com/xrobot-org/AK8975 -->
<!-- section: embedded/drivers -->
<!-- about: C++ LibXR/XRobot driver for the AK8975 3-axis magnetometer over SPI, with a 15 s hard-iron and per-axis scale calibration kept in RAM and output in raw counts. -->

A single-header C++ module that reads an AKM AK8975 3-axis magnetometer over SPI and publishes a calibrated, rotated magnetic field vector as a LibXR Topic. Published by xrobot-org. It is a sensor driver, not tied to one robot type.

[Repository](https://github.com/xrobot-org/AK8975) · C++ · license: Apache-2.0 · last change 2026-10-11

## What you need

- One AK8975 magnetometer connected over SPI
- LibXR (no version stated)
- A BSP that registers a `LibXR::SPI` handle and a `LibXR::RamFS` with `XR_REGISTER`
- The `xrobot` command-line tool, to add the module as in the README

## Build and run

1. In the BSP, prepare the SPI handle for the sensor and register it and the RamFS with `XR_REGISTER`.
2. Run `xrobot instance add xrobot-org/AK8975` to write a module instance into the YAML configuration.
3. In that instance, set `spi` and `ramfs` to the names registered by the BSP, for example `spi_ak8975` and `ramfs`.
4. Set `rotation` as a quaternion {w, x, y, z} from sensor frame to application frame. Defaults for the rest: `sample_period_ms` 20, `task_stack_depth` 1024 bytes, `data_topic_name` `ak8975_mag`.
5. Subscribe to the Topic `ak8975_mag`, type `Eigen::Matrix<float, 3, 1>`.
6. Check readings in the shell with `ak8975 show <time_ms> <interval_ms>`; the interval is limited to 10 to 1000 ms.
7. To calibrate, call `RequestMagCalibration()` from code and turn the sensor in all directions for 15 s.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/xrobot-org/AK8975/blob/master/README.md) | Purpose, constructor, Topic and YAML example, in both Chinese and English |
| [`AK8975.hpp`](https://github.com/xrobot-org/AK8975/blob/master/AK8975.hpp) | The driver; the only C++ source file listed |
| [`CMakeLists.txt`](https://github.com/xrobot-org/AK8975/blob/master/CMakeLists.txt) | CMake build file for the module |
| [`LICENSE`](https://github.com/xrobot-org/AK8975/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- Output is in raw sensor counts, not microtesla or gauss. Convert it yourself if you need physical units.
- Calibration is kept in RAM only, so it is lost at power-off. Offset and scale start at 0 and 1. The README describes no way to save or preload values.
- Calibration uses per-axis minimum and maximum: offset is the midpoint, scale is the average axis range divided by that axis range. This does not correct cross-axis soft-iron distortion.
- The documented shell command only prints usage or shows data. Calibration is described only as a C++ call, so your own code must trigger it.
- Raw axes are remapped to (-X, +Y, -Z) before calibration and rotation. Account for this when choosing the `rotation` quaternion.
- The constructor sets SPI to clock polarity high, second-edge sampling and prescaler DIV_4, then asserts that the `WIA` register reads `0x48`. A wiring fault or wrong chip should therefore trip the assert at startup.
- On a shared SPI bus, chip select and bus locking must be handled by the SPI handle from the BSP, not by this module.
- A high-priority thread, `ak8975_thread`, sleeps 20 ms between samples by default, so the rate is at most about 50 Hz. `OnMonitor()` logs a warning if the latest data contains NaN.
- The README names no tested board, gives no accuracy or heading results, and does not explain how to install LibXR or the `xrobot` tool or how to build and flash firmware. License is Apache-2.0.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
