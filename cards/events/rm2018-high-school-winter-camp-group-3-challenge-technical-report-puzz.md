# RM2018 High School Winter Camp, Group 3: Challenge Technical Report (Puzzle Robots)

<!-- source: https://bbs.robomaster.com/article/5962 -->
<!-- section: events/rmyc -->
<!-- about: High school winter camp report on a lead-screw gantry that solves a sliding puzzle and a block-carrying robot, with search algorithm notes and CAN motor lessons. -->

Report by a seven-person high school group at the RoboMaster 2018 winter camp. They built two machines in about two days: a block-carrying robot for a matching task and a gantry that solves a sliding-block puzzle. The tasks were camp-only, so nothing here maps to RMUC or RMUL rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/26/155652yuj7jnn2mbl7hj24.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%EF%BC%88%E6%8C%91%E6%88%98%E8%B5%9B%EF%BC%89-3%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5962) · 13 pages · RM2018 High School Winter Camp, Group 3 · 2018

## Key points

- Sliding-puzzle machine: a layered gantry inspired by 3D printers. Lead screws driven by stepper motors move the X and Y axes, and a servo on the Y slider presses a friction tip onto the puzzle blocks.
- Lead screws were a forced choice because no timing belt pulleys were available. The team found them slower than belts, but precise and self-locking under outside force.
- The X axis carries the weight, so it has two smooth rods beside the screw; the lightly loaded Y axis has one. Lesson: a lead screw should not carry load, because it bends and may eventually break.
- The first friction tip did not grip well enough. A rubber pad with grooves cut into it, mounted on a thin aluminum strip, fixed the problem.
- Block-carrying robot: the infantry gripper from the earlier match was too small. They redesigned the claw instead of the oversized chassis, using a screw drive for high clamping force so blocks stay put while the chassis turns.
- A planned pitch axis on the claw, driven by a 3508 motor, never worked. The embedded member had no CAN experience and could not drive the 3508 over CAN or PWM; the 2006 claw motor ran only after adapting existing feeder wheel code. One member later judged the pitch axis unnecessary.
- Puzzle solver: depth-first search was too slow, so they moved to breadth-first search with each board state stored in one unsigned 64-bit integer for duplicate checks. Later versions also counted arm travel, not just the number of moves.
- Matching-task planner: plain depth-first search was too slow and simple pruning gave unstable run times, so they split the route into segments and accepted a good route over a guaranteed best one.
- Admitted mistakes: a data input bug set back the match run, some machined parts did not fit because of careless design work, and the mechanical group did not learn early that CAN motor control was missing.
- Members' advice: review designs several times before machining, develop code and mechanics in parallel, and use the time just before a match for fine tuning, not large changes.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Task analysis, division of work, block-carrying robot plan |
| 3 | Sliding-puzzle gantry concept and solver idea |
| 4 | Early tests of both machines |
| 5-6 | Claw redesign, route planner versions, gantry and stepper details |
| 7 | Puzzle solver versions and the CAN motor failure |
| 8 | Integration between algorithm, mechanical and embedded work |
| 8-10 | Technical lessons from each member |
| 11-13 | Personal reflections and camp feedback |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
