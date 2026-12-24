# XRobot INA228: LibXR C++ driver module for the TI INA228 power monitor

<!-- source: https://github.com/xrobot-org/INA228 -->
<!-- section: embedded/drivers -->
<!-- about: LibXR C++ driver module for the TI INA228 that publishes voltage, current, power, energy, charge and die temperature over a Topic, with a validity flag. -->

A driver module by xrobot-org for the Texas Instruments INA228 power monitor chip over I2C. It samples voltage, current, power, energy, charge and die temperature and publishes them on a LibXR Topic. It is not tied to one robot type, and the README names no team or season.

[Repository](https://github.com/xrobot-org/INA228) · C++ · XRobot · license: Apache-2.0 · last change 2026-12-19

## What you need

- One INA228 chip connected over I2C
- External shunt resistor (default setting 5000 uOhm, i.e. 5 mOhm)
- LibXR library (no version given)
- A BSP that registers the I2C bus with `XR_REGISTER`
- The `xrobot` command-line tool to add the module instance

## Build and run

1. Register the I2C bus in your BSP with `XR_REGISTER` and note its name, for example `i2c1`.
2. Run `xrobot instance add xrobot-org/INA228` to write a module instance into the configuration.
3. In the instance `args`, set `i2c` to the registered bus name and `i2c_addr` to the 7-bit address (default 64, which is 0x40).
4. Set `shunt_resistor_uohm` to your resistor value in micro-ohms. Set `adcrange_div4: true` only if the shunt voltage stays within +/-40.96 mV; the default range is +/-163.84 mV.
5. Set `sample_interval_ms` (default 100) and lower `settings.monitor_sleep_ms` (default 1000) if you need more than about one sample per second.
6. Subscribe to the Topic `ina228_data` (type `INA228::Data`) or call `GetData()`, and check `valid` before using the values.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/xrobot-org/INA228/blob/master/README.md) | Chinese and English documentation: scaling, data fields, constructor parameters, Topic and a YAML example |
| [`INA228.hpp`](https://github.com/xrobot-org/INA228/blob/master/INA228.hpp) | The driver; the only C++ source file at the top level |
| [`CMakeLists.txt`](https://github.com/xrobot-org/INA228/blob/master/CMakeLists.txt) | CMake build file for the module |
| [`.github/`](https://github.com/xrobot-org/INA228/tree/master/.github) | GitHub configuration folder; contents not listed |
| [`LICENSE`](https://github.com/xrobot-org/INA228/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- With `auto_init: true` the constructor retries every 100 ms and blocks until the chip is configured, so a missing or miswired sensor can hang startup. Set it to `false` and call `ConfigureDevice()` yourself to avoid this.
- The default monitor loop period of 1000 ms limits the real sample rate, even though `sample_interval_ms` defaults to 100. This matters if you want the data for power limit control.
- With the default 5 mOhm shunt, one current step is 62.5 uA. It scales inversely with shunt resistance and drops to a quarter with `adcrange_div4`. One bus voltage step is 195.3125 uV.
- By calculation from the ADC range, a 5 mOhm shunt measures up to about 32.8 A by default, or about 8.2 A with `adcrange_div4`. Check the resistor's own power rating too.
- Bus voltage, shunt voltage and temperature convert continuously at 1052 us each with no averaging. The README describes no parameter for changing this.
- `valid` is false after a failed register read, a chip memory checksum error, no completed conversion, or an energy, charge or math overflow. Samples are still published, and unread fields keep old values.
- Energy and charge accumulate from the last reset. Call `ResetAccumulators()` to clear them, for example at the start of a match.
- The README gives no standalone build or flash steps, wiring diagram, supported main controller list or measured accuracy. It assumes an existing XRobot/LibXR project.
- Licensed under Apache-2.0. The repository was created 2026-03-04 and last changed 2026-12-19.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
