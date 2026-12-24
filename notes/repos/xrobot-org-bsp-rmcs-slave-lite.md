# bsp-rmcs-slave-lite: LibXR/XRobot board support for the RMCS Slave Lite (HPM5361)

<!-- source: https://github.com/xrobot-org/bsp-rmcs-slave-lite -->
<!-- section: embedded/frameworks -->
<!-- about: Bare-metal LibXR/XRobot starting project for the HPM5361 RMCS Slave Lite board, with pin table and build presets; CAN, SPI and DBUS get only pin and clock setup. -->

Bare-metal C/C++ starting project from xrobot-org for the RMCS Slave Lite, a RISC-V controller board with 4 CAN ports, DBUS input and a BMI088 IMU. It boots, sets pins and clocks, and registers six GPIO objects. CAN, SPI, UART2 and DBUS have no LibXR objects yet, and no robot code is included.

[Repository](https://github.com/xrobot-org/bsp-rmcs-slave-lite) · C · license: Apache-2.0 · last change 2026-10-12

## What you need

- RMCS Slave Lite board (HPM5361IEG1, QFN48, 24 MHz crystal, 1 MB QSPI NOR flash)
- HPM SDK v1.13.0, kept outside the repository
- HPM RISC-V GCC toolchain
- CMake 3.23 or newer, and Ninja
- Python with `xrobot==1.0.0`
- LibXR (included as a git submodule)
- J-Link or an OpenOCD-supported JTAG probe
- Optional: Docker image `ghcr.io/xrobot-org/docker-image-hpm:main` with SDK and toolchain
- HPM Pinmux Tool (web or VS Code extension), only to change pins or clocks

## Build and run

1. Clone with submodules: `git clone --recursive https://github.com/xrobot-org/bsp-rmcs-slave-lite.git`
2. Get the SDK: `git clone --depth 1 --branch v1.13.0 https://github.com/hpmicro/hpm_sdk.git`
3. Set `HPM_SDK_BASE` to the SDK folder and `GNURISCV_TOOLCHAIN_PATH` to the toolchain folder. The Docker image already sets both.
4. In the repository, run `pip install xrobot==1.0.0`, then `xrobot setup` to fetch modules and generate `User/xrobot_main.hpp`.
5. Build: `cmake --preset release-flash-xip`, then `cmake --build --preset release-flash-xip`. Other presets: `debug-flash-xip`, `debug-ram`.
6. Connect a J-Link to the JTAG port: `JLinkExe -Device HPM5361xEGx -If JTAG -JTAGConf -1,-1 -Speed 4000 -AutoConnect 1`
7. In J-Link Commander, run `loadfile build/release-flash-xip/output/demo.elf`, then `r` and `g`.
8. Open the console on UART0 (PY00 TX, PY01 RX) at 115200 baud. Add your modules in `User/xrobot.yaml`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/xrobot-org/bsp-rmcs-slave-lite/blob/master/README.md) | Chinese and English text: pin table, build, flashing, JTAG option |
| `User/app_main.cpp` | Application entry: creates LibXR objects and registers hardware names |
| `User/xrobot.yaml` | XRobot configuration, empty except for `monitor_sleep_ms` |
| [`main.c`](https://github.com/xrobot-org/bsp-rmcs-slave-lite/blob/master/main.c) | Startup order: GPIO clock group, pins, then board and clock setup |
| `boards/rmcs_slave_lite/` | Board files: pinmux, clocks, `board.c`, OpenOCD file `rmcs_slave_lite.cfg` |
| `boards/rmcs_slave_lite/tool_config.hpmpc` | HPM Pinmux Tool project, the source for all pins and clocks |
| [`CMakeLists.txt`](https://github.com/xrobot-org/bsp-rmcs-slave-lite/blob/master/CMakeLists.txt) | HPM SDK application project with the `RMCS_KEEP_JTAG` option |
| [`CMakePresets.json`](https://github.com/xrobot-org/bsp-rmcs-slave-lite/blob/master/CMakePresets.json) | Three presets: debug and release from flash, debug from RAM |
| `cmake/LibXR.CMake` | LibXR integration and C++ compile options |
| `Modules/modules.yaml` | Modules used and the XRobot version |
| [`xrobot.lock`](https://github.com/xrobot-org/bsp-rmcs-slave-lite/blob/master/xrobot.lock) | Pinned commit for each module |
| `.github/workflows/build.yml` | CI builds of all presets, plus a daily build against LibXR `master` |

## Good to know

- Only GPIO has LibXR objects: `imu_cs_gyro`, `imu_cs_accel`, `imu_int_gyro`, `imu_int_accel`, `usb_sw`, `key`. You must add the software side of CAN, SPI (BMI088), DBUS, UART2 and USB yourself.
- PA04 to PA07 are shared between JTAG and CAN1, the WS2812 LED and the key. The default `RMCS_KEEP_JTAG=ON` keeps the debugger and leaves only CAN0, CAN2 and CAN3 configured.
- Configuring with `-DRMCS_KEEP_JTAG=OFF` enables CAN1, the WS2812 pin and the key, but disables JTAG once the firmware runs. The README gives no other flashing method for that case.
- The `key` object is always registered, but its pin is not configured while `RMCS_KEEP_JTAG` is `ON`, so modules should not use it then.
- The buzzer (PA10) and IMU heater (PA26) use GPTMR outputs. LibXR's PWM driver on this chip covers only PWM0 and PWM1, so neither has an object yet.
- The default firmware does nothing useful: no module is loaded and the main function sleeps 1000 ms in a loop. The board has no GPIO status LED to show that it is running.
- Change pins or clocks in the HPM Pinmux Tool and export the files again. A `tool_config.hpmpc` edited outside the tool can no longer be imported.
- Warnings are errors (`-Werror`) in the application and LibXR, and C++ exceptions and RTTI are off. With `debug-ram`, all code must fit in the 128 KB ILM.
- Apache-2.0 license. The board folder and `CMakeLists.txt` come from the HPM SDK and keep HPMicro's BSD-3-Clause notice. The README lists no hardware test results, schematics or board source.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
