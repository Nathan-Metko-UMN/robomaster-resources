# DengFOC ESP32 Motor Control: M2006 and M3508 over UART with web pages and PID tuning data

<!-- source: https://github.com/Batmancris/dengfoc-esp32-motor-control -->
<!-- section: electrical/motor-drivers -->
<!-- about: ESP32-S3 PlatformIO firmware that runs four M2006 and two M3508 motors through DengFOC drivers over UART, with Wi-Fi control pages and six-axis PID tuning data. -->

PlatformIO firmware for three ESP32-S3 boards that drive four M2006 and two M3508 motors through DengFOC drivers over UART. Each board serves a Wi-Fi page for speed and position control, status and faults. Also has USB debug scripts, driver source and tuning data. A motor bench project, not robot code. Team not stated.

[Repository](https://github.com/Batmancris/dengfoc-esp32-motor-control) · Python · license: not stated · last change 2026-12-23

## What you need

- 3 ESP32-S3 boards for the full six-motor setup (one project folder is named N16R8)
- 4 M2006 motors on two dual-channel driver boards
- 2 M3508 motors: one on a single-channel driver board, one on axis1 of a dual-channel board
- DengFOC motor drivers with UART set to 115200 8N1
- PlatformIO
- PowerShell for the README's copy commands
- A separate emergency stop

## Build and run

1. Pick a project: `deng/esp32_s3_n16r8` (four M2006), `deng/esp32_s3_m3508_single` (M3508, single-channel board) or `deng/esp32_s3_n16r8_slave` (M3508, dual-channel board).
2. Wire driver TX to ESP32 RX, driver RX to ESP32 TX, and join grounds. RX/TX pins: M2006 board A GPIO16/15, board B GPIO17/18; single-channel M3508 GPIO18/17; dual-channel M3508 GPIO17/18.
3. In the project folder, copy `include/wifi_config.example.h` to `include/wifi_config.h` if it does not exist, and set a hotspot password of 8 to 63 bytes. An empty password fails the build.
4. Check the current limit against your motor and load. For the single-channel M3508 project it is `MOTOR_CURRENT_LIMIT_A` in `src/main.cpp`.
5. Build with `pio run`.
6. Confirm wiring, current limit, driver board type and serial port, then flash the chosen ESP32 with the PlatformIO Upload function.
7. Run `pio device monitor`, join the board's hotspot and open the gateway address shown in the log.
8. Check online state, calibration state and errors on the page before commanding motion.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Batmancris/dengfoc-esp32-motor-control/blob/main/README.md) | Wiring table, build steps and safety notes |
| `deng/README.md` | Guide to controllers and tools, plus sources and licenses of the driver code and external resources |
| `deng/esp32_s3_n16r8/` | Controller for four M2006 on two dual-channel boards |
| `deng/esp32_s3_m3508_single/` | Controller for one M3508 on a single-channel board |
| `deng/esp32_s3_m3508_single/src/main.cpp` | Main source; holds MOTOR_CURRENT_LIMIT_A |
| `deng/esp32_s3_n16r8_slave/` | Controller for one M3508 on axis1 of a dual-channel board |
| `deng/wabc_gateway/` | Multi-board wireless example: one ESP32-S3 gateway with web page and ESP-NOW bridge to three controllers |
| `experiments/README.md` | Tuning data and plots |
| `experiments/data/six_motor_selected_parameters.csv` | Parameter table for the six axes |

## Good to know

- Current limit risk: the single-channel M3508 project tries to set the runtime limit to 10 A when the driver is idle and checks it before closed loop. The earlier tuning tests used 3 A.
- The web stop button depends on Wi-Fi and the serial link, so it is not an emergency stop. The README tells users to fit a separate one and to use the hotspot only in a trusted test area.
- The two M3508 projects use opposite RX and TX pins. Check the wiring again when moving between them.
- Position is in motor rotor turns and speed in rotor turns per second. Convert with your reduction ratio to get gearbox output values.
- The three main controllers have no synchronization between boards. The separate `deng/wabc_gateway/` example links three controllers by ESP-NOW: one M3508, two M2006 on single-channel boards, and one M3508 on a dual-axis board.
- To change the UART rate, change both the driver setting and `UART_BAUD` in the project. `monitor_speed` in PlatformIO only affects USB debugging.
- The tests cover speed-loop PI and position-loop P sweeps, peak current and repeat runs on four driver boards. Load, sampling and repeat count may differ between motors, so compare results with care.
- The README text gives no tuned gains or error figures; look in `experiments/`. It also does not mention CAN or the referee system.
- GitHub states no license for the repository. License notes for firmware and third-party parts are in `deng/README.md`. Mechanical models, duplicate manuals, teaching videos and original device records are not published.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
