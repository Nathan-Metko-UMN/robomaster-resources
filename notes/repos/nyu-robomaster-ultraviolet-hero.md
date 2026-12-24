# Hero: NYU Ultraviolet firmware for the RoboMaster C board (season 2022)

<!-- source: https://github.com/NYU-Robomaster-Ultraviolet/Hero -->
<!-- section: embedded/robot-code -->
<!-- about: C board (STM32F407) Keil and FreeRTOS firmware from NYU Ultraviolet's 2022 hero repository; its readme covers only a 2020 infantry robot and names no hero changes. -->

STM32F407 firmware in a hero repository by Ultraviolet (New York University), last changed June 2022. The readme describes a 2020 infantry robot, not a hero, and names no hero changes, so how far the hero work got is unknown.

[Repository](https://github.com/NYU-Robomaster-Ultraviolet/Hero) · C · Ultraviolet (New York University) · 2022 · license: see repository · last change 2022-06-25

## What you need

- RoboMaster Development Board Type C (STM32F407IGHx, run at 168 MHz)
- 4 chassis motors with C620 ESCs on CAN, mecanum wheels in X layout
- Yaw, pitch and feeder wheel motors, plus friction wheels
- DBUS remote control
- Optional 0.96 inch OLED for fault display (readme gives the driver as SDD1306)
- MDK-ARM V5 (Keil) with STM32F4xx_DFP pack 2.13.0
- STM32CubeMX 5.2.1 with STM32Cube FW_F4 V1.21.1
- FreeRTOS 10.0.1, CMSIS-RTOS 1.02

## Build and run

1. Open the Keil project in `MDK-ARM/` with MDK-ARM V5 and the STM32F4xx_DFP 2.13.0 pack. The readme gives no build or flash steps.
2. Before power-on, check that no projectile has passed the trigger switch and touches a friction wheel. To remove one, hold one friction wheel and turn the other by hand.
3. First boot after flashing, or after the parameter area is cleared, triggers gyro and gimbal calibration. Put the chassis on level ground.
4. Gyro: keep the gimbal still. Once about 10 C above ambient, the code samples 20 s of output for zero drift, with the remote link off. To repeat: both switches down, sticks down-and-in 2 s, then down-and-out 2 s.
5. Gimbal: pitch lifts and lowers, then yaw turns counterclockwise and clockwise to its hard stops. To repeat: both switches down, sticks down-and-in 2 s, then up-and-out 2 s.
6. Chassis motor IDs: start ID setup from the remote (see the gesture conflict in the notes). When the C620 ESCs show yellow, turn the wheels by hand: front right, front left, rear left, rear right.
7. Drive: right switch up makes the chassis follow the gimbal, middle turns following off. Left switch up toggles the friction wheels, down fires.
8. For keyboard and mouse control, return the left switch to the middle.

## Where things are

| Path | What is there |
|---|---|
| `doc/en/readme.md` | English readme, linked from the Chinese one; start here |
| [`doc/`](https://github.com/NYU-Robomaster-Ultraviolet/Hero/tree/master/doc) | Documentation; the readme links a user manual and a development manual for the 2020 infantry robot, both PDFs in the Chinese section |
| [`application/`](https://github.com/NYU-Robomaster-Ultraviolet/Hero/tree/master/application) | By its name, the robot task code; contents not listed |
| [`bsp/`](https://github.com/NYU-Robomaster-Ultraviolet/Hero/tree/master/bsp) | By its name, board support code |
| [`components/`](https://github.com/NYU-Robomaster-Ultraviolet/Hero/tree/master/components) | By its name, shared modules; contents not listed |
| [`MDK-ARM/`](https://github.com/NYU-Robomaster-Ultraviolet/Hero/tree/master/MDK-ARM) | Keil project folder |
| [`standard_tpye_c.ioc`](https://github.com/NYU-Robomaster-Ultraviolet/Hero/blob/master/standard_tpye_c.ioc) | STM32CubeMX pin and peripheral configuration (file name is misspelled in the repository) |
| [`Src/`](https://github.com/NYU-Robomaster-Ultraviolet/Hero/tree/master/Src) | By its name, source files from STM32CubeMX |
| [`Inc/`](https://github.com/NYU-Robomaster-Ultraviolet/Hero/tree/master/Inc) | By its name, headers from STM32CubeMX |
| [`license.txt`](https://github.com/NYU-Robomaster-Ultraviolet/Hero/blob/master/license.txt) | License terms |

## Good to know

- The readme covers a 2020 infantry robot that its manuals describe as given to outside teams. It does not mention a hero, a large-projectile shooter or any NYU change. Compare the code with the original infantry firmware to find differences.
- The readme gives the same stick gesture for gyro calibration and chassis motor ID setup. Check the calibration code or the English readme before using either.
- Holding the left switch down for more than 3 s starts continuous fire, which also serves to clear projectiles. Return it to the middle after a single shot.
- A projectile pushed past the trigger switch can stall the friction wheels, wear them and stop their motors from starting. The switch has very little resistance, so a slight turn of the feeder wheel is enough.
- Pitch calibration may never settle if the gimbal is poorly balanced. The readme's fix is to push the gimbal up by hand and release it.
- Offline modules are reported by OLED, buzzer beep count in priority order, and USB serial. On the OLED, M1 to M4 are chassis motors, M5 yaw, M6 pitch, M7 feeder wheel, and REF the referee system.
- The OLED type is set by a macro in `OLED.c`: `OLED_ONE_COLOR` or `OLED_TWO_COLOR`.
- Tasks that do not need exact timing use a custom software timer, so their timing depends on task scheduling.
- GitHub does not recognize the license as a standard one. Read `license.txt` before reusing code.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
