# Dji-Robomaster: infantry firmware for the RoboMaster C board, 2020, team not known

<!-- source: https://github.com/Roy-dk/Dji-Robomaster -->
<!-- section: embedded/robot-code -->
<!-- about: Keil and FreeRTOS firmware for a 2020 mecanum infantry robot on the RoboMaster C board, with self-calibration, fault reports, an English README and PDF manuals. -->

STM32F407 firmware for a mecanum infantry robot with a gimbal and a friction wheel shooter, driven by remote control or keyboard and mouse. The included 2020 manuals describe an infantry robot supplied to outside parties. The README does not name an author or team.

[Repository](https://github.com/Roy-dk/Dji-Robomaster) · C · 2020 · license: see repository · last change 2021-04-15

## What you need

- RoboMaster development board type C (STM32F407IGHx, run at 168 MHz)
- Infantry chassis with 4 mecanum wheels in X layout and C620 ESCs on CAN
- Yaw, pitch and feeder wheel motors on CAN
- Remote control with DBUS receiver
- MDK-ARM V5 (Keil) with STM32F4xx_DFP pack 2.13.0
- STM32CubeMX 5.2.1 with STM32Cube FW_F4 V1.21.1
- FreeRTOS 10.0.1, CMSIS-RTOS 1.02
- Optional: 0.96 inch OLED for fault display (README gives the driver as SDD1306)

## Build and run

1. Open the Keil project in `MDK-ARM/` with MDK-ARM V5. The README gives no build or flash steps. Pin and peripheral settings are in `standard_tpye_c.ioc` (file name is spelled this way).
2. Before power-on, check that no projectile has passed the trigger switch and touches the friction wheels. To clear one, hold one friction wheel and turn the other by hand.
3. Gyro calibration starts on first flash or cleared parameters. Keep the gimbal still: it waits for a 10 C rise over ambient, then samples for 20 s. The remote control link is off meanwhile.
4. To repeat gyro calibration: both switches down, hold both sticks down and inward for 2 s, then down and outward for 2 s.
5. Gimbal calibration also starts on first flash. Put the chassis on level ground. Pitch is set with the IMU, yaw from its left and right hard stops. To repeat: switches down, sticks down and inward 2 s, then up and outward 2 s.
6. Set chassis motor IDs: use the same gesture as for gyro calibration. The board sends CAN ID 0x700 and the C620 ESCs show yellow. Turn the wheels by hand in order: front right, front left, rear left, rear right.
7. Drive: right switch up makes the chassis follow the gimbal, middle turns following off. Left switch up toggles the friction wheels, left switch down fires.
8. For keyboard and mouse control, return the left switch to the middle.

## Where things are

| Path | What is there |
|---|---|
| `doc/en/readme.md` | English version of the README, linked from the main one; start here |
| [`readme.md`](https://github.com/Roy-dk/Dji-Robomaster/blob/master/readme.md) | Chinese README: tool versions, calibration, fault display, controls |
| `doc/cn/` | 2020 infantry user manual and developer manual (PDF, in the Chinese documents folder) |
| [`MDK-ARM/`](https://github.com/Roy-dk/Dji-Robomaster/tree/master/MDK-ARM) | Keil project folder |
| [`standard_tpye_c.ioc`](https://github.com/Roy-dk/Dji-Robomaster/blob/master/standard_tpye_c.ioc) | STM32CubeMX configuration for the C board |
| [`application/`](https://github.com/Roy-dk/Dji-Robomaster/tree/master/application) | Application code, judging by the folder name |
| [`components/`](https://github.com/Roy-dk/Dji-Robomaster/tree/master/components) | Shared software modules, judging by the folder name |
| [`bsp/`](https://github.com/Roy-dk/Dji-Robomaster/tree/master/bsp) | Board support code, judging by the folder name |
| [`license.txt`](https://github.com/Roy-dk/Dji-Robomaster/blob/master/license.txt) | License terms; read before reuse |

## Good to know

- The README lists the same stick gesture (sticks down and inward, then down and outward) for gyro calibration and chassis motor ID setup. It does not say if both run together, so check the code or manual.
- Holding the left switch down for more than 3 s starts continuous fire, which is also used to clear projectiles. For single shots, return the switch to the middle promptly.
- The feeder wheel can easily push a projectile past the trigger switch into the friction wheels. The README warns that this wears the wheels and can stop their motors from starting.
- Pitch calibration may never reach its error limit if the gimbal is poorly balanced. The README suggests pushing the gimbal up by hand and letting go.
- Offline modules are reported in 3 ways: OLED, buzzer (number of beeps, highest priority fault first) and USB serial. The OLED covers M1-M4 chassis, M5 yaw, M6 pitch, M7 feeder wheel, remote control, IMU and referee system.
- For the OLED, set the macro `OLED_ONE_COLOR` or `OLED_TWO_COLOR` in `OLED.c` to match a single-color or two-color screen.
- Software timers handle tasks that do not need exact timing, so their accuracy depends on task scheduling.
- The README does not mention auto-aim, a supercapacitor or chassis power limit control, and gives no test results.
- GitHub does not recognize the license (NOASSERTION), so read `license.txt`. The repository was created 2021-04-13 and last changed 2021-04-15.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
