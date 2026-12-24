# PnP and Kalman Filter Tutorial for RoboMaster Auto-Aim (October 2025)

<!-- source: https://github.com/yyyyymzzzzz/Kalman-Filter-Tutorial -->
<!-- section: vision/prediction-ballistics -->
<!-- about: Beginner tutorial on PnP, Kalman filter and EKF math for auto-aim, with Q and R tuning advice and a 14-value whole-robot state vector. -->

A 14-page beginner tutorial dated 18 October 2025 on the math behind auto-aim: PnP, the Kalman filter and the extended Kalman filter (EKF). It comes from a GitHub repository that also has fill-in-the-blank code exercises on tracking an armor plate in 2D. No team is named.

[Chinese PDF](https://raw.githubusercontent.com/yyyyymzzzzz/Kalman-Filter-Tutorial/main/Kalman-Filter-Tutorial.pdf) · [Repo](https://github.com/yyyyymzzzzz/Kalman-Filter-Tutorial) · 14 pages · 2026

## Key points

- Splits auto-aim into three parts: perception (one industrial camera fixed to an IMU, a neural network for plate corners and number, then PnP), prediction (filter plus motion model) and fire control (when to shoot). Only the first two are taught.
- PnP needs the four plate corners in pixels, their fixed 3D positions on the plate in meters, and the camera matrix and distortion coefficients from a one-time calibration. OpenCV's cv::solvePnP does the solving.
- Trust the PnP translation more than its rotation: with only four coplanar points, the rotation result can be poor, while the position is usually more reliable.
- Two reasons not to aim at raw PnP output: corner noise makes the gimbal shake, and processing delay means the target has already moved. A moving average does not work well on moving targets.
- The Kalman gain is derived twice: first by fusing a barometer and an ultrasonic height reading in one dimension, then in full matrix form by minimizing the trace of the covariance. The first version is the easier way in.
- Tuning R (measurement noise): a larger R lowers the gain, so output is smoother but reacts more slowly to new measurements.
- Tuning Q (process noise): a larger Q raises the gain, so the filter reacts faster to sudden target motion but jitters more.
- The EKF is explained with a radar tracking an aircraft by range and bearing, including the full 2x4 Jacobian. The residual uses the nonlinear function itself; the Jacobian is used only for covariance and gain. It can diverge on strongly nonlinear systems.
- For spinning targets it tracks the whole robot, not single plates. The 14-value EKF state holds center position, velocity and acceleration in x and y, yaw and yaw rate, plus height, vertical speed and radius for two plate types.
- Limits: the whole-robot section is about one page. It gives no motion or measurement equations, no Q or R values and no test results. UKF, CKF and adaptive filters are only named.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Parts of an auto-aim system |
| 2-4 | PnP: inputs, coordinate frames, camera model |
| 4-5 | OpenCV solvePnP and its outputs |
| 5-6 | Why filter, and the main ideas in plain terms |
| 6-7 | One-dimensional sensor fusion example |
| 7-8 | State and measurement equations, covariance |
| 8-9 | The five Kalman filter equations |
| 9-10 | Derivation of the optimal gain |
| 10-11 | Tuning Q and R |
| 11-13 | EKF with the radar example and Jacobian |
| 13-14 | Whole-robot model and 14-value state vector |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
