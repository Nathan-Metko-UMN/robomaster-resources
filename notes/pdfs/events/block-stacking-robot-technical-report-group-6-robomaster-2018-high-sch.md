# Block-Stacking Robot Technical Report, Group 6, RoboMaster 2018 High School Summer Camp

<!-- source: https://bbs.robomaster.com/article/5553 -->
<!-- section: events/rmyc -->
<!-- about: High school summer camp report on a 2018 block-gripping robot with a chain lift, servo gripper and lessons from a failed first design. -->

Short report by eight high school students on the robot they built at the RoboMaster 2018 summer camp. The task was moving colored blocks and building or dismantling "castles", not shooting, so it does not match any RMUC or RMUL rules. It is old and basic, useful mainly as a beginner example.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201902/26/194115p5ir3sda165312l9.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A-6%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5553) · 15 pages · RoboMaster 2018 High School Summer Camp, Group 6 · 2018

## Key points

- Task: two groups form an alliance. Stage one is picking up colored blocks and placing them in set positions; in stage two alliances take turns defending castles and taking them apart. L-shaped slots hold the blocks, so the robot must lift each block to free it.
- Lift: chain drive with 3508 motors, chosen over a timing belt because the team feared belt slip. Sprockets with mounting ears made assembly easier, and smooth guide shafts replaced a guide-wheel design that was too complex to install.
- Gripper: the first version used a lead screw to move a small friction pad. It worked in testing but failed on the field because the small pad left almost no room for alignment error.
- Redesign after the match: the group voted for a servo-driven gripper arm and a lower, smaller chassis. The old chassis was too high to grip blocks at the right place, and a badly angled image sensor had caused operator errors.
- The final gripper uses a servo and crank so it keeps torque once closed, with silicone on the side plates for friction. The team says operators no longer need precise alignment. A brushless motor with a small gear was also proposed because servos can stall, but it was not chosen.
- Control: ESCs talk to the main board over CAN. The code calls pid_init with 7000, 0, 10, 0, 0 for the left and right 3508 motors, without explaining each value. Gains were found by trial and error, without a mathematical model.
- Two operators share the robot: one drives the chassis, the other runs the lift and gripper.
- Planning software: depth-first search works out the links between castles, with a greedy method for planning. Input is typed in Excel and converted by Python. The team says harder graphs take a long time to solve.
- Admitted weakness: the horizontal arm only reaches the middle and upper part of a block, so the grip is a little unstable unless the block is pushed fully into the slot. They would add two brushless motors to rotate the arms.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Task, requirements and key techniques |
| 3-8 | Overall layout, chassis, lift and gripper design |
| 8-10 | Embedded control, PID tuning, hardware diagrams |
| 10 | Search algorithm and Excel input |
| 11-12 | Motor and servo choices, servo and PID code |
| 12-13 | Field failures, redesign, strengths and weaknesses |
| 14-15 | Reflections and appendix file names |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
