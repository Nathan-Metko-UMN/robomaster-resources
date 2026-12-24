# DynamicsX (Guangdong University of Technology) suspension simulator, report excerpt, RM2020

<!-- source: https://bbs.robomaster.com/article/7175 -->
<!-- section: mechanical/chassis -->
<!-- about: How DynamicsX simulated infantry suspension in C++ for RM2020, with the closed-loop shock workaround and pass criteria for drops, steps, jumps and braking. -->

Chapter 4 of the 2020 technical report by team DynamicsX, Guangdong University of Technology. It explains their own rigid-body simulator for tuning infantry suspension and gives six virtual tests with pass criteria. The terrain targets come from the 2020 field, so check them against current rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202003/22/234809irzn55dofnv0csod.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%E8%8A%82%E9%80%89.pdf) · [Forum post](https://bbs.robomaster.com/article/7175) · 15 pages · DynamicsX, Guangdong University of Technology · 2020

## Key points

- Why they built it: most teams tuned suspension on real robots or with simple statics and part-level FEA, and the few ramp-jump simulations ignored suspension. The 2020 field had varied terrain, so suspension and whole-robot inertia mattered more.
- The robot is modeled as a floating base, like a quadruped, not a fixed arm: 9 rigid bodies and 14 degrees of freedom (6 for chassis pose, 4 for suspension joints, 4 for wheels).
- Key trick, called Fake Suspension: arm, chassis and shock form a closed loop that standard open-chain algorithms cannot handle. They remove the shock and put an ideal actuator at the arm pivot that outputs the torque the shock would have made.
- The shock model covers free length, travel, preload, spring stiffness and damping, plus arm geometry. Travel limits are imitated with very high proportional and derivative gains that act like a collision at the end stops.
- Motor behavior is modeled too: the actual torque can differ from the commanded torque, based on flux linkage, pole pairs and reduction ratio. Body inertias are taken from SolidWorks.
- Written in C++ with Eigen, with ROS rviz and rqt_plot for viewing. With Ofast on a Ryzen 3700X and a 0.00001 s step, it runs slightly faster than real time. Code: https://github.com/QiayuanLiao/rm_suspension
- Drop test from 0.5 m: the spring must stay within its compression range, the body may rebound only once before settling, and the chassis must not hit the ground.
- Step descent at various speeds: springs must not bottom out, the chassis must not get stuck, wheels must not bounce off the ground after the rear lands, and pitch must not oscillate strongly.
- Braking from top speed: nose-dive under 0.03 rad in X and roll under 0.05 rad in Y, with the chassis returning to level afterward.
- Ramp jump: keep peak pitch as small as possible and find the speed range that suits each parameter set. Diagonal climb: all four wheels must stay on the ground, judged from spring compression.
- Parameter effects are coupled and hard to summarize, so they suggest simulating hundreds of parameter sets and building the best one. The single-parameter conclusions rely on an appendix that is not in this excerpt, and no comparison with a real robot is shown.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Motivation, features and simulated scenarios |
| 2 | Simulation flow chart |
| 3-4 | Floating-base dynamics theory |
| 4-6 | Fake Suspension method, tree structure and shock equations |
| 7 | Motor model, software, speed and code link |
| 8 | Body coordinate frames and SolidWorks inertia |
| 9 | 0.5 m drop test |
| 10 | Step descent test |
| 11 | Ramp jump test |
| 12-13 | Braking tests in X and Y |
| 14 | Diagonal slope test |
| 15 | Parameter analysis and conclusions |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
