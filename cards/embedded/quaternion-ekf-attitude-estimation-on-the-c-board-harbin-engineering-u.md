# Quaternion EKF attitude estimation on the C board, Harbin Engineering University (2022)

<!-- source: https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example -->
<!-- section: embedded/state-estimation -->
<!-- about: Explains a quaternion EKF for the RoboMaster C board that estimates gyro bias and rejects accelerometer data during hard motion. -->

A 6-page algorithm README, dated August 2022, for an open-source C project that estimates robot attitude from the IMU on the RoboMaster C board. Written by a member of the Harbin Engineering University team (Chuangmeng Zhiyi). It does not depend on season rules.

[Chinese PDF](https://raw.githubusercontent.com/WangHongxi2001/RoboMaster-C-Board-INS-Example/master/README.pdf) · [Repo](https://github.com/WangHongxi2001/RoboMaster-C-Board-INS-Example) · 6 pages · Harbin Engineering University, Chuangmeng Zhiyi · 2022

## Key points

- The filter is an extended Kalman filter in C on an STM32F4. Gyro data drives the prediction; accelerometer data corrects attitude and estimates gyro bias. The project builds with Keil MDK5 or a Makefile, and includes an Ozone debug file (std.jdebug).
- The state is the attitude quaternion plus gyro bias. Bias on the axis that normally points up is left out, because gravity gives almost no information about rotation around it.
- Gravity cannot correct yaw. The filter therefore masks the accelerometer correction so it cannot disturb heading. The mask acts on the correction, not on the Kalman gain, to keep the state variance from diverging badly.
- A chi-square test on the accelerometer residual rejects bad data. If a jump or collision pushes the result over the threshold, the filter skips the correction and only predicts for that cycle.
- Divergence protection: if the robot is judged stationary but fails the chi-square test more than 50 times, ConvergeFlag goes to 0 and corrections are forced. It returns to 1 once the test value falls below a threshold.
- Readings that pass the test but with a large value get a reduced Kalman gain, scaled by how close they are to the threshold. The bias correction per update is also limited, to prevent sudden jumps.
- A constant fading factor, applied only to the gyro bias part of the covariance, stops the filter from becoming overconfident. It can then keep following slow bias changes, such as those caused by temperature.
- In a stationary test, the author reports that the filter found the gyro bias after power-on and gave unbiased pitch and roll. A Mahony filter without bias compensation showed an offset.
- The motion test was shaking the IMU by hand, then holding it still and watching the angles settle, with Mahony plotted for comparison. The author had no attitude reference, claims only that the chi-square test partly suppresses motion errors, and gives no error figures in the text.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Hardware, toolchain, algorithm overview, quaternion basics |
| 2 | State vector, process model, measurement model |
| 3 | Yaw masking, chi-square test, divergence protection, adaptive gain |
| 4 | Bias correction limit, fading factor, update flowchart, bias convergence plot |
| 5 | Stationary comparison with Mahony, hand-shaking test |
| 6 | Plot legend and conclusion |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
