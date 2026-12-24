# HKU automation_2020: chassis, gimbal and shooter firmware for RM board type A (2020)

<!-- source: https://github.com/HKURoboMaster/automation_2020 -->
<!-- section: embedded/robot-code -->
<!-- about: HKU 2020 STM32F427 firmware for a mecanum wheel robot with gimbal and shooter, with remote or PC control over USB, automatic gimbal calibration and buzzer fault codes. -->

STM32F427 firmware from HKU RoboMaster (The University of Hong Kong) for a mecanum wheel robot with a two-axis gimbal and shooter. It runs from the remote control or takes full control commands from a PC over USB. The README describes an infantry robot; an `engineer/` folder is also present.

[Repository](https://github.com/HKURoboMaster/automation_2020) · C · HerKules (The University of Hong Kong) · 2020 · license: GPL-3.0 · last change 2021-06-19

## What you need

- RoboMaster development board type A (STM32F427IIHx, run at 180 MHz)
- Jumper cap on the board's 4-pin serial header (R to G) for the chassis role only
- RM motors and ESCs on CAN; snail friction wheel motors
- Single-axis gyroscope module on CAN
- X-type mecanum wheel chassis
- Remote control; optional PC over USB virtual serial port
- MDK-ARM V5 (Keil)
- STM32Cube FW_F4 V1.21.0
- FreeRTOS 9.0.0, CMSIS-RTOS 1.02

## Build and run

1. Open `MDK-ARM/infantry.uvprojx` in Keil MDK-ARM V5. The README names this toolchain but gives no build or flash steps.
2. Set the board role: short R and G on the 4-pin serial header for the chassis board, leave them open for the gimbal board.
3. Before power-on, check that no projectile has passed the trigger switch and touches a friction wheel. To remove one, hold one friction wheel and turn the other by hand.
4. Put the chassis on level ground. Gimbal calibration starts on the first boot after flashing or when the parameter area is empty. The white button or a PC command also starts it.
5. Wait for calibration: pitch levels by IMU to within 0.15 degrees (about 20 to 30 s), then yaw turns to the left and right hard stops to find its center.
6. Manual mode, right switch up: chassis follows gimbal. Right switch middle: gimbal follows chassis. Left switch up toggles the friction wheels, left switch down fires single or continuous shots.
7. Automatic mode, right switch down: the PC controls the robot. Left switch up turns friction wheels on, middle turns them off, down gives single shot only.

## Where things are

| Path | What is there |
|---|---|
| [`doc/en/readme.md`](https://github.com/HKURoboMaster/automation_2020/blob/Engineer/doc/en/readme.md) | English version of the README |
| [`doc/en/protocol.md`](https://github.com/HKURoboMaster/automation_2020/blob/Engineer/doc/en/protocol.md) | English document for the PC-to-board protocol |
| [`Control.md`](https://github.com/HKURoboMaster/automation_2020/blob/Engineer/Control.md) | Top-level document; by its name, about controls (content not reviewed) |
| [`MDK-ARM/infantry.uvprojx`](https://github.com/HKURoboMaster/automation_2020/blob/Engineer/MDK-ARM/infantry.uvprojx) | Keil project file |
| [`application/`](https://github.com/HKURoboMaster/automation_2020/tree/Engineer/application) | Application logic: chassis task, commands, startup, offline check, parameters, referee system |
| [`application/protocol/`](https://github.com/HKURoboMaster/automation_2020/tree/Engineer/application/protocol) | Protocol source code for board and PC communication |
| [`engineer/`](https://github.com/HKURoboMaster/automation_2020/tree/Engineer/engineer) | 44 files, apparently engineer robot code; the README does not describe it |
| [`bsp/boards/`](https://github.com/HKURoboMaster/automation_2020/tree/Engineer/bsp/boards) | Board drivers: CAN, DR16 receiver, flash, IMU, IO, UART |
| [`bsp/cubemx/`](https://github.com/HKURoboMaster/automation_2020/tree/Engineer/bsp/cubemx) | STM32CubeMX code and vendor libraries; most of the repository's files |
| [`components/`](https://github.com/HKURoboMaster/automation_2020/tree/Engineer/components) | 35 files, not described by path in the README |
| [`CMakeLists.txt`](https://github.com/HKURoboMaster/automation_2020/blob/Engineer/CMakeLists.txt) | CMake build file; `ARMCC.cmake` and `convert_to_cmake.py` sit beside it |
| [`test/`](https://github.com/HKURoboMaster/automation_2020/tree/Engineer/test) | 6 test files |

## Good to know

- Keil, CMake and Makefile build files are all present, but the README explains none of them. Expect to work out the build yourself.
- The default branch is `Engineer`, while the README and Keil project name refer to infantry. Check the other branches before you choose a starting point.
- One firmware serves both boards and reads the R pin at startup to pick chassis or gimbal. If the robot does not respond and gives no light or sound alarm, check for a loose jumper cap.
- After a single shot in automatic mode, return the left switch to the middle. Otherwise switching back to manual mode starts continuous fire at once.
- Known problem: snail motors that fail to initialize make a noise that disturbs the gyroscope and gimbal control. The README suggests a band-stop filter, which this version does not include.
- If pitch calibration never settles, the README blames gimbal balance. Push the gimbal up by hand and release it to speed up the process.
- Buzzer beep counts show the offline module: 1 to 4 are the right-front, left-front, left-rear and right-rear wheel motors, 5 yaw, 6 pitch, 7 feeder wheel, 8 gyroscope. A steady red light means the remote is offline.
- The board sends sensor feedback, device status and all referee system data to the PC. The PC sends control commands for the chassis, gimbal and shooter in physical units.
- License is GPL-3.0, with a separate `license.txt` also in the root. The last change was in June 2021, so check the referee system code against the current protocol.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
