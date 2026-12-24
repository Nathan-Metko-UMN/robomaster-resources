# RM-MotorBench: motor test bench for DJI A/C boards and Damiao MC02 (NSE, 2026)

<!-- source: https://github.com/wbz2006/RM-MotorBench -->
<!-- section: tools/debugging -->
<!-- about: Motor test bench firmware and PC app for DJI A/C boards and Damiao MC02 that runs, tunes and plots DJI and Damiao motors without reflashing; the MC02 port is untested on hardware. -->

Bench firmware plus a Windows app or browser UI that spins and tunes common RoboMaster motors without reflashing when the motor changes. From NSE (Nantong University). A and C board firmware is provided; the MC02 port compiles but has not been verified on hardware.

[Repository](https://github.com/wbz2006/RM-MotorBench) · C · NSE (Nantong University) · 2026 · license: MIT · last change 2026-11-08 · **[Code tour](../code-tours/wbz2006-rm-motorbench.md)**

## What you need

- One board: DJI A board (STM32F427IIH6), DJI C board (STM32F407IGH6) or Damiao MC02 (STM32H723VGT6)
- Motors: DJI M3508, M2006, GM6020; Damiao DM4310, DM8009P
- 24 V supply through XT30; a power distribution board is advised for motors and ESCs
- A board: ESP32-S3 as Wi-Fi TCP bridge, wired to UART7 by default
- C board or MC02: USB cable to the board's Micro-USB port
- SWD debug probe (ST-Link or J-Link) for flashing
- VS Code with the STM32CubeIDE for Visual Studio Code extension (CMake, Ninja, ARM GCC)
- Windows x64 PC for the desktop app, version 1.3.0
- Node.js 22.12+ for the browser version only

## Build and run

1. Open the folder for your board in VS Code: `motorbench-a`, `motorbench-c` or `motorbench-mc02`. Install the STM32CubeIDE extension and its CMake, Ninja, ARM GCC and probe tools.
2. Connect power and SWD, pick the matching configuration in Run and Debug, and press F5 to build, flash and run. Firmware is not interchangeable between boards.
3. Command-line build, from the board folder: `cmake --preset Debug`, then `cmake --build --preset Debug --parallel`.
4. A board only: wire, power and flash the ESP32-S3 as described in `esp32s3_wifi_bridge/README.md`.
5. Start the PC side: run `MotorBench-1.3.0-Windows-x64.exe` from GitHub Releases, or in `motor_bench_host` run `npm install` and `npm start`, then open `http://127.0.0.1:3000`.
6. Connect. A board: join the `RM-MotorBench-ESP32` Wi-Fi network and connect to `192.168.4.1:7000`. C board or MC02: choose its USB serial port.
7. Click the plus button at top right and enter motor model, CAN bus and ESC ID. DJI motors use the ID set on the ESC (1 to 8); Damiao motors need separate hexadecimal TX and RX IDs.
8. In a channel card, select the motor, bind it, enable it and drag the slider to set speed. Press the space bar for an emergency stop.

## Where things are

| Path | What is there |
|---|---|
| [`motorbench-a/`](https://github.com/wbz2006/RM-MotorBench/tree/main/motorbench-a) | Main firmware project (A board), CubeMX plus CMake/Ninja; new development starts here |
| `motorbench-a/modules/motor_bench/motor_bench.h` | Protocol header with the full frame definitions |
| [`motorbench-c/`](https://github.com/wbz2006/RM-MotorBench/tree/main/motorbench-c) | C board firmware, a separate snapshot ported from the A board |
| [`motorbench-mc02/`](https://github.com/wbz2006/RM-MotorBench/tree/main/motorbench-mc02) | Damiao MC02 firmware for STM32H723 with FDCAN and USB CDC |
| [`motor_bench_host/`](https://github.com/wbz2006/RM-MotorBench/tree/main/motor_bench_host) | PC software: web UI, Node server, Electron packaging; its README is the detailed user guide |
| [`esp32s3_wifi_bridge/`](https://github.com/wbz2006/RM-MotorBench/tree/main/esp32s3_wifi_bridge) | ESP32-S3 Wi-Fi to UART bridge firmware, with wiring and build instructions |
| `docs/FIRMWARE_PARITY.md` | Feature and verification comparison of the three firmware projects |
| [`tools/`](https://github.com/wbz2006/RM-MotorBench/tree/main/tools) | Windows launcher and documentation image scripts |
| [`LICENSE`](https://github.com/wbz2006/RM-MotorBench/blob/main/LICENSE) | MIT license of the underlying framework |

## Good to know

- Speed, position and current loops can be switched while running, and PID gains are written from the UI. The default gains are only a starting point and need tuning for each motor and load.
- Test tools include live plots, sine and step speed output, a fire-rate to feeder-speed calculator, feeder anti-jam, and single or double shot feeder position tests.
- Safety: all motors stop about 1.5 s after the heartbeat is lost, and closing the page or service also sends a stop. Motors give no output until enabled.
- CAN feedback IDs overlap: GM6020 IDs 1 to 4 conflict with M3508/M2006 IDs 5 to 8 on the same bus. The UI lists conflicts; change the ID or use the other CAN bus.
- The MC02 2-pin CAN connector has a different pin order from the DJI A and C boards. A cable made for a DJI board swaps CAN H and L, so check the board markings.
- The motor list is lost at power-off and must be entered again in the UI.
- LK9025 and HT04 have low-level drivers but are not selectable in the UI until they are verified on hardware.
- The C board firmware is an independent snapshot, so changes to the A board project do not reach it automatically.
- The firmware is modified from the YueLu `basic_framework`, whose MIT license is in `LICENSE`. Third-party libraries keep their own license files. The README gives no measured motor test results.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
