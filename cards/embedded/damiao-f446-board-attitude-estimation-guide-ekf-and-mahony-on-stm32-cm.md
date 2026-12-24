# DAMIAO F446 board attitude estimation guide: EKF and Mahony on STM32 (cmjang, 2024)

<!-- source: https://github.com/cmjang/F4_IMU_Altitude_EKF_Mahony -->
<!-- section: embedded/state-estimation -->
<!-- about: Usage and porting notes for EKF and Mahony attitude estimation on the DAMIAO F446 board, with timings, startup stages and build fixes. -->

Short usage and porting guide for cmjang's open-source IMU firmware on the DAMIAO F446 controller board, dated February 2024. It runs a quaternion EKF ported from WangHongxi2001's RoboMaster C Board INS example next to a partly modified Mahony filter for comparison. No team is stated.

[Chinese PDF](https://raw.githubusercontent.com/cmjang/F4_IMU_Altitude_EKF_Mahony/main/%E8%AF%B7%E9%98%85%E8%AF%BB%E2%80%94%E5%A7%BF%E6%80%81%E8%A7%A3%E7%AE%97%E8%AF%B4%E6%98%8E%E4%B9%A6.pdf) · [Repo](https://github.com/cmjang/F4_IMU_Altitude_EKF_Mahony) · 7 pages

## Key points

- Speed: Mahony takes 1.33 us including quaternion-to-Euler conversion (a 520 ns figure is also given, but its wording is unclear); the EKF takes 145.46 us in total. The author says the Mahony timing is from a DAMIAO H723 board and that the F446 was not timed, so measure on your own board.
- Startup has three stages: heat the IMU to 40 deg C and wait until a counter confirms it is there, calibrate gyro zero offset (attitude_flag==1), then solve attitude (attitude_flag==2). Keep the board still during calibration.
- The heater PID was only roughly tuned. Different supply voltages may need different gains, so retune it in debug mode.
- The 'cheat' step drops small gyro[2] readings so yaw looks almost drift-free at rest. The author suggests removing it if your application has only slight angular rate changes.
- Build trap: separate AC5 and AC6 compiler projects are supplied. After regenerating the AC6 one in CubeMX, swap the FreeRTOS RVDS port files for the armgcc ones or it will not compile.
- Regenerating in CubeMX also requires deleting two project paths, otherwise the build fails with errors such as duplicate arm_math references. The extracted text does not name the paths, so check the PDF page. The author admits not knowing the cause.
- Files to port: Mahony needs only mahonyahrs.c/.h; the EKF needs the QuaternionEKF and kalman_filter .c/.h files, plus a user_malloc function, here a wrapper around FreeRTOS pvPortMalloc.
- On a non-ARM platform, replace arm_atan2_f32, the arm_mat_* matrix macros in kalman_filter.h, and the __sqrtf-based invSqrt. Mahony_invSqrt is supplied as a portable substitute.
- Reading results: Get_Pitch(), Get_Roll() and Get_Yaw() return the EKF angles, and the quaternion is in QEKF_INS.q. A thread in Algorithm.c sends live plots over USB CDC to the VOFA+ PC program (justfloat protocol). The text lists four channels; the sample code sends eight, including Mahony angles.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Code origin, AC5/AC6 build traps, Mahony timing |
| 2 | EKF timing and board purchase link |
| 3 | Heater control and temperature stage |
| 4 | Gyro calibration, yaw 'cheat', angle functions, VOFA+ setup |
| 5 | Plot channel code; files needed for porting |
| 6 | malloc wrapper, matrix macros, ARM DSP replacements |
| 7 | Portable inverse square root and Mahony angle code |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
