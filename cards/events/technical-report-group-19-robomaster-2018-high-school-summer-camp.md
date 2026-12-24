# Technical Report, Group 19, RoboMaster 2018 High School Summer Camp

<!-- source: https://bbs.robomaster.com/article/5553 -->
<!-- section: events/rmyc -->
<!-- about: High school summer camp group's report on a small brick-collecting robot, with lift sizing, a CAN timing bug and a depth-first search puzzle solver. -->

Short 11-page report by a high school student group at the RM2018 summer camp. It covers a robot that collected toy bricks and built a castle, plus a path-filling puzzle solver. The camp had its own tasks, so little carries over to current RoboMaster rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201902/26/200328k5lyycugzyy5hghy.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A-19%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5553) · 11 pages · Group 19, RM2018 High School Summer Camp · 2018

## Key points

- The first robot grabbed 5 bricks sideways per layer and stacked 3 layers, 15 bricks in total, using linkages and a winch lift. It came out far too large, and the group took it apart the day before the warm-up match.
- The second robot split the job: a claw that places one brick at a time for building, and a rear track with friction wheels that sucks in and raises bricks quickly.
- The second chassis was made as small as possible to slip through gaps in the resource zone: 452 mm wheelbase and 360 mm track width.
- The lift is a parallelogram linkage, so the claw stays parallel to the chassis as it rises. The group rates it among the most stable and efficient lifts.
- Lift sizing: one M3508 at 3 N·m, a lift arm of about 200 mm and a center of mass about 180 mm out. The report gives 13.7 N, or about 1.7 kg, and judges the mechanism lighter than that. Check the math before reusing it: 13.7 N is really about 1.4 kg.
- The rear collector relied on many 3D-printed parts, and problems with them meant it was never finished. A substitute collector was built hours before the match, and the claw, though stable in tests, never competed.
- Early versions used too many motors for one CAN bus, so the group ran CAN1 and CAN2 together and moved many mechanisms to servos. The final match robot needed only two M2006 friction wheel motors besides driving.
- A color sensor lit an RGB light in front of the video link camera, so the operator could tell where bricks sat in spots the camera could not see.
- Three working firmware versions suddenly failed, with the CAN2 M3508 current-send function taking 101 ms. Adding osDelay(3) before the task's while(1) loop fixed it; the root cause was never found.
- The puzzle, linking 16 points while filling the map, was solved by depth-first search in about 70 lines of C++, taking 0.02-0.3 s. The Qt interface still had an unsolved file bug: output of 49 or more characters came out garbled, and the group suspected file encoding.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Requirements, control layout and techniques used |
| 2-5 | Overall design, mechanical modules and work split |
| 5-7 | Embedded control: tasks, L298N driver, CAN2 and the delay bug |
| 7-10 | Path-filling algorithm, output and Qt interface |
| 10-11 | Lift sizing, chassis dimensions, results and mistakes |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
