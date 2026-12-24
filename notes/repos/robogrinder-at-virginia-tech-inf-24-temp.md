# Inf_24_temp: single-barrel M3508 infantry firmware, RoboGrinder (Virginia Tech), RMUL 2024

<!-- source: https://github.com/RoboGrinder-at-Virginia-Tech/Inf_24_temp -->
<!-- section: embedded/robot-code -->
<!-- about: RoboGrinder (Virginia Tech) RMUL 2024 firmware for a single-barrel mecanum infantry on the Type C board, with remote-stick calibration and offline-module alerts. -->

STM32F4 embedded control firmware for a mecanum-wheel infantry with one barrel, kept by RoboGrinder at Virginia Tech for RMUL 2024. The README is a general one that links 2020 infantry manuals and does not describe the team's own changes, so how complete the 2024 work is cannot be judged from it.

[Repository](https://github.com/RoboGrinder-at-Virginia-Tech/Inf_24_temp) · C · RoboGrinder (Virginia Tech) · 2024 · license: see repository · last change 2025-03-13

## What you need

- RoboMaster Type C development board (STM32F407IGHx at 168 MHz)
- Four chassis motors on C620 ESCs over CAN; GitHub description names the M3508
- Yaw, pitch and feeder wheel motors, plus friction wheels
- DBUS remote controller
- Optional 0.96 inch SSD1306 OLED for fault display
- Keil MDK-ARM V5 with STM32F4xx_DFP pack 2.13.0
- STM32CubeMX 5.2.1 with STM32Cube FW_F4 V1.21.1
- FreeRTOS 10.0.1, CMSIS-RTOS 1.02

## Build and run

1. Open the Keil project in `MDK-ARM/` with MDK-ARM V5 and the listed device pack. The README gives no build or flash steps. Pin and peripheral setup is in `standard_tpye_c.ioc` (spelled that way).
2. Before power-on, check that no projectile has passed the shooter's trigger switch and touches a friction wheel. To clear one, hold one friction wheel and turn the other by hand.
3. On first flash, or after the parameter area is cleared, gyro and gimbal calibration start on their own. Put the chassis on level ground and keep the gimbal still during the gyro step.
4. Manual gyro calibration: both switches down, hold both sticks down and inward for 2 s, then down and outward for 2 s. It warms up, then samples 20 s at rest. The remote link is off meanwhile.
5. Manual gimbal calibration: both switches down, sticks down and inward for 2 s, then up and outward for 2 s. Pitch lifts and lowers, then yaw turns counterclockwise and clockwise to find its hard stops.
6. Chassis motor IDs: both switches down, sticks down and inward for 2 s, then up and inward for 2 s (a README comment calls this entry wrong). When the C620 LEDs turn yellow, turn wheels: front right, front left, rear left, rear right.
7. Drive: right switch up makes the chassis follow the gimbal; middle turns following off. Left switch up toggles the friction wheels; left switch down fires.
8. For keyboard and mouse control, return the left switch to the middle.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/RoboGrinder-at-Virginia-Tech/Inf_24_temp/blob/main/readme.md) | Chinese README: versions, calibration, fault alerts, controls |
| `doc/en/readme.md` | English readme linked from the main one; start here if you do not read Chinese |
| [`doc/`](https://github.com/RoboGrinder-at-Virginia-Tech/Inf_24_temp/tree/main/doc) | Images and docs. README links the 2020 infantry user and developer manuals (PDF) under `doc/cn/`, but its folder tree shows only `en` and `image` |
| [`application/`](https://github.com/RoboGrinder-at-Virginia-Tech/Inf_24_temp/tree/main/application) | Application code, with a `protocol` subfolder |
| [`components/`](https://github.com/RoboGrinder-at-Virginia-Tech/Inf_24_temp/tree/main/components) | Algorithm, controller, device and support modules |
| `bsp/boards/` | Board support code |
| [`MDK-ARM/`](https://github.com/RoboGrinder-at-Virginia-Tech/Inf_24_temp/tree/main/MDK-ARM) | Keil MDK 5 project |
| [`standard_tpye_c.ioc`](https://github.com/RoboGrinder-at-Virginia-Tech/Inf_24_temp/blob/main/standard_tpye_c.ioc) | STM32CubeMX configuration for the Type C board |
| [`Middlewares/`](https://github.com/RoboGrinder-at-Virginia-Tech/Inf_24_temp/tree/main/Middlewares) | FreeRTOS and the ST USB device library (CDC class) |
| [`RGreadme.txt`](https://github.com/RoboGrinder-at-Virginia-Tech/Inf_24_temp/blob/main/RGreadme.txt) | Separate text file, probably team notes judging by its name; contents not reviewed |
| [`standard.bin`](https://github.com/RoboGrinder-at-Virginia-Tech/Inf_24_temp/blob/main/standard.bin) | Binary file, probably a prebuilt firmware image; the README does not mention it |
| [`LICENSE`](https://github.com/RoboGrinder-at-Virginia-Tech/Inf_24_temp/blob/main/LICENSE) | License text; read before reuse |

## Good to know

- Holding the left switch down for more than 3 s enters continuous fire, a mode also meant for clearing projectiles. For single shots, return the switch to the middle promptly.
- A projectile pushed past the trigger switch can stall the friction wheels at startup and wear them. The switch has very little resistance, so a slight turn of the feeder motor is enough to cause this.
- If pitch never settles during gimbal calibration, the README blames gimbal balance. Push the gimbal up by hand and release it to help it converge.
- Offline modules are reported by OLED, buzzer beep count in priority order, and USB serial text. On the OLED, M1-M4 are chassis motors, M5 yaw, M6 pitch, M7 feeder, REF the referee system.
- Set `OLED_ONE_COLOR` or `OLED_TWO_COLOR` in `OLED.c` to match the display.
- Mecanum wheels are mounted in an X pattern. Gyro calibration waits for a temperature rise tied to ambient (the README says 10 °C) before it samples, so keep the robot free of vibration until it finishes.
- Tasks that do not need exact timing use a custom software timer, so their accuracy depends on task scheduling.
- The README gives no PID gains, muzzle speed, power limit or barrel heat details, no test results, and no auto-aim interface description.
- GitHub reports the license as NOASSERTION, meaning it did not match a standard license. The repository name ends in `temp`; the last change was 2025-03-13.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
