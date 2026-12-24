# RoboRTS-Firmware-2018: ICRA 2018 AI Challenge robot firmware (Ausdroid copy)

<!-- source: https://github.com/Team-Ausdroid-Unimelb/RoboRTS-Firmware-2018 -->
<!-- section: autonomy/ai-challenge -->
<!-- about: STM32F427 firmware for an ICRA 2018 AI Challenge robot, with manual, debug and PC-controlled automatic modes over UART; Ausdroid copy. -->

STM32F427 firmware for a mecanum infantry-type robot, kept by Ausdroid (University of Melbourne) for its old ICRA 2018 robot. It offers manual, debug and automatic modes; in automatic mode a PC commands chassis, gimbal and shooter over UART. Two gimbal modes are only reserved.

[Repository](https://github.com/Team-Ausdroid-Unimelb/RoboRTS-Firmware-2018) · C · Ausdroid (University of Melbourne) · 2018 · license: not stated · last change 2020-09-15

## What you need

- RoboMaster development board Type A (STM32F427IIHx, run at 180 MHz)
- Keil MDK-ARM V5
- STM32Cube FW_F4 V1.16.0
- FreeRTOS 9.0.0 with CMSIS-RTOS 1.02
- Motor ESCs on CAN (models not stated)
- Single-axis gyro module on CAN for the chassis
- Mecanum wheels mounted in an X layout
- Remote controller; mouse and keyboard control also supported
- PC connected by UART for automatic mode

## Build and run

1. Open the Keil project in `MDK-ARM/` with MDK-ARM V5. The README does not give the project file name or any build and flash steps.
2. Edit `sys_config.h`, which holds the robot's configuration parameters. Define the `AUTO_NAVIGATION` macro there to enable debug and automatic modes.
3. Wire the ESCs and gyro module to CAN and the PC to UART, using the interface pictures in the README.
4. Red LED flashes show the highest-priority offline module: 1 gimbal pitch motor, 2 gimbal yaw motor, 3 chassis gyro, 4 feeder wheel motor, 5 chassis motor. Steady red: remote offline, or referee system or PC serial not connected.
5. Manual mode: right switch up for remote control. For mouse and keyboard, also set the left switch to middle. `Q` starts the friction wheels, `Q`+Shift stops them, left click fires, holding it fires continuously, `E` dodges.
6. Debug mode: right switch middle. Left switch up: chassis dodges, gimbal manual. Middle: chassis dodges, gimbal tracks armor plates. Down: chassis manual, gimbal tracks armor plates. Friction wheels keep their manual-mode state.
7. Automatic mode: right switch down. Left switch up: friction wheels on, PC controls the rest. Middle: friction wheels off, PC controls the rest. Down: chassis and gimbal unpowered.

## Where things are

| Path | What is there |
|---|---|
| `Doc/en/readme.md` | English documentation; start here |
| `Doc/protocol/ch/readme.md` | Chinese document for the serial protocol between board and PC |
| [`readme.md`](https://github.com/Team-Ausdroid-Unimelb/RoboRTS-Firmware-2018/blob/master/readme.md) | Chinese overview: switch positions, mode tables, architecture, wiring pictures |
| [`MDK-ARM/`](https://github.com/Team-Ausdroid-Unimelb/RoboRTS-Firmware-2018/tree/master/MDK-ARM) | Keil MDK-ARM V5 project folder |
| [`Src/`](https://github.com/Team-Ausdroid-Unimelb/RoboRTS-Firmware-2018/tree/master/Src) | Source files (contents not listed) |
| [`Inc/`](https://github.com/Team-Ausdroid-Unimelb/RoboRTS-Firmware-2018/tree/master/Inc) | Header files (contents not listed) |
| [`Drivers/`](https://github.com/Team-Ausdroid-Unimelb/RoboRTS-Firmware-2018/tree/master/Drivers) | Driver code (contents not listed) |
| [`Middlewares/`](https://github.com/Team-Ausdroid-Unimelb/RoboRTS-Firmware-2018/tree/master/Middlewares) | Third-party middleware (contents not listed) |

## Good to know

- The code is layered: HAL-based board support, hardware data exchange, UART protocol, information gathering, mode switching, and control tasks. Mode switching is meant to be the only part you edit to combine existing modes differently.
- Automatic mode can only use gimbal modes `GIMBAL_PATROL_MODE`, `GIMBAL_POSITION_MODE` (camera on chassis) and `GIMBAL_RELATIVE_MODE` (camera on yaw axis), plus chassis modes `DODGE_MODE`, `AUTO_SEPARATE_GIMBAL` and `AUTO_FOLLOW_GIMBAL`.
- `GIMBAL_TRACK_ARMOR` and `GIMBAL_SHOOT_BUFF` (power rune) are marked as reserved, so do not count on them as finished features.
- In this version, firing in automatic mode is still triggered by the embedded controller, to respond faster when hitting armor plates.
- The board sends the PC sensor feedback, device status and all referee system data. The PC sends control commands, robot geometry (track width, wheelbase, gimbal position) and custom data to show on the referee client.
- Coding rule: blocking calls are banned in the real-time control tasks under Application/AppCtrl. Other tasks need sensible timeouts and careful mutex use to avoid priority inversion.
- For another robot, review the parameters in `sys_config.h` and the geometry sent by the PC. The README gives no motor models, PID values or tuning guide.
- No license is stated. The repository was created and last changed on 2020-09-15, and its description says it is for an old robot. The README does not list what Ausdroid changed.
- The PC-side software is not among the listed folders, and the README does not say which program to run on the PC.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
