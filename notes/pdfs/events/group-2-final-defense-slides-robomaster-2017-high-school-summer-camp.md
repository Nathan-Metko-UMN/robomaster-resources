# Group 2 final defense slides, RoboMaster 2017 high school summer camp

<!-- source: https://bbs.robomaster.com/article/5980 -->
<!-- section: events/rmyc -->
<!-- about: High school camp slides from 2017 on adding a pneumatic claw arm to a robot to collect projectiles from obstacle blocks. -->

Closing presentation by Group 2 of the RM2017 high school summer camp. They modified a robot to grab obstacle blocks, tip the projectiles inside into its magazine, then fight a match. It covers a 2017 camp task, gives no dimensions or PID values in its text, and several slides still hold unfilled template text.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/28/125724ttgfaw6awkwn6kkk.attach/%E7%AD%94%E8%BE%A9PPT-2%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5980) · 37 pages · Group 2, RM2017 high school summer camp · 2017

## Key points

- The task had two stages: collect projectiles held in obstacle blocks on the field, then use them in a tactical battle.
- Three concepts were compared: rail plus gripper (stable, but hard to build and program), rail plus ducted fan suction (fast, but equally hard and fragile), and a gripper arm (simple and practical).
- They chose the arm while accepting its drawbacks: slow operation, high demands on the operator, and little to set them apart, since many teams would pick the same idea.
- The claw is pneumatic, with a guide rail and toothed structure. One motor turns two carbon arms in sync to tip the block.
- Makeblock parts form a platform that doubles as the bumper and also fix the end of the arm. The magazine extension is acrylic, and the arm has a hard stop.
- Build order: MK I was a demo of bumper, arm and claw; MK II had finished parts, motor and arm mounts, and side armor extensions; MK III added the air cylinder, tubing, magazine extension and mostly finished code.
- Two flowcharts show the control logic: a chassis task with PID on chassis motion and the four wheels, and a gimbal task that also covers the feeder motor, arm motor angle and limits, and the solenoid valve output.

## Where to look

| Pages | Topic |
|---|---|
| 4 | Two-stage task goals |
| 5-8 | Three concepts compared and final choice |
| 13 | Modified parts list |
| 15 | MK I to MK III build stages |
| 16-19 | Claw, tipping arm, platform and magazine extension |
| 20-21 | Chassis and gimbal task flowcharts |
| 24-29 | What members learned |
| 32 | Partial schedule, 14-18 July |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
