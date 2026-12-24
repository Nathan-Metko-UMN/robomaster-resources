# Group 5 technical report, block-matching challenge, RoboMaster 2018 high school winter camp

<!-- source: https://bbs.robomaster.com/article/5962 -->
<!-- section: events/rmyc -->
<!-- about: High school camp report on a block-moving robot: genetic algorithm routing, an L-shaped servo arm, and why its glued mount failed in matches. -->

Short report by a student group at the RoboMaster 2018 high school winter camp on a robot that moves 20 cm blocks in a matching-game challenge ("Lianliankan"). It is an old camp task, not a RMUC or RMUL robot; the value is in the mistakes the group admits.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/26/155722jls4s1ay7lss8ccc.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%EF%BC%88%E6%8C%91%E6%88%98%E8%B5%9B%EF%BC%89-%E8%BF%9E%E8%BF%9E%E7%9C%8B-5%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5962) · 5 pages · Group 5, RoboMaster 2018 high school winter camp · 2018

## Key points

- The group reused its battle robot: it kept the chassis, removed the shooter and magazine, and moved the camera to the rear.
- Route planning was treated as a traveling salesman problem. They used a genetic algorithm with selection, crossover and mutation, plus a reversal step to converge faster. They claim near-optimal routes in very little time but give no timings.
- A gripper was rejected because the blocks were too heavy for the servo torque and the robot would exceed the size limit. Lifting was judged unnecessary, since pushing was enough.
- The final design is an L-shaped rod on a Makeblock servo that hooks into the block's groove, while structures on both sides of the body keep the block from drifting.
- Tests led to three fixes: a small acrylic plate on the rod that pushes on the lower part of the block to stop it tipping, short side rods as left and right limits, and sandpaper on the front contact face for grip.
- On the real field a long arm knocked other blocks out of place, so they shortened it.
- The main failure was the arm mount. With no suitable servo horn or mounting holes, they used hot glue and zip ties. In matches the servo spun freely and the arm dragged on the ground, so the operator pushed blocks with the rear of the robot.
- The algorithm malfunctioned in the first match and was improved for the second; the arm was unreliable in both. Their lesson is to test much more before competing.
- They criticize the supplied camp code for tight coupling and poor handling of globals. They say disabling the gimbal thread affected a motor current function that did not check feeder motor initialization, and a main controller burned out.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Task needs, plan and schedule |
| 2 | Genetic algorithm and the arm options compared |
| 2-3 | Prototype tests and design changes |
| 3-4 | Field testing and match failures |
| 4-5 | Lessons learned and criticism of the supplied code and parts |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
