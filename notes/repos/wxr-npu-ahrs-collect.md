# AHRS_collect: attitude estimation code and notes (Mahony, Madgwick, PSINS, EKF)

<!-- source: https://github.com/wxr-npu/AHRS_collect -->
<!-- section: embedded/state-estimation -->
<!-- about: Collection of Mahony, Madgwick and PSINS attitude estimation code, two STM32 quaternion EKF projects including one for the RoboMaster C Board, and Chinese theory notes. -->

A collection by GitHub user wxr-npu of attitude estimation source code and Chinese study notes. It bundles Mahony and Madgwick filters in C, the PSINS C++ inertial navigation library, and two STM32 projects with quaternion EKF, one of them for the RoboMaster C Board. No robot, team or season is named.

[Repository](https://github.com/wxr-npu/AHRS_collect) · C · license: not stated · last change 2026-05-04

## What you need

- RoboMaster C Board (STM32F407IGHx) for the INS example
- STM32F4 board with IMU for the EKF and Mahony project; its file list includes a BMI088 driver
- Keil MDK with Arm Compiler 5 or 6 (AC5 and AC6 project versions)
- STM32CubeMX, to regenerate project code
- ARM DSP library
- FreeRTOS (the EKF example allocates memory with `pvPortMalloc`)
- VOFA PC plotting tool, for data sent over USB CDC
- C++ compiler for PSINS (PC, ARM or STM32)

## Where things are

| Path | What is there |
|---|---|
| [`RoboMaster-C-Board-INS-Example-master-0113/`](https://github.com/wxr-npu/AHRS_collect/tree/master/RoboMaster-C-Board-INS-Example-master-0113) | Quaternion EKF example for the RoboMaster C Board: README.md, README.pdf, CubeMX .ioc file, Src, Bsp, Components and MDK-ARM. About 1100 entries. |
| [`F4_IMU_Altitude_EKF_Mahony-main-0113/`](https://github.com/wxr-npu/AHRS_collect/tree/master/F4_IMU_Altitude_EKF_Mahony-main-0113) | STM32 project with both quaternion EKF and Mahony, AC5 and AC6 versions, Readme.md and a PDF guide to attitude estimation. About 1681 entries. |
| [`MahonyAHRS/`](https://github.com/wxr-npu/AHRS_collect/tree/master/MahonyAHRS) | `MahonyAHRS.c` and `MahonyAHRS.h`: quaternion update from gyro and accelerometer, Euler angles, fast inverse square root. |
| [`MadgwickAHRS/`](https://github.com/wxr-npu/AHRS_collect/tree/master/MadgwickAHRS) | `MadgwickAHRS.c` and `MadgwickAHRS.h`: Madgwick filter for an IMU with optional magnetometer. |
| [`psins/`](https://github.com/wxr-npu/AHRS_collect/tree/master/psins) | `PSINS_readme.md`, `Main_SinsGps.cpp` and a PowerPoint file about the code. |
| `psins/PSINSCore/` | Core of the PSINS library: `PSINS.h`, `PSINS.cpp`, `KFApp.h`, `KFApp.cpp`. The README also names `PSINS C++ readme.md` here as the API and class guide. |
| `psins/Demo/` | `PSINS_Demo.cpp` and `PSINS_Demo.h`: example processing flow. |
| `psins/Data/` | MATLAB scripts, including board test, demo figure and SINS/GNSS trajectory scripts. |
| `psins/Uart/` | `SerialPort.cpp`, `SerialPort.h` and a Windows serial debugging tool (.exe). |
| [`doc/`](https://github.com/wxr-npu/AHRS_collect/tree/master/doc) | Word documents on Kalman filtering, east-north-up attitude angles, inertial navigation formulas and magnetometer calibration, plus a three-part quaternion attitude guide. |

## Good to know

- The README gives no build, flash or wiring steps. Look in the README files and PDFs inside the two STM32 project folders.
- The C Board EKF state holds the attitude quaternion plus x and y gyro bias. The README lists no z-axis (yaw) bias state.
- Both EKF projects use a chi-square test and adapt to measurements to limit errors from motion acceleration. The C Board example also has divergence protection and a fading factor that keeps the bias covariance from shrinking too far.
- The F4 project includes Mahony as a lighter option. The README says the example code shows how to switch between it and the EKF, or run both in parallel.
- The F4 project also has PID control of IMU heating to hold a constant temperature, and sends data over USB CDC to VOFA for plotting.
- To port the F4 project, supply the ARM DSP functions and a memory allocator. After regenerating with CubeMX, check file paths and compiler-specific code, because the AC5 and AC6 versions differ.
- PSINS covers strapdown inertial navigation, Kalman filtering and alignment. The macro `PSINS_MATRIX_MAX_DIM` limits memory and computation, and file read and replay allow offline checks.
- The README mentions timing measurements and optimization notes for the F4 project on H7 and H4 chips but gives no figures. It also gives no accuracy or drift results.
- No license is stated for the collection. The two STM32 folder names look like downloaded copies of other repositories, so check the original sources for license terms and newer versions.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
