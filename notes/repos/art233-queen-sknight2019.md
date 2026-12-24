# Queen's Knight 2019: infantry firmware for the RoboMaster Type A board

<!-- source: https://github.com/Art233/Queen-sKnight2019 -->
<!-- section: embedded/robot-code -->
<!-- about: 2019 STM32F427 FreeRTOS firmware for a mecanum infantry on the Type A board, with gimbal auto-calibration, buzzer fault codes and USB control from a PC. -->

STM32F427 firmware for a mecanum infantry with a two-axis gimbal and shooter, run by operator remote or fully by an onboard computer over USB. The README describes a complete control stack, but its opening notes still list open questions. The team is not stated.

[Repository](https://github.com/Art233/Queen-sKnight2019) · C · 2019 · license: see repository · last change 2020-09-10

## What you need

- RoboMaster development board Type A (STM32F427IIHx, configured for 180 MHz)
- Mecanum chassis with wheels mounted in an X pattern
- Two-axis gimbal with RM motors, feeder wheel motor and Snail friction wheel motors
- Single-axis gyroscope module on CAN
- Remote control receiver (DBUS)
- MDK-ARM V5 (Keil)
- STM32Cube FW_F4 V1.21.0
- FreeRTOS 9.0.0 with CMSIS-RTOS 1.02
- Onboard computer with USB virtual serial port, for automatic mode only

## Build and run

1. Open the Keil project in `MDK-ARM/` with MDK-ARM V5. `CMakeLists.txt` and `ARMCC.cmake` are also present, but the README does not explain a CMake build.
2. Set the board role with the jumper cap on the 4-pin serial header: short R and G for the chassis board, leave them open for the gimbal board. The same firmware reads this pin at startup.
3. Wire the boards using the interface pictures in the README. The UWB module, single-axis gyroscope and CAN2 communication ports share one CAN bus, so their order does not matter.
4. Before power-on, check that no projectile has passed the trigger switch into the friction wheels. To remove one, hold one friction wheel and turn the other by hand.
5. Put the chassis on level ground for gimbal calibration. It starts on first flash or when the parameter area is empty, and also by the white board button or a command from the PC.
6. Manual mode: right switch up makes the chassis follow the gimbal; right switch middle makes the gimbal follow the chassis. Left switch up toggles the friction wheels; left switch down fires single or continuous shots.
7. Automatic mode: right switch down. The PC then controls chassis, gimbal and shooter. Left switch up turns friction wheels on, middle turns them off, down allows single shots only.

## Where things are

| Path | What is there |
|---|---|
| `doc/en/readme.md` | English readme; start here |
| `doc/en/protocol.md` | English description of the protocol between board and PC |
| `doc/ch/protocol.md` | Chinese version of the protocol document |
| [`application/`](https://github.com/Art233/Queen-sKnight2019/tree/master/application) | Top-level robot logic, including mode switching |
| [`components/`](https://github.com/Art233/Queen-sKnight2019/tree/master/components) | Likely the reusable device, controller, algorithm and module code; contents not listed |
| [`bsp/`](https://github.com/Art233/Queen-sKnight2019/tree/master/bsp) | Board support code |
| [`MDK-ARM/`](https://github.com/Art233/Queen-sKnight2019/tree/master/MDK-ARM) | Keil project |
| [`CMakeLists.txt`](https://github.com/Art233/Queen-sKnight2019/blob/master/CMakeLists.txt) | CMake build file, used with `ARMCC.cmake` |
| [`convert_to_cmake.py`](https://github.com/Art233/Queen-sKnight2019/blob/master/convert_to_cmake.py) | Script that, by its name, converts the project to CMake |
| [`license.txt`](https://github.com/Art233/Queen-sKnight2019/blob/master/license.txt) | License terms; read before reuse |

## Good to know

- Pitch calibration levels the gimbal with the IMU and stores the center once error is below 0.15 degrees, in about 20 to 30 s. Yaw then turns to the left and right hard stops to compute its center.
- If pitch never settles during calibration, the cause is gimbal balance. Push the gimbal up by hand and release it to help it converge.
- Buzzer beeps show the offline module, highest priority first: 1 right front, 2 left front, 3 left rear, 4 right rear wheel motor, 5 yaw, 6 pitch, 7 feeder wheel, 8 single-axis gyroscope. A steady red light means the remote is offline.
- Known problem: if Snail motors fail to initialize, their sound frequency disturbs the gyroscope and gimbal control. The README suggests a band-stop filter on gyroscope data, which this version does not include.
- Safety: after a single shot in automatic mode, return the left switch to the middle. Otherwise, switching back to manual mode starts continuous fire at once.
- If the robot does not respond and gives no light or sound alarm, check for a loose jumper cap on the board.
- The chassis and gimbal tasks have the highest priority and must not be blocked. Less time-critical jobs use software timers whose accuracy depends on task scheduling.
- The referee system is on UART3, and its data is forwarded to the PC. The README does not give flashing steps, PID tuning values or measured performance.
- GitHub shows no recognized standard license, so read `license.txt`. The repository was created and last changed on 2020-09-10. The root also holds an archive named RM Standard Robot Open Source Code, whose relation to this code is not explained.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
