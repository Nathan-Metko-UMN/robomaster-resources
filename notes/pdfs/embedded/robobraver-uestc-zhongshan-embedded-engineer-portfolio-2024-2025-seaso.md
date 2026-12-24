# RoboBraver (UESTC Zhongshan) embedded engineer portfolio, 2024-2025 seasons

<!-- source: https://bbs.robomaster.com/wiki/91166/814308 -->
<!-- section: embedded/robot-code -->
<!-- about: Embedded engineer's portfolio on swerve control, quaternion attitude, dart tension control, a digital supercapacitor controller and IMU-based fire control. -->

Personal portfolio by an embedded control member of RoboBraver, shared for RM Award 2025. It covers five projects from the 2024 and 2025 seasons: infantry chassis and attitude, dart launcher, digital supercapacitor controller, swerve rewrite, and IMU-based fire control. Mostly narrative, with videos.

[Chinese Word file](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/afd8bf0318c34ef6bf14384dba1280e71762239855302/%E8%AE%B8%E5%8D%9A-%E4%BD%9C%E5%93%81%E9%9B%86.docx) · [Forum post](https://bbs.robomaster.com/wiki/91166/814308) · RoboBraver, University of Electronic Science and Technology of China, Zhongshan Institute · 2025

## Key points

- Spinning while driving was jerky because spin speed used fixed, overly high levels. A ramp function that continuously shares output between spin and translation smoothed it and also let the robot cross uneven ground while spinning.
- Euler-angle integration was replaced by quaternion attitude on the BMI088, so one IMU serves both gimbal axes instead of two. Filtering the gyro data before the solver cut drift to a reported 0.1-0.4 degrees in 10 minutes.
- Too much accelerometer weight made the attitude estimate pitch forward while driving. Separating gravity from motion acceleration removed the error and allowed a higher accelerometer weight.
- Dart launcher: the tension sensor updates at only 40 Hz against a 1000 Hz control loop. The fix was a third PID loop on tension, with P scheduled from a linear fit made in Matlab. A second linear fit corrects the tilted yaw axis against the camera.
- Supercapacitor board: STM32G474 four-switch bidirectional converter using HRTIM and hardware-triggered ADC sampling. The author reports 97% conversion efficiency (goal was 95%) and no failures at the 2025 University League and regional.
- Current loop tuning: integral-only control, as open-source notes suggested, oscillated by about 0.1. Tuning P first under an output limit, then adding I with integral separation, brought steady-state error to about 0.01.
- The supercapacitor board blew up after several ramp jumps. Causes: a sign error in the energy recovery code, and an ideal diode that blocked recoil energy from flowing back. Removing the diode fixed it in later heavy testing.
- The swerve solver now uses real wheel positions and rigid-body motion (v = omega x r) with speed normalization. A tunable linear correction handles the remaining drift when driving straight at high spin speed.
- Aging GM6020 encoders caused false wheel reversals. The fix wraps angle error to +/-4096 counts and adds a dead zone, direction memory and Schmitt-trigger style hysteresis to the shortest-angle choice.
- When leaving spin mode, the chassis may now align its rear to the gimbal if that follows its current rotation, rather than braking and reversing. The author reports about 0.3 V less loss per switch.
- Fuzzy PID lesson: filtering the error signal made the chassis sluggish. Smoothing or rate-limiting only the P adjustment, and softening the rule table, worked better.
- Fire control detects target changes from jumps in the gimbal's own IMU rate, then applies fitted feedforward for four target motion states. Claimed result: 76% hits at 5 m on targets above 0.4 r/s, with 50 rounds fired in 7.66 s.

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
