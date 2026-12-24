# Code tour: RM-MotorBench: motor test bench firmware and PC app, NSE (Nantong University), 2026

<!-- source: https://github.com/wbz2006/RM-MotorBench -->
<!-- section: tools/debugging -->
<!-- about: Motor test bench: STM32 firmware for DJI A/C boards and Damiao MC02, a PC app and an ESP32-S3 Wi-Fi bridge to add, tune and spin CAN motors without reflashing. -->

STM32 FreeRTOS firmware for the DJI A board, DJI C board and Damiao MC02, plus a Node/Electron PC app and an ESP32-S3 Wi-Fi bridge. The PC adds, tunes and spins CAN motors without reflashing. The README says the MC02 port compiles but still needs testing on hardware.

[Repository](https://github.com/wbz2006/RM-MotorBench) · NSE (Nantong University) · 2026 · license: MIT · commit `9d4c52b` of 2026-11-08 · [README notes](../repos/wbz2006-rm-motorbench.md)

## How it runs

1. PC side: `motor_bench_host` (Node, WebSocket, serialport; `server.js`, `protocol.js`) serves the web UI and sends frames `0xA5 | type | len | body | crc8 | 0x5A`. Its source was not in the files read; this comes from the README.
2. A board link: `esp32s3_wifi_bridge/main/main.c` opens a Wi-Fi access point and TCP port 7000, checks a 4-byte handshake, then copies bytes both ways between TCP and UART1 at 115200 baud. C board and MC02 use USB CDC instead.
3. Start-up: `Core/Src/main.c` (`Src/main.c` on the C board) sets up peripherals and calls `RobotInit()` in `application/robot.c`, which runs `BSPInit()` and `MotorBenchAppInit()` with interrupts off.
4. `MotorBenchAppInit()` in `application/motor_bench_app/motor_bench_app.c` registers `BenchMotorFactory` and `BenchMotorDestroy`, then opens the host link. The motor list starts empty.
5. `motorbench-a/Core/Src/freertos.c` creates `motortask` (`MotorControlTask()`, then `osDelay(2)`, about 500 Hz) and `daemontask` (`DaemonTask()`, then `osDelay(10)`, about 100 Hz).
6. A `MB_FRAME_MOTOR_ADD` (0x08) frame carries motor kind, CAN bus, motor ID and feedback ID. The factory in `motor_bench_app.c` fills in default PID gains and creates the driver instance; the board replies with `MB_FRAME_MOTOR_ADD_ACK` (0x8A).
7. The PC binds the motor to one of 8 channels, enables it and sends a target. The API is in `modules/motor_bench/motor_bench.h`: `MotorBenchBind`, `MotorBenchSetEnable`, `MotorBenchSetRef`. Nonzero targets are refused until the channel is enabled.
8. Each cycle, `modules/motor/motor_task.c` calls `CANServiceTask()`, `DJIMotorControl()`, `DMMotorControl()`, `PowerControl()` and `LKMotorControl()`. PID math and speed ramps are in `modules/algorithm/controller.c`; frames leave through `bsp/can/bsp_can.c`.
9. `MotorBenchAppTask()` runs last in the same cycle and sends telemetry at about 50 Hz: target, speed, torque or current, angle and temperature (`MB_TelemetryItem_s`).
10. Link loss: `modules/daemon/daemon.c` counts down and calls a callback on timeout. A comment in `freertos.c` gives the host timeout as 150 ticks, 1.5 s; the README says all motors then stop.

## Read in this order

| File | What is there |
|---|---|
| [`motorbench-a/application/robot_def.h`](https://github.com/wbz2006/RM-MotorBench/blob/9d4c52b43199758a0cefe4c48dba888bbd68f015/motorbench-a/application/robot_def.h) | Build switches: host link (`MOTOR_BENCH_LINK_UART` or `MOTOR_BENCH_LINK_USB`) and UART baud rate |
| [`motorbench-a/Core/Src/freertos.c`](https://github.com/wbz2006/RM-MotorBench/blob/9d4c52b43199758a0cefe4c48dba888bbd68f015/motorbench-a/Core/Src/freertos.c) | Task creation and task rates |
| [`motorbench-a/application/motor_bench_app/motor_bench_app.c`](https://github.com/wbz2006/RM-MotorBench/blob/9d4c52b43199758a0cefe4c48dba888bbd68f015/motorbench-a/application/motor_bench_app/motor_bench_app.c) | Default PID tables, one config builder per motor family, motor factory and destroy functions, link start-up |
| [`motorbench-a/modules/motor_bench/motor_bench.h`](https://github.com/wbz2006/RM-MotorBench/blob/9d4c52b43199758a0cefe4c48dba888bbd68f015/motorbench-a/modules/motor_bench/motor_bench.h) | The full protocol: frame types, packed structs, result codes, limits, and the bench API. Read this before the PC code |
| [`motorbench-a/modules/motor_bench/motor_bench.c`](https://github.com/wbz2006/RM-MotorBench/blob/9d4c52b43199758a0cefe4c48dba888bbd68f015/motorbench-a/modules/motor_bench/motor_bench.c) | Implementation of the bench API declared in `motor_bench.h` (not read here) |
| [`motorbench-a/modules/motor/motor_task.c`](https://github.com/wbz2006/RM-MotorBench/blob/9d4c52b43199758a0cefe4c48dba888bbd68f015/motorbench-a/modules/motor/motor_task.c) | The control cycle: calls the DJI, Damiao and LK drivers. HT04 motors run in their own tasks, and the stepper call is commented out |
| [`motorbench-a/modules/motor/`](https://github.com/wbz2006/RM-MotorBench/tree/9d4c52b43199758a0cefe4c48dba888bbd68f015/motorbench-a/modules/motor) | One folder per driver: `DJImotor`, `DMmotor`, `HTmotor`, `LKmotor`, `servo_motor`, `step_motor`; shared types in `motor_def.h`; chassis power limiting in `power_control.c` |
| [`motorbench-a/modules/algorithm/controller.c`](https://github.com/wbz2006/RM-MotorBench/blob/9d4c52b43199758a0cefe4c48dba888bbd68f015/motorbench-a/modules/algorithm/controller.c) | PID with optional features, `SpeedRampApply`, `PIDCalculateWithIntegralHold` |
| [`motorbench-a/bsp/can/bsp_can.c`](https://github.com/wbz2006/RM-MotorBench/blob/9d4c52b43199758a0cefe4c48dba888bbd68f015/motorbench-a/bsp/can/bsp_can.c) | CAN instances, filter allocation and release, transmit timeout |
| [`motorbench-a/modules/daemon/daemon.c`](https://github.com/wbz2006/RM-MotorBench/blob/9d4c52b43199758a0cefe4c48dba888bbd68f015/motorbench-a/modules/daemon/daemon.c) | Software watchdogs for motors and the host link |
| [`esp32s3_wifi_bridge/main/main.c`](https://github.com/wbz2006/RM-MotorBench/blob/9d4c52b43199758a0cefe4c48dba888bbd68f015/esp32s3_wifi_bridge/main/main.c) | The whole Wi-Fi to UART bridge in one ESP-IDF file |
| [`motor_bench_host/`](https://github.com/wbz2006/RM-MotorBench/tree/9d4c52b43199758a0cefe4c48dba888bbd68f015/motor_bench_host) | PC app: Node server, web UI, protocol code, tests, Electron packaging, and a detailed user guide in its README |
| [`motorbench-c/`](https://github.com/wbz2006/RM-MotorBench/tree/9d4c52b43199758a0cefe4c48dba888bbd68f015/motorbench-c) | C board firmware: a separate copy of the A board project, USB CDC only, not kept in sync automatically |
| [`motorbench-mc02/`](https://github.com/wbz2006/RM-MotorBench/tree/9d4c52b43199758a0cefe4c48dba888bbd68f015/motorbench-mc02) | MC02 firmware for STM32H723 with FDCAN and USB CDC, not yet tested on hardware |
| [`docs/FIRMWARE_PARITY.md`](https://github.com/wbz2006/RM-MotorBench/blob/9d4c52b43199758a0cefe4c48dba888bbd68f015/docs/FIRMWARE_PARITY.md) | Feature and test status comparison of the three firmware projects (not read here) |
| [`tools/`](https://github.com/wbz2006/RM-MotorBench/tree/9d4c52b43199758a0cefe4c48dba888bbd68f015/tools) | Windows launcher and documentation image scripts |

## To run it on your robot

- Board: pick the matching project (`motorbench-a` STM32F427, `motorbench-c` STM32F407, `motorbench-mc02` STM32H723). The firmware images are not interchangeable.
- Host link on the A board: UART7 (PE7/PE8) to the ESP32-S3 by default. For a USB cable, swap the two `MOTOR_BENCH_LINK_*` defines in `motorbench-a/application/robot_def.h`.
- CAN pins: CAN1 is PD0/PD1 on both DJI boards. CAN2 is PB12/PB13 on the A board (`Core/Src/can.c`) and PB5/PB6 on the C board (`Src/can.c`).
- DJI motor IDs are entered in the app. Feedback ID is 0x200 + ID for M3508/M2006 and 0x204 + ID for GM6020, so GM6020 IDs 1 to 4 clash with M3508/M2006 IDs 5 to 8 on one bus.
- Damiao motors need both a transmit ID and a feedback ID that match the motor's own settings, entered in hex in the app (README example: TX 06, RX 302).
- Gains: start values are in `bench_dji_speed_pid`, `bench_dji_current_pid`, `bench_dji_angle_pid` and `BenchBuildDMConfig` in `motor_bench_app.c`. Speed Kp is 3 (M3508), 2 (M2006), 8 (GM6020), with Ki 0. Retune under your load.
- Ramps and limits are in `motor_bench.h`: `MB_SPEED_ACCEL_RPM` 30000 rpm/s, `MB_SPEED_ZERO_DECEL_RPM` 60000 rpm/s, `MB_SPEED_ACCEL_RAD` 100 rad/s^2, `MB_REF_LIMIT_POS` 12000.
- Wi-Fi bridge: SSID, password, port and UART pins (TX GPIO17, RX GPIO18) are defines at the top of `esp32s3_wifi_bridge/main/main.c`. Its baud rate must equal `MOTOR_BENCH_UART_BAUD_RATE`.

## Worth reusing

- `bsp/can/bsp_can.c`: CAN layer that can add and remove devices at run time, returns NULL on ID clashes and drops frames unsent for 10 ms. Needs STM32 HAL, `bsp_dwt` and `bsp_log`.
- `modules/algorithm/controller.c`: PID with integral limit, filters, invalid-number checks and a speed ramp. Needs `bsp_dwt` for timing and CMSIS `arm_math.h`.
- `esp32s3_wifi_bridge/main/main.c`: single-client TCP to UART bridge that forwards bytes unchanged after the handshake, usable for other serial links. Needs ESP-IDF.
- `modules/motor_bench/motor_bench.h`: a compact framed protocol with compile-time layout checks, a good pattern for any PC to STM32 link. CRC is in `modules/algorithm/crc8.c`.
- `modules/daemon/daemon.c`: small watchdog list with register and unregister functions. Needs FreeRTOS and a task that calls `DaemonTask()`.

## Watch out

- Stale comments: `motor_bench_app.h` and the top of `motor_bench_app.c` say changing motors means editing a table and reflashing. The code creates motors at run time. `usb_probe.h` says output goes to USART6, but `usb_probe.c` uses RTT.
- The motor list is lost at every power cycle; motors must be added again in the app.
- LK9025 and HT04 are not offered in the app yet. A code comment admits that removing an HT04 leaves its task running on freed memory. LK9025 gains are marked as never tested on hardware.
- `robot_def.h` on the C board offers a UART link, but its `MotorBenchAppInit()` always calls `MotorBenchInitUSB()`, so that switch does not change the link there.
- `USARTIsReady()` in `bsp_usart.c` uses bitwise OR where a comparison is needed, so it always reports busy. Fix it before reusing that file.
- The Wi-Fi name `RM-MotorBench-ESP32` and password `motorbench` are public and hard-coded. Change them if several benches or teams share a room, since this link can spin motors.
- MC02's 2-pin CAN connector has a different pin order from DJI boards; the README warns that a DJI cable swaps CAN H and L.
- The three firmware projects are separate copies, so a fix must be made three times. Settings already differ: CAN `AutoBusOff` is enabled on the A board and disabled on the C board.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
