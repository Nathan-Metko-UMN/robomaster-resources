# Central South University FYT 2024 infantry technical report (balancing, swerve, omni)

<!-- source: https://bbs.robomaster.com/article/43412 -->
<!-- section: mechanical/balance-infantry -->
<!-- about: FYT's 2024 infantry report: wheel-legged balancing, swerve and omni robots, with LQR control, power control, supercapacitor, auto-aim and power rune details. -->

Technical report by team FYT of Central South University on its RMUC 2024 infantry robots: a wheel-legged balancing infantry, a four-wheel swerve infantry and an omni wheel infantry. It covers mechanics, hardware, control and vision. Limits and rune details follow 2024 rules, so check current ones.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/bbs-prod/a047210666c94cf7b8acd189e8712fac/RoboMaster2024FYT%E6%88%98%E9%98%9F%E6%9C%BA%E7%94%B2%E5%A4%A7%E5%B8%88%E8%B6%85%E7%BA%A7%E5%AF%B9%E6%8A%97%E8%B5%9B%E6%8A%80%E6%9C%AF%E6%96%B9%E6%A1%88.pdf) · [Forum post](https://bbs.robomaster.com/article/43412) · 95 pages · FYT, Central South University · 2024

## Key points

- Balancing infantry: 17.9 kg, 3.0 m/s top speed, 250 mm jump. Each side is a five-bar leg driven by two Unitree A1 joint motors, with an LK MF9025 as the wheel motor. The swerve robot is listed at 19.8 kg and 4 m/s, the omni robot at 17.8 kg and 3.2 m/s.
- Leg geometry came from a Matlab search for a near-linear link between joint angle and body height. Result: 61.04 mm driving link, 319.94 mm driven link, about 350 mm of travel. Leg links are 12 mm carbon fiber.
- Balance control is LQR plus virtual model control. The gain matrix is solved every 10 mm of leg length, then each element is fitted with a cubic so an STM32F407 can evaluate it. Example A, B, Q, R and K values are printed for a 208 mm leg.
- Extra PD/PID loops handle leg length, roll, leg split and yaw. Liftoff is flagged when wheel support force drops below about 10-15 N; most LQR gains are then zeroed so only the leg angle is held. Slip is flagged at a contact speed difference of 0.05-0.15 m/s.
- Chassis power control predicts each motor's draw from a fitted model credited to XJTLU, then scales motor outputs to stay under the limit. Straight-line error was within 5 W, but spinning fitted badly until a Kalman filter merged prediction and measurement.
- Supercapacitor bank: nine 60 F cells, about 1968 J. An STM32G474 runs the buck charger at about 95% efficiency, and an LM5122 boost stage holds the chassis at 26 V at about 96%. Flying capacitors balance the cells.
- Gimbal feedforward cut lag, but step targets from mouse or auto-aim input caused noise until the output was clamped and low-pass filtered. Auto-aim now sends absolute angles instead of errors, which lets embedded members spot vision faults.
- Auto-aim builds on the open-source rm-vision project: classic light-bar detection, a small CNN for digits, PnP refined by bundle adjustment, and an EKF. Claimed: 200 Hz, over 98% plate recognition near 3 m, over 70% hits on a target spinning at 3 rad/s.
- Power rune code uses classic image processing, five-point PnP and Ceres curve fitting on 50 samples, at about 10 ms per cycle. The team admits it is sensitive to same-color lights and that height compensation needs retuning after small distance changes.
- Logged faults include a feeder wheel running away because the board-to-board message rate was too high, a task that failed to start until the FreeRTOS heap was raised to 20480, and a balancing robot that flipped on a 42 mm projectile because the liftoff threshold was too low.

## Where to look

| Pages | Topic |
|---|---|
| 6-8 | Comparison of other teams' chassis, gimbals and balancing robots |
| 8-11 | Functions and core specs of the three infantry types |
| 12-18 | Balancing chassis: wheel and yaw axes, five-bar sizing, leg FEA |
| 19-22 | Mid-mounted magazine gimbal, feeder, part materials and processes |
| 23-26 | Supercapacitor boost, balancing and control circuits |
| 27-31 | Main controller board, robot wiring, chip selection |
| 32-47 | LQR modeling, Simulink tuning, leg kinematics, VMC, coding steps |
| 47-52 | Compensation loops, liftoff detection, jumping |
| 52-57 | Slip detection derivation and C code |
| 57-60 | Swerve kinematics and steering angle optimization |
| 60-64 | Motor-model power control |
| 64-68 | Gimbal software, feedforward, absolute-angle auto-aim |
| 69-75 | Auto-aim algorithms and performance |
| 75-89 | Power rune detection, prediction and aiming |
| 90-92 | Operator UI, version history, fault log |
| 94 | References, including open-source sources |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
