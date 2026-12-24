# Auto-Aim System Design, Harbin Engineering University (Chuangmeng Zhiyi), 2021 season

<!-- source: https://github.com/QHaoooLG/Robomaster_QIQI -->
<!-- section: vision/auto-aim -->
<!-- about: Full auto-aim design from a 2021 Harbin Engineering University team: plate detection, attitude and target Kalman filters, ballistics, gimbal control and hit rates. -->

Technical write-up (v1.7, December 2021) by an embedded control member of the Harbin Engineering University team. It covers the auto-aim used in 2021 on every shooting robot except the drone, from detection to gimbal control. Later seasons changed rules and robots, so check its assumptions.

[Chinese PDF](https://raw.githubusercontent.com/QHaoooLG/Robomaster_QIQI/resource/RoboMaster%E6%9C%BA%E5%99%A8%E4%BA%BA%E5%A4%A7%E8%B5%9B%E5%88%9B%E6%A2%A6%E4%B9%8B%E7%BF%BC%E6%88%98%E9%98%9F%E8%87%AA%E7%9E%84%E7%B3%BB%E7%BB%9F%E8%AE%BE%E8%AE%A1%281%29%281%29.pdf) · [Repo](https://github.com/QHaoooLG/Robomaster_QIQI) · 22 pages · Chuangmeng Zhiyi, Harbin Engineering University · 2021

## Key points

- Work split: a mini PC finds the armor plate with OpenCV and PnP, then sends camera-frame coordinates over serial. A RoboMaster C board (STM32F407, BMI088 IMU) does attitude estimation, target tracking, ballistics and GM6020 gimbal control.
- Light bar detection subtracts the green channel from the team-color channel to reject white light, then thresholds, finds contours and fits rotated rectangles. Pairs are filtered by angle difference, squareness, spacing and length ratio.
- Gimbal attitude uses a Kalman filter whose state holds the quaternion and the gravity direction. Estimated gravity corrects the quaternion through a constraint update, which reduces errors from motion acceleration. Gravity cannot correct yaw, so yaw is deliberately left out of that correction.
- Accelerometer trust is adaptive: measurement noise stays at its base value when the robot is not maneuvering, rises when measurement and estimate disagree, and becomes infinite in hard maneuvers.
- The target tracker is a constant-velocity Kalman filter in the inertial frame, chosen for its low computing load. It runs at 1 kHz while vision delivers about 300 Hz, so cycles without a new vision result only predict.
- Time alignment matters: image capture takes 3 ms and detection plus solving 1 to 3 ms. The board looks up the stored quaternion from the matching moment before converting target coordinates to the inertial frame.
- A chi-square test detects a switch to another plate and resets the filter. Recoil shake on rolling shutter cameras can blur light bars and make distance jump closer, so the test uses only angles, not distance.
- Ballistics assume 15 to 30 m/s muzzle speed and horizontal drag proportional to speed squared. Newton iteration gives flight time, which sets how far ahead to aim; an iterative pitch correction handles drop. The author admits larger errors at steep upward angles.
- Gimbal control cascades angle PD, speed PI and current PI loops. A chassis-mounted IMU feeds a compensator meant to cancel chassis rotation, and speed-loop feedforward improves response.
- Test results: 55 hits from 57 shots (96.49%) on a robot moving at constant speed, and 115 of 165 (69.7%) on two hand-held plates moved irregularly with target switches. The text gives no test distance or target speed.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Version history and author's foreword |
| 2-3 | Approach and system structure |
| 4-5 | Light bar detection, plate matching, PnP |
| 6-8 | Frames, quaternion model, adaptive accelerometer noise |
| 8-11 | Constrained Kalman filter and update flowchart |
| 12-14 | Target motion filter, time alignment, measurement noise |
| 14-16 | Chi-square test for target switches |
| 16-17 | Ballistic model and drop compensation |
| 18-19 | Gimbal motor model and cascade control |
| 20-21 | Hit rate tests |
| 22 | References, including the author's Kalman filter C code |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
