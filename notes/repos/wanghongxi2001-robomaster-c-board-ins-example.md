# Quaternion EKF attitude estimation for RoboMaster Type C board, Harbin Engineering, 2022

<!-- source: https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example -->
<!-- section: embedded/state-estimation -->
<!-- about: Type C board example that estimates attitude and x/y gyro bias with a quaternion EKF and rejects motion acceleration using a chi-square test. -->

Example firmware that estimates attitude from the RoboMaster Type C board's IMU with a quaternion extended Kalman filter (EKF). The IMU is read at about 1 kHz (per the index entry). Written by Wang Hongxi of the Wings of Dream team, Harbin Engineering University. It covers attitude estimation, not full robot control.

[Repository](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example) · C · WINGS OF DREAM (Harbin Engineering University) · 2022 · license: not stated · last change 2022-08-13 · **[Code tour](../code-tours/wanghongxi2001-robomaster-c-board-ins-example.md)**

## What you need

- RoboMaster Type C development board (STM32F407, onboard BMI088 IMU)
- Keil MDK5, or a Makefile toolchain
- SEGGER Ozone for debugging (optional, project file included)
- FreeRTOS (per the index entry)

## Build and run

1. Get the repository and choose a toolchain: the Keil MDK5 project in `MDK-ARM/` or the `Makefile` in the root folder.
2. Build the firmware for the Type C board. The README names both toolchains but gives no build commands.
3. To debug, open `std.jdebug` in Ozone.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example/blob/master/README.md) | Filter derivation, protection logic and test plots (Chinese text, standard math notation) |
| [`README.pdf`](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example/blob/master/README.pdf) | PDF file with the README name, probably the same document |
| [`Application/`](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example/tree/master/Application) | Application code, judging by the folder name |
| [`Components/`](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example/tree/master/Components) | Reusable modules, judging by the name; a likely place to look for the filter code |
| [`Bsp/`](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example/tree/master/Bsp) | Board support code, judging by the name |
| [`C_Board_Standard_Robot.ioc`](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example/blob/master/C_Board_Standard_Robot.ioc) | STM32CubeMX pin and peripheral configuration |
| [`MDK-ARM/`](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example/tree/master/MDK-ARM) | Keil MDK5 project |
| [`Makefile`](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example/blob/master/Makefile) | Alternative build without Keil |
| [`std.jdebug`](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example/blob/master/std.jdebug) | Ozone debug project |

## Good to know

- The state has 6 elements: the attitude quaternion plus gyro bias on x and y. Z-axis bias is not estimated because gravity gives little information about it when z points up.
- The accelerometer cannot correct yaw. The filter blocks accelerometer corrections to q3 to protect the heading, and no magnetometer or other yaw reference is described, so expect yaw drift.
- A chi-square test on the accelerometer residual skips the correction step during strong motion such as jumps or impacts. Residuals that pass but are large get a reduced Kalman gain.
- Divergence protection: if the board is judged stationary but fails the chi-square test more than 50 times, `ConvergeFlag` is set to 0 and corrections are forced until the residual test value is small again.
- Each bias correction is limited in size. A constant fading factor on the bias covariance keeps the filter able to follow slow changes, for example from temperature.
- In the stationary power-on test, the README reports that x and y bias converge and pitch and roll are unbiased, while Mahony without bias compensation shows an offset. Results are plots; the text gives no error figures.
- The motion test was done by shaking the IMU by hand, with no reference instrument. It supports only the claim that motion acceleration is suppressed to some degree.
- The README gives no tuning values, mounting-orientation setup, CPU load or flashing steps. Check the code for noise settings, the chi-square threshold and axis directions before using it on another robot.
- No license is stated, so ask the author about reuse terms. The last change was in August 2022.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
