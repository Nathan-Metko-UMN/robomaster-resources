# RM2018 High School Summer Camp Group 8 technical report: block-grabbing robot

<!-- source: https://bbs.robomaster.com/article/5553 -->
<!-- section: events/rmyc -->
<!-- about: Summer camp report on a 15-motor block-handling robot, with mechanism choices, motor list, match scores and a frank account of overcomplexity. -->

A 16-page wrap-up report from July 2018 by Group 8 of the RoboMaster high school summer camp in Shenzhen. Their robot picked up, stored and stacked toy blocks. The game was specific to that camp, so its strategy does not carry over to RMUC or RMUL.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201902/26/194410txfermmt00rdefzl.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A-8%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5553) · 16 pages · RM2018 High School Summer Camp, Group 8 · 2018

## Key points

- The match had two phases: linking forts, where grabbing and release speed mattered more than precision, then attack and defense, where blocks had to be grabbed precisely to build or tear down forts. The group designed different mechanisms for each phase.
- Main mechanisms: a rack-and-pinion lift and extension on drawer slides, a rotating parallel-linkage claw, a chain-leveled swing arm with a servo clamp, and a track conveyor feeding a curved storage chute at the tail.
- Rubber bands on the claw linkage offset part of its load. On the swing arm, a chain between a fixed and a rolling sprocket keeps the clamp level as the arm turns.
- The robot used 15 motors: 3508s for the chassis (4), lift (2) and extension (1), and 2006s for the claw, tracks, friction wheels and swing arm. Most mechanisms ran PID speed plus position loops; the chassis and claw grip ran speed only.
- The lift and extension assembly weighed about 26.83 kg, so two synchronized 3508s were chosen for the lift. The claw and swing arm got 2006 motors instead of servos because of the shaft load.
- One battery drained too fast and could not supply enough power for 15 motors, so the group moved to a two-battery setup.
- Eight infrared sensors along the conveyor located blocks so the tracks could correct their position. Touch switches zeroed the lift and extension at startup, which the semi-automatic pick and place routines depended on.
- The warm-up match exposed tight slide spacing that made block storage unusable, an oversized chassis, and mecanum wheels slipping from an off-center weight. The group widened the slide gap from 312 to 412 mm, cut robot width from 580 to 482 mm, and added the swing arm for faster pickup.
- Scores were 59, 166 and 167 over three rounds, three points short of the second stage. Vision alignment and a laser helped in round three, but an automation fault left the claw moving out of control.
- The group's own verdict: too many complex systems for their time and skill, clearances too tight in CAD, and automation that failed in matches after passing tests. They advise finishing a simple, workable design first.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Game analysis and list of techniques |
| 3-6 | Mechanisms: lift, claw, conveyor, swing arm, storage chute |
| 7-8 | Wiring and embedded task split |
| 9-11 | Design changes, motor choice, battery and stress check |
| 11-12 | Motor and control table, sensors, semi-automatic routines |
| 12-13 | Build schedule, warm-up match problems and fixes |
| 13-15 | Match results and self-critique |
| 15-16 | Appendix list and personal reflections |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
