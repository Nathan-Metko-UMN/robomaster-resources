# LC307: XRobot/LibXR C++ driver module for the UPIXELS LC307 optical flow sensor

<!-- source: https://github.com/xrobot-org/LC307 -->
<!-- section: embedded/drivers -->
<!-- about: C++ LibXR/XRobot module that initializes a UPIXELS LC307 optical flow sensor over UART and publishes raw flow, distance and quality. -->

A single-header C++ module from xrobot-org that reads a UPIXELS LC307 optical flow sensor over UART and publishes flow, distance and quality on a LibXR topic. It can also initialize the sensor at boot. The README names no specific robot, team or season.

[Repository](https://github.com/xrobot-org/LC307) · C++ · license: Apache-2.0 · last change 2026-10-11

## What you need

- UPIXELS LC307 optical flow sensor
- One free UART, which the module sets to 19200 baud, 8N1
- LibXR (no version stated)
- A board support package that registers the UART and a RamFS object with `XR_REGISTER`
- The `xrobot` command-line tool, used to add the module instance

## Build and run

1. Connect the LC307 to a UART on your board. The README gives no pinout or supply voltage.
2. In the board support package, register that UART and a `LibXR::RamFS` with `XR_REGISTER`.
3. Run `xrobot instance add xrobot-org/LC307` to write a module instance into the YAML configuration.
4. In the instance, set `uart` and `ramfs` to your registered names. The example uses `usart2` and `ramfs`.
5. Keep or change the defaults: `topic_name` `lc307_flow`, `task_stack_depth` 2048 bytes, `configure_on_boot` true, `init_timeout_ms` 1500, `frame_timeout_ms` 200.
6. Subscribe to the `lc307_flow` topic, which carries `LC307::Sample`.
7. Run `bin/lc307 status` to print the initialization flag, valid and bad frame counts, and the last distance (m) and quality.

## Where things are

| Path | What is there |
|---|---|
| [`LC307.hpp`](https://github.com/xrobot-org/LC307/blob/master/LC307.hpp) | The only source file listed: the driver module |
| [`README.md`](https://github.com/xrobot-org/LC307/blob/master/README.md) | Chinese and English text: startup behavior, sample fields, constructor, topic, example configuration |
| [`CMakeLists.txt`](https://github.com/xrobot-org/LC307/blob/master/CMakeLists.txt) | CMake build file for the module |
| [`.github/`](https://github.com/xrobot-org/LC307/tree/master/.github) | GitHub configuration folder; contents not shown |
| [`LICENSE`](https://github.com/xrobot-org/LC307/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- Startup can block forever: a failed initialization is retried every 100 ms and the constructor returns only after success. With `configure_on_boot` true, a missing or dead sensor can therefore hang boot.
- With `configure_on_boot` false, receiving no frame still counts as successful initialization, so the initialization flag does not prove the sensor is connected. Check the valid frame counter.
- If no valid frame arrives within 1500 ms (default), the module sends the LC307 setup sequence and the BF3901 image sensor register table. Each packet must be acknowledged within 200 ms.
- Frames are 14 bytes, start with `0xFE`, and carry an XOR checksum of bytes 2 to 11 in byte 12 (counted from 0). Bad frames are counted and dropped; each valid frame is published once.
- Flow values are raw `int16_t` counts plus identical `float` copies. The module does not convert them to angle or velocity, and the README gives no scale factor or unit for flow or integration time.
- The sample has no listed timestamp or stale-data flag. After a `frame_timeout_ms` timeout the receive thread just waits again, so the subscriber should detect lost data itself.
- The README does not state supported microcontrollers, a LibXR version, build and flash commands, wiring, sensor range or test results.
- The index entry also mentions an ANOTC driver called ANOFlow. Neither the README nor the file list of this repository shows it; only the LC307 driver is here.
- The README is already bilingual, so its English sections can be used directly.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
