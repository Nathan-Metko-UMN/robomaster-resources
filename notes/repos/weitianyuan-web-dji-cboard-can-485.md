# DJI_CBoard_CAN_485: four-wheel omni chassis and ammo feed firmware with RS485 control

<!-- source: https://github.com/WeitianYuan-web/DJI_CBoard_CAN_485 -->
<!-- section: embedded/chassis-control -->
<!-- about: STM32F407 firmware for a four-wheel omni chassis (M3508, C620) and ammo feed motor, with RS485 velocity commands, odometry feedback and a Python test script. -->

STM32F407 firmware that drives a four-wheel omni chassis and an ammo feed motor from velocity commands sent over RS485. It returns odometry and measured speeds. The README calls it v1.2.0. Team, season and robot type are not stated; no gimbal, friction wheel or referee system code is described.

[Repository](https://github.com/WeitianYuan-web/DJI_CBoard_CAN_485) · C · license: not stated · last change 2026-03-20

## What you need

- STM32F407IGH6 board (the repository name points to the DJI Type C board)
- 4 M3508 motors with C620 ESCs, IDs 1 to 4, on CAN1
- Ammo feed motor on CAN2 (model not stated)
- RS485 module, 115200 bps
- Debug probe: J-Link, ST-Link or MicroLink
- CLion, CMake and arm-none-eabi-gcc (versions not stated)
- Python with pyserial for the test script

## Build and run

1. Connect the chassis ESCs to CAN1 (PD1 TX, PD0 RX) and the feed motor to CAN2 (PB6 TX, PB5 RX). These are logic pins: use the board's CAN ports or a CAN transceiver (general knowledge). Check the termination resistors.
2. Wire RS485: PA9 is TX, PB7 is RX, PB13 is the driver enable (DE) line.
3. Set robot radius, wheel radius, gear ratio and speed limits in `Core/Inc/main.h`. Set the wheel PID gains in the `PID_Init` call in `Core/Src/main.c`.
4. Open the project in CLion so it creates the CMake build folder, then run `cmake --build cmake-build-debug --target DJI_CBoard_CAN_485.elf`.
5. Flash `cmake-build-debug/DJI_CBoard_CAN_485.hex` with your own flashing tool.
6. For debug text, open J-Link RTT Viewer with device STM32F407IG, or in MicroLink run `RTTView.start(0x20000000, 131072, 0)`.
7. Run `pip install pyserial`, then `python test_control.py COM3 -t` for the automatic motion test. Replace `COM3` with your port.
8. For manual control run `python test_control.py COM3 -i` and type `vx vy vw feed_rpm`, for example `0.5 0 0 0` to drive forward at 0.5 m/s. Type `s` to stop.

## Where things are

| Path | What is there |
|---|---|
| `Core/Src/main.c` | Main program: control logic and PID setup |
| `Core/Inc/main.h` | Robot dimensions, gear ratio, speed and acceleration limits |
| [`test_control.py`](https://github.com/WeitianYuan-web/DJI_CBoard_CAN_485/blob/main/test_control.py) | PC test script with automatic (`-t`) and interactive (`-i`) modes |
| [`DJI_CBoard_CAN_485.ioc`](https://github.com/WeitianYuan-web/DJI_CBoard_CAN_485/blob/main/DJI_CBoard_CAN_485.ioc) | STM32CubeMX pin and peripheral configuration |
| [`CMakeLists.txt`](https://github.com/WeitianYuan-web/DJI_CBoard_CAN_485/blob/main/CMakeLists.txt) | Build configuration |
| [`SeggerRTT/`](https://github.com/WeitianYuan-web/DJI_CBoard_CAN_485/tree/main/SeggerRTT) | SEGGER RTT debug output, with a print function that supports floats |
| [`component/`](https://github.com/WeitianYuan-web/DJI_CBoard_CAN_485/tree/main/component) | Not described in the README |
| [`esp32/`](https://github.com/WeitianYuan-web/DJI_CBoard_CAN_485/tree/main/esp32) | Not described; the README says the firmware was ported from an ESP32 version |
| [`stm32f4discovery.cfg`](https://github.com/WeitianYuan-web/DJI_CBoard_CAN_485/blob/main/stm32f4discovery.cfg) | Board configuration file, probably for OpenOCD; not mentioned in the README |

## Good to know

- Command frame, 17 bytes: header 0xAA, then four floats: vx (m/s), vy (m/s), vw (rad/s), feed speed (RPM). No checksum or end byte is listed, and byte order is not stated.
- Feedback frame, 30 bytes: header 0x55, seven floats (x, y, theta, measured vx, vy, vw, feed RPM), end byte 0xAA.
- The robot stops if no command arrives for 500 ms, so the sender must repeat commands. Speed control runs at 50 Hz (20 ms).
- Default limits: 4.0 m/s and 3.14 rad/s, with accelerations of 6.0 m/s^2 and 6.0 rad/s^2. Default wheel PID: Kp 0.5, Ki 0.1, Kd 0, output limit 10000.
- Default geometry: 0.3 m from robot center to wheel, 0.0635 m wheel radius. Change both for another robot. If it drives the wrong way, check wheel mounting and the signs in the kinematics.
- Check `GEAR_RATIO`: the default is 36, but the stock M3508 gearbox is about 19:1 (general knowledge, not from the README). A wrong value makes speed and odometry wrong.
- The README gives -3200 RPM on the feed motor as 8 projectiles per second. This depends on the author's feeder, which is not described.
- The README points to a separate motor control guide and an RTT debugging guide, but neither is in the top-level file list. The kinematics and PID tuning notes may be missing.
- No license is stated. The README only says it keeps the license of the ESP32 version, without naming it. Ask the author before reusing code.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
