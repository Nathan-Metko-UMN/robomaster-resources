# Dart System Technical Report, Fengbao (Storm) team, North China Inst. of Sci. & Tech., RM2025

<!-- source: https://bbs.robomaster.com/article/716349 -->
<!-- section: mechanical/dart -->
<!-- about: Report on a 2025 elastic-band dart launcher and a camera-guided dart costing about 300 yuan, with parts, control method, test problems and lessons. -->

Open-source report from July 2025 on the team's dart launcher and camera-guided dart for the RMUC 2025 season, with a look back at its 2023 and 2024 launchers. Damage values and target rules are those of 2025, so check the current manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/ccda003923d14783979197bd31223c4e1753969412599/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A.pdf) · [Forum post](https://bbs.robomaster.com/article/716349) · 39 pages · Fengbao (Storm), North China Institute of Science and Technology · 2025

## Key points

- Launcher history: 2023 used friction wheels with yaw, pitch and speed all adjustable, which made tuning slow. From 2024 pitch was fixed, so only yaw and launch speed are tuned. 2025 moved from friction wheels to extension springs, then to elastic bands with a robot arm that loads the darts.
- Launch speed is found by bisection between 1 and 100 m/s, with MATLAB-style code printed in the report. Inputs: 0.135 kg dart, 35 degree launch angle, target 25.6 m away and 1.15 m high. Air drag equations are given, but the printed loop uses constant horizontal speed.
- The team tried two open-source guided dart layouts: powered with internal fins (from Dalian UT) and unpowered with external fins (from NUAA, Nanjing). Both could correct about 1 m sideways. Short of time, it kept the unpowered one: cheaper, simpler and easier to control, but it turns less well and cannot make up lost range.
- The finals version added large X-shaped main wings. With too little wing area the dart holds its attitude but keeps a sideslip angle and its path does not change; too much area adds drag and may leave it short of the target.
- Regional version cost about 300 yuan per dart, about 250 of it electronics, not counting the trigger device. Parts: STM32F405 for control, STM32H750 running OpenMV firmware, OV5640 autofocus camera, JY62 IMU, four DG4.3 mini servos and a 7.4 V 380 mAh battery.
- Vision mistook a curtain and the R logo on the dart gate for the guide light, and detection range was short. Moving to an OpenMV Plus board (200 yuan) gave a higher frame rate and detected green spots with 3 to 4 times fewer pixels. The later dart is split into control, vision, power and data link modules.
- Dart firmware is bare metal with interrupts, not an RTOS. After launch is sensed by accelerometer, it first stabilizes roll, then estimates target direction from the guide light with a PnP-style method. Cascaded PID (angle outside, angular rate inside) drives the fins, with feedforward against the aerodynamic restoring moment.
- A wireless DAPLink with serial port gives about 15 m of live data for PID tuning, and plots show a weak and an overshooting rate loop. Wireless debugging is banned in matches, so the module connects by a flat cable that is unplugged without shifting the center of mass.
- Launcher safety: photoelectric sensors, encoders and microswitches confirm that each motion has finished. The team once released the slide before a clamp had returned and shattered the slide. Motor temperature is also monitored because stalls and noise can cause overheating.
- Result: an appendix says a guided dart hit the randomly moving target on May 17, 2025, at the regional, and claims it as the first such hit in RoboMaster. The team still missed direct entry to the national finals. In 2024 its unguided darts went 4 for 4 on the base target in a test before the repechage.
- Admitted failures: the launcher was finished just before the event, the regional guided dart body was only designed from late April, and just three darts were reliable when a match needs four. The loading arm's yaw drift stopped launches and broke darts. The appendix says guidance was used to hide weak planning and testing.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | 2025 dart rules and history of dart designs |
| 4-10 | Launcher mechanics and 2023 to 2025 versions |
| 10-13 | Launcher hardware, software and safety checks |
| 13-14 | Launch speed model and bisection code |
| 15-18 | Guided dart layouts, comparison and wing design |
| 18-24 | Dart electronics, parts and prices, vision board, data link |
| 24-26 | Dart firmware, self-test and flight sequence |
| 26-29 | Cascaded PID, tuning plots and feedforward |
| 29-31 | Guide light detection and false detections |
| 32-35 | Iteration log, 2024 tuning board, problems and fixes |
| 36-37 | Staffing by phase and references |
| 38-39 | Appendix: account of the last weeks before the regional |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
