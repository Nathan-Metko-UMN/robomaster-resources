# RPS swerve infantry technical report, China University of Petroleum (East China), RM2023

<!-- source: https://bbs.robomaster.com/article/9422 -->
<!-- section: mechanical/infantry -->
<!-- about: RM2023 swerve infantry report from team RPS covering the shooter model, supercapacitor control, Kalman gimbal aiming, YOLOX auto-aim, test data, faults and costs. -->

Full technical report by team RPS on its RMUC 2023 swerve infantry: mechanics, own electronics, firmware, vision, tests, costs and a frank review. Published August 2023; the 30 m/s muzzle speed limit and power rune details are from that season, so check current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202309/08/211042w2q8tp8ke8vkzoko.attach/%E4%B8%AD%E5%9B%BD%E7%9F%B3%E6%B2%B9%E5%A4%A7%E5%AD%A6%EF%BC%88%E5%8D%8E%E4%B8%9C%EF%BC%89RPS%E6%88%98%E9%98%9F%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%EF%BC%88%E6%AD%A5%E5%85%B5%EF%BC%89.pdf) · [Forum post](https://bbs.robomaster.com/article/9422) · 61 pages · RPS, China University of Petroleum (East China) · 2023

## Key points

- The robot is 22.3 kg and 539 x 539 x 490 mm, with a listed top speed of 3.4 m/s. Four M3508 drive the wheels, four GM6020 steer them, and two more GM6020 move yaw and pitch. Each wheel has its own MacPherson-type suspension, with geometry tuned in MATLAB.
- Shooter finding: heavier friction wheels (more inertia) that lose less than 200 rpm kept muzzle speed variation under 0.2 m/s in their experiments. They favor low wheel speed so the projectile reaches wheel speed before leaving. U-groove bearings center the projectile before the barrel.
- Spread was tested with 200 rounds per run at about 7.5 m on a roughly A4 target, speed set to 27 m/s. Speed ranged over 24.5 to 29.2 m/s in April, 25.9 to 29 in late May and 25.9 to 29.2 in a third test. The team links tighter speed to a tighter group, which ended up within a small armor plate.
- Ramp jump check: about 0.35 m drop and 0.3 s in the air give roughly 58.8 kg m/s at landing, just above the 57.6 they credit to eight 1 N/mm springs. They say the excess wears out the dampers and chose 1.5x thicker spring wire, about 5x stiffer. Recheck the math before reuse.
- The supercapacitor bank is nine 3 V 50 F cells in series, about 2025 J, with a TL431 circuit limiting each cell to 2.8 V. The report derives the PI gains for an inner current loop (20 kHz control) and an outer voltage loop step by step.
- Vision data arrives at 50 Hz but the gimbal loop runs at 500 Hz, which made aiming jerky. A Kalman filter predicts between vision frames, filling the data to 1000 Hz, and its speed estimate feeds forward into the speed loop. The full derivation and Q/R tuning advice are included.
- Auto-aim uses a YOLOX-based network that finds the four light bar corners, with input cut to 418 x 418 and 10 classes, at about 120 fps on a Jetson Xavier NX. Weak points: distant targets are often missed and labeling takes a lot of work.
- Triggering the camera from the main controller aligned images with gyro data, and multithreading raised the loop from 60 to about 120 fps. Hit rate on fast targets rose from 60 to 80% at 1 m, 40 to 65% at 4 m and 20 to 40% at 6 m. Spinning targets stayed a weakness.
- The power rune code uses HSV color separation, PnP, an extended Kalman filter and Runge-Kutta trajectory solving, with detection at about 140 fps. It hit the rune almost every time in practice but never in a match: the robot burned out during warm-up.
- Chassis power is modeled from motor speed and current with coefficients fitted by test, then wheel speed commands are scaled to stay under the power limit. A soft start cut power wasted on wheel slip.
- Admitted faults: the gimbal was not balanced, so the yaw motor ran hot; the pitch motor also overheated; suspension loads were uneven and parts broke; yaw wiring space was still tight. Strengths were a low center of gravity, stable jumps and faster spinning.
- Cost: each new robot took 22,240 yuan against a 20,000 plan, and one refurbishment took 2,000. The total for three new and one refurbished was 68,720 yuan. The overrun was mostly motors and electronics, so they advise budgeting 12,000 yuan per robot for that part.

## Where to look

| Pages | Topic |
|---|---|
| 4-6 | Design goals, comparison with other teams, core specs |
| 6-8 | Chassis, yaw and pitch axes, shooter, wiring layout |
| 9-14 | Friction wheel and projectile dynamics model |
| 14-16 | Pitch spring balancing with MATLAB code |
| 16-18 | ANSYS friction wheel stress simulation |
| 19-21 | Main controller circuits: reset, power, CAN |
| 21-27 | Supercapacitor converter and PI loop design |
| 28-29 | Capacitor board, power distribution board, chip choices |
| 31-34 | Swerve kinematics and onboard computer link |
| 35-38 | Kalman filter derivation and gimbal use |
| 39-40 | Chassis power limit model |
| 43-47 | Armor plate detection network |
| 47-51 | Target prediction, hardware trigger, hit rate table |
| 51-53 | Power rune detection and aiming |
| 54-58 | Spread and ramp jump tests, version log, fixed problems |
| 59-60 | Post-season review and costs |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
