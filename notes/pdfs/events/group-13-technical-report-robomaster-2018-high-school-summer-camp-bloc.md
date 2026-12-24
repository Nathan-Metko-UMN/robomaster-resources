# Group 13 technical report, RoboMaster 2018 high school summer camp (block-stacking robot)

<!-- source: https://bbs.robomaster.com/article/5553 -->
<!-- section: events/rmyc -->
<!-- about: High school camp report on a block-handling robot: double pneumatic clamp, crank-slider lift, gyro heading hold and OpenMV line following. -->

A 15-page report by seven high school students at the RoboMaster 2018 summer camp on a four-wheel robot that grips, lifts and carries blocks. The game was specific to that camp, so its rules do not match RMUC or RMUL; the gripper, gyro heading hold and line-following ideas still carry over.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201902/26/195314c0erb8z0qqqcth8e.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A-13%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5553) · 15 pages · Group 13, RoboMaster 2018 high school summer camp · 2018

## Key points

- Gripper: two stacked pneumatic clamps driven by four air cylinders. The lower clamp squares up and holds the first block while the upper one grips the second block and lifts it off, so the robot can store and carry several blocks.
- Pneumatic clamps were chosen because block length and orientation do not affect the grip. The clamp shapes are staggered so the two layers do not collide, with contact area made as large as possible for friction.
- Lift: a two-motor crank-slider moves the clamps along guide rails. The heavy front end sagged and made travel rough, so they added a triangular brace with a longer lever arm.
- Fixes after testing: the fiberglass plate bent under cylinder force and loosened the grip, so POM blocks were added at the load points. The lower clamp hit the floor in the first warm-up match, so it was raised and lightened with cutouts.
- Heading hold: when no rotation is commanded, a PID on gyro yaw corrects drift caused by the four wheels speeding up and slowing down unevenly. The vx/vy command is also rotated by the yaw error so the robot keeps its direction.
- To limit gyro drift, the code takes a new reference angle every 500 loops, about 5 s at a 10 ms cycle. The lift uses a position PID that sets speed and a speed PID that sets motor current, and it slows near the bottom to avoid a crash.
- Vision plan: an OpenMV3 R2 follows black field lines using weighted image regions, spots crossings by a jump in blob area, and finds blocks by LAB color thresholds. It was meant to use a 15 s period when operators had no video.
- Path planning: a depth-first search with a C# interface links same-color castles on the grid map. Tests finished within the target time with or without O2 compiler optimization. Connectivity-state dynamic programming was dropped after about a day of study because the author had not mastered it.
- Admitted weak points: block storage was not planned at the start, and aligning blocks for stacking was slow and inaccurate, so they gave up stacking in matches. They also expected large vision errors from changing field light.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Needs analysis and overall concept |
| 1-3 | Path search program and operator interface |
| 4-5 | CAN/UART notes, clamp and lift design |
| 5-7 | Algorithm choice and run-time tests |
| 7-9 | Gyro heading hold code, explained step by step |
| 9-10 | Lift motor, solenoid valve and wiring |
| 11-13 | OpenMV line following and block detection |
| 13-14 | Load problems, design changes and results |
| 14-15 | Attachment list and member reflections |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
