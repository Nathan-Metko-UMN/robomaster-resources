# HUST_Infantry_2023: infantry embedded control code, Langya team (HUST), season 2023

<!-- source: https://github.com/HUSTLYRM/HUST_Infantry_2023 -->
<!-- section: embedded/robot-code -->
<!-- about: STM32F405 chassis and gimbal firmware for the 2023 HUST Langya infantry, with swerve and mecanum drive, power limiting, supercapacitor control and ICM20602 attitude estimation. -->

Firmware for the 2023 infantry robot of team Langya, Huazhong University of Science and Technology. Separate STM32F405 projects run the chassis (swerve and mecanum wheels, power limit) and the two-axis gimbal with shooter; a third project covers an IMU board.

[Repository](https://github.com/HUSTLYRM/HUST_Infantry_2023) · C · LANGYA (Huazhong University of Science and Technology) · 2023 · license: GPL-3.0 · last change 2023-09-14 · **[Code tour](../code-tours/hustlyrm-hust-infantry-2023.md)**

## What you need

- Main controller: STM32F405RGT6 on the team's own gimbal board and supercapacitor board
- Gyroscope: ICM20602
- Motors: GM6020, M3508, M2006
- ESCs: C610 and C620
- J-Link debugger in SWD mode
- Keil uVision V5.30 for the main robot projects
- STM32CubeMX V6.6.1 for the gyroscope hardware driver part
- J-Scope for plotting live variables
- FreeRTOS, STM32F4 standard peripheral library and SEGGER RTT V7.84 (listed inside the project folders)

## Build and run

1. Open the chassis project in `F405_Chassis/` and the gimbal project in `F405_Gimbal/` with Keil uVision V5.30. The README does not name the project files.
2. Set the macros for wheel type and vehicle ID.
3. Set the gimbal motor encoder values for the initial angle, and the software limit angles.
4. Set the power limit thresholds and the supercapacitor charge and discharge current limits.
5. Build in Keil until there are no errors, then download to the main controller with J-Link in SWD mode.
6. Tune the gimbal PID values for both gyroscope mode and motor angle mode, and the PID values of the four chassis drive wheels. J-Scope is the listed plotting tool.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/HUSTLYRM/HUST_Infantry_2023/blob/main/README.md) | Hardware list, parameters to tune, annotated file tree, coding rules, known weaknesses (Chinese) |
| `F405_Chassis/Task/ChassisTask.c` | Chassis control task |
| `F405_Chassis/Task/PowerControlTask.c` | Power control task |
| `F405_Chassis/Task/GraphicsSendTask.c` | By its name, sends the graphics for the operator client UI |
| `F405_Chassis/Hardware/` | Peripheral drivers: CAN, UART, ADC, DAC, INA260 and others |
| `F405_Gimbal/Task/GimbalTask.c` | Gimbal control task |
| `F405_Gimbal/Task/ShootTask.c` | Shooter task |
| `F405_Gimbal/INS/` | Attitude estimation: ICM20602 driver, Kalman filter, quaternion EKF |
| `F405_Gimbal/Mylib/` | Peripheral and device drivers, including friction wheels, laser and PC serial link |
| [`IMU2022/`](https://github.com/HUSTLYRM/HUST_Infantry_2023/tree/main/IMU2022) | IMU board project; the README tree calls it IMU and shows STM32F0 files (startup file for STM32F042x6) |
| Three PDFs in the top folder | Power control, circuit block diagram, software block diagram (file names in Chinese) |

## Good to know

- The code targets the team's own boards. The top level has a circuit block diagram but no board design files, so another robot needs its own pin and peripheral configuration.
- The README says modules can be moved to another project by copying their .c and .h files, then adapting the API calls and hardware configuration.
- Barrel heat limiting works by detecting the speed drop of the friction wheels. The README also lists power prediction and limiting, and passive supercapacitor control.
- Known problem: SD card logging is unreliable. The card often fails to initialize or read, and reading the data of one match takes 30 to 40 minutes.
- Known gap: the team lists fault detection as future work, for example keeping the robot usable after a motor drops offline.
- The team says PID control meets basic match needs, but wants a faster controller for better aim assist and power rune shooting.
- Gyroscope processing and the gimbal controller credit Wang Hongxi of Harbin Engineering University (`WangHongxi2001/RoboMaster-C-Board-INS-Example`). The power control strategy credits the Zhejiang University HelloWorld wiki.
- The README gives no wiring instructions, default tuning values or measured performance. The PDFs were not read for this note.
- License is GPL-3.0. The repository was created and last changed on 2023-09-14, so it is a one-time season release.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
