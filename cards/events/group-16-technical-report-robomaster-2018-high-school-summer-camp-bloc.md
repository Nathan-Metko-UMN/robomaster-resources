# Group 16 Technical Report, RoboMaster 2018 High School Summer Camp (block-stacking robot)

<!-- source: https://bbs.robomaster.com/article/5553 -->
<!-- section: events/rmyc -->
<!-- about: Brief 2018 high school summer camp report on a block-gripping mecanum robot, with dimensions and a fast route-planning method. -->

Short, partly unfinished report by student Group 16 at the 2018 RoboMaster high school summer camp. Their robot collects blocks and places them on a colored grid to score, and the report describes no shooter. Useful as a small example of a block-handling robot, not as a guide to RMUC or RMUL robots.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201902/26/195828dy5pcurbnr55zolc.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A-16%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5553) · 8 pages · Group 16, RoboMaster 2018 High School Summer Camp · 2018

## Key points

- Concept: a mecanum-wheel robot meant to drive over a one-block-high layer from any of its four sides, and to grip and store blocks inside its own body.
- Size: 685.78 mm long, 542.20 mm wide, 855.06 mm high, with 393.10 mm track width and 543.40 mm wheelbase. Block centers in the resource zone are 248.00 mm apart.
- Actuators: the report lists 240 W for the 3508 motor and 72 W for the 2006, each including its ESC. The gripper is pneumatic; the report lists a TN10*15 air cylinder and a solenoid valve switched by a relay.
- Lift: a limit switch stops the downward travel, because the belt would slip if the motor kept driving at the bottom.
- Chassis: the team expected mecanum wheel slip to bend straight runs in the autonomous period, so a gyroscope corrects heading and also controls turns.
- Electronics: motors run over CAN. An add-on controller board sends its data to the STM32 over UART, with a 50 ms communication interrupt time. In the second stage the gyroscope connects to the add-on board.
- Route planning: a dynamic programming method (plug DP) finds a path that links 16 colored cells and fills the map. The solver takes about 0.05 s, or about 0.25 s with UI input and output.
- Second stage: a greedy search picks the fortress position that adds the most points and recalculates whenever the map changes. The UI shows the operator which block color goes in each cell.
- Results and gaps: one mechanism both grips blocks and takes castles apart, but storing and castle building are slow. Control parameters, problems met, test history and appendix still hold only template instructions, so there are no PID values.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Requirements, design ideas and key techniques |
| 2 | Mechanical modules: gripper, drive, outer structure |
| 3 | CAN and UART communication |
| 4 | Servo, solenoid valve, limit switch and gyroscope; algorithm flowchart |
| 5 | Route-planning method explained |
| 6-7 | UI design, motor power, dimensions, solver timing, strengths and weaknesses |
| 8 | Closing remarks from the report template |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
