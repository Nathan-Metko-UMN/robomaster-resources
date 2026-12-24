# Technical report, Group 5, RM2018 high school summer camp: block-stacking robot

<!-- source: https://bbs.robomaster.com/article/5553 -->
<!-- section: events/rmyc -->
<!-- about: High school summer camp report on a block-stacking robot with a clamp, suction cups and belt storage, including build mistakes and path search code. -->

Ten-page report by Group 5 of the 2018 RoboMaster high school summer camp on a robot that picks up, stores and stacks blocks. The camp had its own task, not RMUC or RMUL rules, so only the general mechanism and control lessons carry over.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201902/26/193341mdllhx0rallqh708.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A-5%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5553) · 10 pages · Group 5, RM2018 high school summer camp · 2018

## Key points

- Four pickup concepts were compared: clamp plus conveyor with suction cups, friction wheel intake, a rotating disc with two clamps, and a wedge with friction wheels. The clamp and conveyor won on ease of build, stability and practicality.
- The robot uses one battery, one main controller and six M3508 motors: four for the chassis, one for the front clamp arm and one for the suction cup lift. Two metal-gear servos open and close the clamp through linkages.
- The suction system has a vacuum pump, one direct-acting main solenoid valve and four small branch valves. Closing unused cups raises suction on the rest, and the air path still works, more weakly, if all branch valves fail.
- Storage is a custom timing belt driven by an M2006, with a ramp that guides blocks into place. It holds only 4 blocks, which the team lists as a weakness.
- Belt friction was too low to straighten misaligned blocks as planned. The fix was an aiming aid on the clamp, so blocks are aligned during pickup instead.
- Position mechanisms use nested loops: angle error sets a target speed, and speed error sets motor current. The suction cup joint switches between 0 and 90 degrees this way.
- Full manual control caused too many operator errors, so the team moved to one-key sequences such as grab, store and return. Basic manual keys stayed as a backup.
- Limit switch inputs floated because the switches were wired with two wires and the board had no built-in pull-down resistor. Soldering on a resistor fixed it.
- Mechanical mistakes admitted: too few timing pulleys ordered, solenoid valves that did not suit a vacuum pump, a belt cut too long that needed a tensioner, a keyway in the belt motor mount that left the motor loose, and many lightening holes, some only 3 mm, that made machining slow or impossible.
- The path program uses depth-first search to connect color pairs and fill an 8x8 grid, with 81 pairing cases in separate threads. Random tests finished within 1 s; the team says a plug DP (state-compression) method would be faster.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Task analysis, four concepts, overall design |
| 2 | Suction, storage and video link layout |
| 2-4 | Assembly and module drawings |
| 5 | Embedded control, search algorithm and UI |
| 6 | Mistakes, fixes and testing |
| 7 | Self-evaluation |
| 7-8 | Member reflections |
| 9-10 | C++ source for the path search |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
