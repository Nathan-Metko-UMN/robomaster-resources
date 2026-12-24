# R9DS: XRobot/LibXR driver module for the RadioLink R9DS SBUS receiver

<!-- source: https://github.com/xrobot-org/R9DS -->
<!-- section: embedded/drivers -->
<!-- about: C++ LibXR/XRobot module that reads a RadioLink R9DS receiver over SBUS and publishes channels, signal-loss flags, stick values and flight modes. -->

C++ module from xrobot-org that decodes SBUS from a RadioLink R9DS receiver over UART. It publishes channel values in microseconds plus a converted stick and flight-mode state. It is a single-header driver for the XRobot framework, not tied to a specific robot. The README documents its behavior, topics and parameters.

[Repository](https://github.com/xrobot-org/R9DS) · C++ · license: Apache-2.0 · last change 2026-10-11

## What you need

- RadioLink R9DS receiver, SBUS output
- UART capable of 100000 baud, 8 data bits, even parity, 2 stop bits
- SBUS signal inversion, in hardware or in the UART driver
- LibXR library
- XRobot command line tool (`xrobot`), used to add the module
- BSP that registers the UART and a RamFS with `XR_REGISTER`

## Build and run

1. Connect the receiver's SBUS output to a UART, with the signal inverted by a circuit or by the UART driver.
2. In the BSP, register the UART and RamFS objects by name with `XR_REGISTER`.
3. Run `xrobot instance add xrobot-org/R9DS` to write a module instance into the configuration.
4. In the YAML entry, set `uart` (example: `usart1`) and `ramfs` (example: `ramfs`) to the registered names.
5. Adjust `signal_timeout_ms` (default 50), `task_stack_depth` (default 1024 bytes) and the two topic names if needed.
6. Subscribe to `r9ds_data` for 10 channels in microseconds and link status, or `rc_state` for roll, pitch, yaw, throttle and modes.
7. Check reception in the shell with `r9ds show <time_ms> <interval_ms>` or `r9ds show_rc <time_ms> <interval_ms>`; the interval is clamped to 10 to 1000 ms.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/xrobot-org/R9DS/blob/master/README.md) | Bilingual Chinese and English documentation: frame rules, conversions, shell command, constructor, topics, YAML example |
| [`R9DS.hpp`](https://github.com/xrobot-org/R9DS/blob/master/R9DS.hpp) | The driver; the only C++ source file in the top-level listing |
| [`CMakeLists.txt`](https://github.com/xrobot-org/R9DS/blob/master/CMakeLists.txt) | CMake build file for the module |
| [`.github/`](https://github.com/xrobot-org/R9DS/tree/master/.github) | GitHub configuration; contents not shown in the listing |
| [`LICENSE`](https://github.com/xrobot-org/R9DS/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- The README already has full English text beside the Chinese, so no translation is needed.
- The UART is read byte by byte in a HIGH priority thread. A gap over 2.5 ms restarts the 25-byte frame. Failure to set the UART format triggers an `ASSERT`.
- Failsafe comes from flag bit `0x08`. `no_signal` is set after 50 ms (default) without a good frame. If the UART is silent that long, channels are cleared, failsafe is set and the module publishes once.
- On failsafe or `no_signal`, `rc_state` channels 0 to 3 are forced to 0. The README does not say how `throttle` reads then, so check `R9DS.hpp` and test loss of signal before driving actuators.
- The state layout suits aircraft: channels 0, 1 and 3 are roll, pitch and yaw, channel 2 is throttle from 0 to 1, and modes are `ATT_STAB`, `LOC_HOLD` and `RETURN_HOME`. A ground robot should remap these or use `r9ds_data`.
- `flight_mode` uses channel 4, `flight_mode2` channel 5. Below -300: `ATT_STAB` / `MODE0`; below 200: `LOC_HOLD` / `MODE1`; otherwise `RETURN_HOME` / `MODE2`. `flight_mode2` is `MODE0` on `no_signal`.
- Only the first 10 channels are converted to microseconds, and `rc_state` carries 8. Scaling is `0.644 * (raw - 1024) + 1500`.
- The README names no tested boards or MCUs, no LibXR version and no measured results, and gives no build or flash steps beyond the `xrobot` command.
- Licensed under Apache-2.0. Created 2026-05-21, last changed 2026-10-11, 0 stars.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
