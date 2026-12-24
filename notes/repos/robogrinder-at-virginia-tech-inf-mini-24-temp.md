# Inf_mini_24_temp: mini omni infantry firmware, RoboGrinder (Virginia Tech), 2024

<!-- source: https://github.com/RoboGrinder-at-Virginia-Tech/Inf_mini_24_temp -->
<!-- section: embedded/robot-code -->
<!-- about: RoboGrinder (Virginia Tech) 2024 mini omni infantry firmware for the Type C board, using Keil and FreeRTOS, with a README on calibration, motor ID setup and fault alarms. -->

STM32F407 firmware for a mini infantry with an omni wheel chassis, from RoboGrinder at Virginia Tech. The README is a general manual for the base code: it links to manuals for a 2020 infantry robot and does not describe the 2024 robot. It covers calibration, remote controls, motor ID setup and fault alarms.

[Repository](https://github.com/RoboGrinder-at-Virginia-Tech/Inf_mini_24_temp) · C · RoboGrinder (Virginia Tech) · 2024 · license: see repository · last change 2024-06-18

## What you need

- RoboMaster Development Board Type C (STM32F407IGHx at 168 MHz)
- C620 ESCs on the four chassis motors, over CAN
- Yaw, pitch and feeder wheel motors, over CAN (models not stated)
- DBUS remote controller and receiver
- MDK-ARM V5 (Keil) with STM32F4xx_DFP pack 2.13.0
- STM32CubeMX 5.2.1 with STM32Cube FW_F4 V1.21.1
- FreeRTOS 10.0.1 and CMSIS-RTOS 1.02
- Optional: 0.96 inch OLED display for fault messages (driver chip written as SDD1306, probably SSD1306)

## Build and run

1. Before power-on, check that no projectile has passed the shooter's trigger switch. If one has, hold one friction wheel still and turn the other by hand to remove it.
2. Gyro calibration runs on first flash or after the parameter area is erased. Keep the gimbal still: it waits for a 10 C temperature rise, then samples for 20 s with the remote disabled.
3. To repeat gyro calibration: both switches down, hold both sticks down and inward for 2 s, then down and outward for 2 s.
4. Gimbal calibration also runs on first flash. To repeat it: both switches down, sticks down and inward for 2 s, then up and outward for 2 s. Keep the chassis on level ground.
5. To set chassis motor IDs: both switches down, sticks down and inward 2 s, then up and inward 2 s (README marks this line as wrong). When C620 lights turn yellow, turn wheels by hand: right front, left front, left rear, right rear.
6. Drive by remote: right switch up makes the chassis follow the gimbal, middle turns following off. Left switch up toggles the friction wheels, left switch down fires.
7. For keyboard and mouse control, return the left switch to the middle.

## Where things are

| Path | What is there |
|---|---|
| [`RGreadme.txt`](https://github.com/RoboGrinder-at-Virginia-Tech/Inf_mini_24_temp/blob/main/RGreadme.txt) | Text file separate from the main README; contents not checked |
| [`readme.md`](https://github.com/RoboGrinder-at-Virginia-Tech/Inf_mini_24_temp/blob/main/readme.md) | Chinese manual: calibration, controls, fault alarms, software versions |
| `doc/en/readme.md` | English readme linked from the main README |
| `doc/cn/` | Linked location of the 2020 infantry user and development manuals (Chinese PDFs); not in the README's folder tree, so they may be missing |
| [`application/`](https://github.com/RoboGrinder-at-Virginia-Tech/Inf_mini_24_temp/tree/main/application) | Application code, with a protocol subfolder |
| [`components/`](https://github.com/RoboGrinder-at-Virginia-Tech/Inf_mini_24_temp/tree/main/components) | Algorithm, controller, device and support modules |
| [`bsp/`](https://github.com/RoboGrinder-at-Virginia-Tech/Inf_mini_24_temp/tree/main/bsp) | Board support code |
| [`MDK-ARM/`](https://github.com/RoboGrinder-at-Virginia-Tech/Inf_mini_24_temp/tree/main/MDK-ARM) | Keil project folder |
| [`standard_tpye_c.ioc`](https://github.com/RoboGrinder-at-Virginia-Tech/Inf_mini_24_temp/blob/main/standard_tpye_c.ioc) | STM32CubeMX configuration (file name is misspelled in the repository) |
| [`standard.bin`](https://github.com/RoboGrinder-at-Virginia-Tech/Inf_mini_24_temp/blob/main/standard.bin) | Compiled binary; the robot and version it was built for are not stated |
| [`User_Debug/`](https://github.com/RoboGrinder-at-Virginia-Tech/Inf_mini_24_temp/tree/main/User_Debug) | Debug folder; contents not described |

## Good to know

- The README gives no build or flash steps, only tool versions.
- The README describes X-pattern mecanum wheels, while the GitHub description says omni drive. Check the chassis kinematics in the code before using it.
- The library index says the firmware covers three robots: a 2024 mini omni infantry, a 2023 omni infantry and an ICRA 2018 infantry. The README does not explain how to select one.
- Holding the left switch down for more than 3 s starts continuous fire. For single shots, return it to the middle promptly.
- A comment in the README's motor ID section says something there is wrong, without giving the correction. Check the stick gesture in the code first.
- If pitch never settles during gimbal calibration, the README blames gimbal balance. Push the gimbal up by hand and release it to help it settle.
- Offline modules are reported by buzzer beep count in priority order, on the OLED, and as text over USB serial. The OLED type (one or two colors) is set by a macro in `OLED.c`.
- GitHub does not recognize the license as a standard one. Read `LICENSE` before reusing code.
- Last change was 2024-06-18. The README has no test results, tuning values or auto-aim information.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
