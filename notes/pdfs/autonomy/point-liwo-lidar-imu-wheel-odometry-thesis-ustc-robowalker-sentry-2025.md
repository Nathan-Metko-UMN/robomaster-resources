# Point-LIWO: LiDAR-IMU-wheel odometry thesis, USTC RoboWalker sentry, 2025

<!-- source: https://bbs.robomaster.com/article/803727 -->
<!-- section: autonomy/localization-mapping -->
<!-- about: Thesis on fusing LiDAR, IMU and wheel speed for sentry localization, with slip handling, chassis observer math and tests on an RM2025 field. -->

Bachelor thesis (June 2025) from the University of Science and Technology of China, released with the RoboWalker team's RM2025 sentry open-source package. It extends Point-LIO with batched LiDAR updates and wheel speed fusion, tested on a small robot with two swerve and two omni wheels.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/f1836e9857fd4b289033b8d927308b751756104901825/Batch-LIWO.pdf) · [Forum post](https://bbs.robomaster.com/article/803727) · 43 pages · RoboWalker, University of Science and Technology of China · 2025

## Key points

- Instead of updating the filter for every LiDAR point as Point-LIO does, it groups about 1 ms of points, undistorts them to the last point's time, and does one update. This gives up to 1000 Hz output, and residuals from several planes average out noise and bad points.
- Claimed load: 80,000 points/s in a 20 m x 40 m scene on one thread of an Intel 1240P at about 50% thread time. The author puts this at roughly 100 times Point-LIO's point throughput, since Point-LIO needs heavy extra downsampling to stay real time.
- The filter is a tightly coupled EKF with a 24-dimension state that includes angular rate and acceleration. Each IMU channel is dropped when it reaches 95% of sensor range, so impacts and vibration do not corrupt the estimate.
- Wheel speed noise is not fixed. Four wheels give one more measurement than the three chassis speeds need, so the mismatch reveals slip. Covariance is set to k x residual + a constant, which lowers trust in the wheels when they slip.
- Wheel yaw rate is normally masked out so the angular estimate stays smooth. The wheel-to-IMU transform is calibrated beforehand, not estimated online, because online estimates were unstable in fast motion. Missing axes are filled with zero speed, which assumes the robot stays on the ground.
- The map uses iVox, simplified to a hash map of uniform voxels, chosen after comparison with ikd-Tree. Each point is matched to 5 neighbors within about 0.5 m; if they do not form a plane, the point is only added to the map.
- The chassis observer is a small Kalman filter for the embedded controller: 3 states (vx, vy, yaw rate), 4 wheel speeds as input. Process noise comes from maximum acceleration. The matrices for two swerve plus two omni wheels are written out and can be reused.
- On an RM2025 field built in Wuhan, LiDAR-inertial mode alone showed doubled walls after a 6 rad/s spin and thick walls after crossing the field and returning. With wheel speed added, a 10 cm wall stayed clear and the author reports under 2 cm error after about 100 m.
- Standing still at equal CPU use, position jitter fell from 2 cm (Point-LIO) to 5 mm, and speed jitter from 0.1 m/s with bias to under 0.004 m/s.
- Cold start while spinning at 10 rad/s with the LiDAR 25 cm off center (2.5 g on a 4 g accelerometer) still worked: height drift under 1 cm, yaw rate noise under 0.2 rad/s.
- Test robot: Livox MID360 with its 200 Hz IMU, Intel 1240P NUC, two STM32H723 boards, DJI Matrice 4D battery (up to 2 h), 460 x 550 mm chassis. A 0.5 m self-filter leaves almost no points in 500 mm tunnels, which is a main reason to add wheel speed.
- Limits: accuracy is judged from map quality and return to start, with no external ground truth reported, and Point-LIO is compared numerically only at standstill. The introduction mentions active wheel torque distribution and power control, but the text gives no design for them.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | English abstract |
| 8-9 | Motivation and limits of Point-LIO |
| 10-12 | Related work: LiDAR odometry, undistortion, IMU fusion |
| 13-14 | System overview, data queue, iVox map |
| 15-17 | Notation, state vector and motion model |
| 17-19 | Measurement models and slip-based wheel covariance |
| 19-24 | EKF propagation, residuals and update |
| 24-27 | Kinematics for two swerve plus two omni wheels |
| 27-29 | Embedded chassis observer and noise tuning |
| 30-31 | Test robot hardware and test conditions |
| 32-34 | RM2025 field mapping with and without wheel speed |
| 35-36 | Standstill comparison with Point-LIO |
| 37-38 | 10 rad/s spin test |
| 40-42 | References (mostly English papers) |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
