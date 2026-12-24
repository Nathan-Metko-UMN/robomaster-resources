# DJI 2020 self-assembly infantry robot (Type B): manuals and Type C board firmware

<!-- source: https://github.com/yaofen99/Robomaster_DJI -->
<!-- section: embedded/robot-code -->
<!-- about: Re-upload of DJI's 2020 self-assembly infantry kit files: Chinese manuals, a wiring PDF and FreeRTOS firmware for the Type C board, with calibration and offline alarm instructions. -->

Re-upload of DJI's package for its 2020 self-assembly infantry kit: development, user and assembly manuals, a hardware block diagram, a wiring PDF and FreeRTOS firmware in C. The firmware drives a mecanum chassis, gimbal and shooter from a remote or keyboard and mouse. No custom work by the uploader is described.

[Repository](https://github.com/yaofen99/Robomaster_DJI) · C · 2020 · license: see repository · last change 2021-03-10

## What you need

- RoboMaster Development Board Type C (STM32F407IGHx, run at 168 MHz)
- 4 chassis motors with C620 ESCs on CAN, mecanum wheels in X layout
- Yaw, pitch and feeder wheel motors on CAN, plus friction wheels
- DBUS remote control receiver
- Optional 0.96 inch OLED display (README names the driver SDD1306)
- Keil MDK-ARM V5 with STM32F4xx_DFP pack 2.13.0
- STM32CubeMX 5.2.1 with STM32Cube FW_F4 V1.21.1
- FreeRTOS 10.0.1, CMSIS-RTOS 1.02

## Build and run

1. Before every power-on, check that no projectile has passed the trigger switch and touches a friction wheel. To remove one, hold one friction wheel still and turn the other.
2. Gyro calibration runs on first flash or when stored parameters are cleared. Keep the gimbal still: it warms to 10 C above ambient, then samples for 20 s with the remote link off.
3. To repeat gyro calibration: both switches down, hold both sticks down and inward for 2 s, then down and outward for 2 s.
4. Gimbal calibration has the same automatic triggers. To repeat it: both switches down, sticks down and inward for 2 s, then up and outward for 2 s. Keep the chassis on level ground.
5. Set chassis motor IDs: both switches down, sticks down and inward 2 s, then down and outward 2 s. C620 ESCs show yellow. Turn the wheels by hand in order: front right, front left, rear left, rear right.
6. Drive by remote: right switch up makes the chassis follow the gimbal, middle turns following off. Left switch up toggles the friction wheels, left switch down fires.
7. For keyboard and mouse control, return the left switch to the middle position.

## Where things are

| Path | What is there |
|---|---|
| `doc/en/readme.md` | English version of the README, start here |
| [`readme.md`](https://github.com/yaofen99/Robomaster_DJI/blob/main/readme.md) | Chinese README: calibration, controls, offline alarms |
| [`application/`](https://github.com/yaofen99/Robomaster_DJI/tree/main/application) | By its name, the robot control code; contents were not listed |
| [`bsp/`](https://github.com/yaofen99/Robomaster_DJI/tree/main/bsp) | By its name, board support code; contents were not listed |
| [`components/`](https://github.com/yaofen99/Robomaster_DJI/tree/main/components) | By its name, shared modules; contents were not listed |
| [`MDK-ARM/`](https://github.com/yaofen99/Robomaster_DJI/tree/main/MDK-ARM) | Keil project folder |
| [`standard_tpye_c.ioc`](https://github.com/yaofen99/Robomaster_DJI/blob/main/standard_tpye_c.ioc) | STM32CubeMX configuration (file name is misspelled in the repository) |
| [`standard.bin`](https://github.com/yaofen99/Robomaster_DJI/blob/main/standard.bin) | Binary file, apparently a prebuilt firmware image; the README does not mention it |
| [`doc/`](https://github.com/yaofen99/Robomaster_DJI/tree/main/doc) | Documentation; the README links Chinese user and development manuals under doc/cn |
| Top-level PDFs (Chinese names) | Development, user and assembly manuals, hardware block diagram, and wiring of the development board to the competition kit |
| Top-level folder with a Chinese name | Name means "2020 self-assembly Type B open-source code"; contents were not listed, may duplicate the top-level code |
| [`license.txt`](https://github.com/yaofen99/Robomaster_DJI/blob/main/license.txt) | License terms, read before reusing code |

## Good to know

- The README lists tool versions but gives no build or flash steps. The Keil project in `MDK-ARM/` is the likely starting point.
- The README gives the same stick gesture for gyro calibration and chassis motor ID setup (down and inward, then down and outward). One is probably a typo, so check the code or the manual.
- Holding the left switch down for more than 3 s starts continuous fire, which is meant for clearing projectiles. For single shots, return the switch to the middle promptly.
- The trigger switch has very little resistance, so a small turn of the feeder motor can push a projectile into the friction wheels. This wears the wheels and stops their motors from starting.
- If pitch never settles during gimbal calibration, the cause is gimbal balance. Push the gimbal up by hand and release it to speed up the process.
- Offline modules are reported by OLED, buzzer beep count in priority order, and USB serial. On the OLED, M1-M4 are chassis, M5 yaw, M6 pitch, M7 feeder wheel, REF the referee system.
- Set `OLED_ONE_COLOR` or `OLED_TWO_COLOR` in the OLED source file to match the display.
- Tasks that do not need exact timing use a custom software timer, so their timing depends on task scheduling.
- GitHub does not recognize a standard license, so read `license.txt`. The repository was created and last changed on 2021-03-10.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
