# WISC_RoboMaster: standard (infantry) robot firmware for 1v1, UW-Madison, 2023-24

<!-- source: https://github.com/LssTA/WISC_RoboMaster -->
<!-- section: embedded/robot-code -->
<!-- about: Keil and FreeRTOS firmware for UW-Madison's 2023-24 1v1 mecanum infantry robot on the Type C board, with calibration and fault display guides. -->

STM32F4 firmware for a mecanum wheel infantry robot, used by MendotaSteamboat (University of Wisconsin-Madison) for 1v1 in 2023-24. It is based on open-source standard robot code, with the team's changes in the application tasks. The README does not say how complete those changes are.

[Repository](https://github.com/LssTA/WISC_RoboMaster) · C · MendotaSteamboat (University of Wisconsin-Madison) · 2024 · license: see repository · last change 2024-06-11

## What you need

- RoboMaster Development Board Type C (STM32F407IGHx at 168 MHz)
- Motors and ESCs on CAN; the chassis calibration refers to C620 ESCs
- 4 mecanum wheels in X layout, plus yaw, pitch and feeder wheel motors
- DBUS remote controller
- Keil MDK-ARM V5 with STM32F4xx_DFP pack 2.13.0
- STM32CubeMX 5.2.1 with STM32Cube FW_F4 V1.21.1
- FreeRTOS 10.0.1, CMSIS-RTOS 1.02
- Optional 0.96 inch OLED (README gives the driver as SDD1306) for fault display

## Build and run

1. Open the Keil project in `MDK-ARM/` with MDK-ARM V5. The README gives tool versions but no build or flash steps. A `standard.bin` file is also in the top level.
2. Before power-on, check that no projectile has passed the trigger switch and touches a friction wheel. To remove one, hold one friction wheel and turn the other by hand.
3. Gyro calibration: both switches down, hold both sticks down and inward 2 s, then down and outward 2 s. Keep the gimbal still. Once 10 C above ambient, it samples for 20 s. The remote link is off meanwhile.
4. Gimbal calibration: both switches down, sticks down and inward 2 s, then up and outward 2 s. Put the chassis on level ground. Pitch is set from the IMU, yaw from its left and right hard stops.
5. Chassis motor IDs: the README lists the same stick gesture as for the gyro. When the C620 ESCs show yellow, turn the wheels by hand in order: front right, front left, rear left, rear right.
6. Drive: right switch up makes the chassis follow the gimbal, middle turns following off. Left switch up turns the friction wheels on or off, left switch down fires (single or continuous).
7. For keyboard and mouse control, return the left switch to the middle.

## Where things are

| Path | What is there |
|---|---|
| `doc/en/readme.md` | English version of the documentation, linked from the main README; start here |
| [`readme.md`](https://github.com/LssTA/WISC_RoboMaster/blob/main/readme.md) | Main README, mostly Chinese: calibration, fault codes, controls, tool versions |
| [`application/`](https://github.com/LssTA/WISC_RoboMaster/tree/main/application) | Application tasks, where the README says the team made its changes |
| [`MDK-ARM/`](https://github.com/LssTA/WISC_RoboMaster/tree/main/MDK-ARM) | Keil project folder |
| [`components/`](https://github.com/LssTA/WISC_RoboMaster/tree/main/components) | Component code; contents not described in the README |
| [`bsp/`](https://github.com/LssTA/WISC_RoboMaster/tree/main/bsp) | Board support code |
| [`standard_tpye_c.ioc`](https://github.com/LssTA/WISC_RoboMaster/blob/main/standard_tpye_c.ioc) | STM32CubeMX configuration for the Type C board (file name is misspelled in the repository) |
| [`standard.bin`](https://github.com/LssTA/WISC_RoboMaster/blob/main/standard.bin) | Binary file; the README does not say which code version it matches |
| [`doc/`](https://github.com/LssTA/WISC_RoboMaster/tree/main/doc) | Documentation, including Chinese PDF user and development manuals for a 2020 infantry robot |
| [`license.txt`](https://github.com/LssTA/WISC_RoboMaster/blob/main/license.txt) | License text |

## Good to know

- The README does not list what the team changed. Compare `application/` with the original standard robot code to find it.
- The README says the code follows "standard type A" open-source code, but its hardware section and the `.ioc` file name both point to the Type C board.
- Holding the left switch down for more than 3 s starts continuous fire, which also serves to clear projectiles. For single shots, return the switch to the middle promptly.
- The trigger switch has very little resistance, so a slight turn of the feeder wheel motor can push a projectile into the friction wheels. This wears the wheels and can stop their motors from starting.
- Gyro and gimbal calibration also trigger on the first flash or when the parameter area has been erased.
- If pitch never settles during gimbal calibration, the README blames gimbal balance. Lift the gimbal by hand and release it to speed this up.
- Offline modules are reported by OLED, buzzer count and USB serial. OLED labels: M1-M4 chassis, M5 yaw, M6 pitch, M7 feeder wheel, DBUS remote, GYR, ACC, MAG, REF referee system. The buzzer code table is an image.
- For the OLED, set `OLED_ONE_COLOR` or `OLED_TWO_COLOR` in `OLED.c` to match the display.
- GitHub does not recognize the license as a standard one, so read `license.txt` before reuse. The repository was created and last changed on 2024-06-11.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
