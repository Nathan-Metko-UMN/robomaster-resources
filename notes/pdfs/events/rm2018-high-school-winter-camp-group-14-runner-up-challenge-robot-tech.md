# RM2018 High School Winter Camp, Group 14 (runner-up): challenge robot technical report

<!-- source: https://bbs.robomaster.com/article/5961 -->
<!-- section: events/rmyc -->
<!-- about: High school winter camp report on a pneumatic block-grabbing robot built in about a day, with cylinder sizes, failures and path search choices. -->

Short report by Group 14, runner-up at the RoboMaster 2018 high school winter camp, on a pneumatic robot that grabs and moves obstacle blocks in a tile-matching task. It is old, and the task is specific to the camp, not a RMUC or RMUL match. Text only in the extract we read.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/26/152142zl3lgzscjjhrcch6.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%EF%BC%88%E6%8C%91%E6%88%98%E8%B5%9B%EF%BC%89-14%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5961) · 8 pages · Group 14, RM2018 High School Winter Camp · 2018

## Key points

- The group had about 24 hours to build. It planned to do both tasks, tile matching and a sliding-block puzzle, but dropped the puzzle when the first stage went badly.
- The gripper goes inside the hollow cylinder of an obstacle block and pushes outward to hold it. It uses a 16 mm bore, 60 mm stroke air cylinder, with a hard stop keeping actual travel under 50 mm (the report prints 50 m).
- The lift is a plain vertical design, chosen over X-shaped, triangular and parallelogram linkages because of cylinder choice and time. It uses two 16 mm bore cylinders, first 250 mm stroke, then 150 mm after leaks.
- Two cylinders lifting together did not move in step until throttle valves were added to match their stroke times.
- Air comes from two 2.5 L bottles. The gripper worked from 0.08 to 0.7 MPa in tests, and a fill at 0.7 MPa gave up to about 40 grabs. An onboard pump was dropped because the main board could not supply enough current.
- A damaged piston let air pass between the two ports of a cylinder, and the group links this to scoring 0 in its first match. Its lesson: check every part before assembly and test each module alone before system control.
- Copper standoffs holding the arm bent when it shook, so the group replaced them with aluminum square tube and nylon rope.
- For path choice, a globally optimal plan could include long early moves and the robot could not finish in time. The group switched to a greedy search that picks the nearest of 8 directions and widens the search if nothing connects.
- At first the program printed only the next target coordinates, which operators found hard to use. Adding the current position and clearer text helped. Operators lined up on blocks with a laser crosshair.
- The group says it was the only one with pneumatics and the only one to grab a block in the first stage. It admits the robot worked slowly and relied on stability instead.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Task choice, time limit and algorithm choice |
| 2-3 | Lift, gripper and pneumatic design; greedy and BFS search ideas |
| 3-4 | Cylinder sizes, pressure range and air bottle volume |
| 4-5 | Tests, cylinder failure, fixes, operator output and valve wiring |
| 6 | List of technical lessons |
| 7-8 | Personal reflections; strengths and weaknesses at the end of page 8 |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
