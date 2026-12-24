# RM2016 Summer Camp Group 5 embedded report: drone claw and toy-grabbing ground robot

<!-- source: https://bbs.robomaster.com/article/2784 -->
<!-- section: embedded/robot-code -->
<!-- about: 2016 summer camp report with code for an Arduino drone claw and a mecanum robot that grabs toys using a simple state machine. -->

Embedded report by Group 5 of the 2016 RoboMaster university summer camp, with code listings for a drone claw controller and a mecanum ground robot that grabs toys and hands them to the drone. The task was specific to that camp, not a RMUC or RMUL match, so treat it as an old worked example.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201609/22/121231ca8ua06x86369wqu.attach/RM2016Camp%E7%AC%AC%E4%BA%94%E7%BB%84%E5%B5%8C%E5%85%A5%E5%BC%8F%E8%AE%BE%E8%AE%A1%E8%B5%84%E6%96%99%20-%20%E5%89%AF%E6%9C%AC.pdf) · [Forum post](https://bbs.robomaster.com/article/2784) · 25 pages · RM2016 Summer Camp Group 5 · 2016

## Key points

- Drone claw controller: an Arduino Nano on a homemade servo board with up to 10 PWM outputs and a 22.4 V to 5 V regulator, so it runs straight from the drone's supply. The task needed two claws with two standard servos each.
- Claw protocol: one byte over serial at 115200 baud. The high four bits are the claw number and the low four bits are 0 for close or 1 for open; the board echoes each valid command. Angles come from lookup tables with offsets for mechanical error.
- Ground robot: four mecanum wheels on EC60 brushless motors with encoders, built from Makeblock parts. Position comes from wheel odometry; inverse kinematics and an error controller drive the chassis to a target pose.
- Grabber: 4 degrees of freedom. An RM6025 direct-drive motor turns yaw 0-180 degrees, one high-torque servo lifts the arm 0-180 degrees, two standard servos set the wrist and two more close the claw.
- Navigation follows a preset list of poses (7 in the sample) along a path that avoids the moving baskets. A point counts as reached only after more than 50 consecutive checks within 0.01 on x, y and yaw.
- Grab and handover is an 11-step state machine in which each step changes only one of yaw, pitch, claw or lift. The forearm is slaved to the upper arm to keep the claw level, which removes one variable.
- Check the code before reuse. Every state also advances on a 2-5 s timeout, even if its sensor condition was never met, and the listing mixes the names STATE_NUM and STAGE_NUM, so it will not compile as printed.
- Lesson: encoder and mecanum odometry alone was often inaccurate, worst in yaw. Fusing a gyroscope improved it enough to roughly meet the target; no error figures are given.
- Admitted mistake: uneven task assignment delayed hardware assembly, which then held up the software. The ground robot did not have all its planned functions working before the competition.

## Where to look

| Pages | Topic |
|---|---|
| 1-3 | Drone claw controller: requirements, hardware, software flow |
| 4-7 | Arduino claw code |
| 7-8 | Ground robot tasks, overall design, homemade main board |
| 8-15 | Yaw, arm, wrist, claw, storage lift, limit switches, ultrasonic sensors |
| 15-16 | Point-by-point navigation method |
| 16-18 | 11-step grab and handover state machine with transition conditions |
| 18-20 | Navigation code |
| 20-25 | State machine code |
| 25 | Summary and lessons |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
