# Group 4 challenge report: sliding-block puzzle machine, RM 2018 high school winter camp

<!-- source: https://bbs.robomaster.com/article/5962 -->
<!-- section: events/rmyc -->
<!-- about: High school camp report on an XY-axis puzzle-pushing machine with a breadth-first search solver, stepper driver lessons and teamwork notes. -->

A 12-page report by a high school group at the RoboMaster 2018 winter camp. They built an XY-axis machine that pushes the blocks of a Huarong Dao (Rush Hour style) puzzle, plus a solver for it. It is a camp task from 2018, not a RoboMaster match robot.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/26/155705fbdehwurcw4ywudh.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%EF%BC%88%E6%8C%91%E6%88%98%E8%B5%9B%EF%BC%89-4%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5962) · 12 pages · RM 2018 High School Winter Camp, Group 4 · 2018

## Key points

- Mechanism: a 3D-printer-style XY stage with stepper motors and belts. A screw set lower than the block height pushes the blocks. Suction cups or a gripper would have needed a Z axis with a servo, more wiring and more code.
- They also tried moving blocks with their camp match robot. It was hard to hold steady on such small parts and drifted off target, so they dropped the idea. A robot arm was rejected for time cost and poor agility.
- Solver: breadth-first search in Java. The 6x6 board is stored as one string, with a letter per block and '.' for empty cells. It beat array and class versions on memory and simple output, and solved in under 1000 ms.
- Fewest moves was not the fastest real solution, because the solver ignored the time the stage spends travelling. They wrote a second version that accounts for travel, but used the fewest-moves answer in the match because it was quicker to relay to the operator.
- Electrical lesson: the stepper driver did not recognize the 3.3 V high level from the RM main controller, so the motor could not reverse. The 5 V laser port could run only one stepper. A transistor level shift was suggested but not tried.
- Final control chain: PC keyboard, a Processing program, USB serial, Arduino, PWM to the stepper drivers. Speed and torque were set with switches on the driver board, tuned to rail friction without overheating the motors.
- Build fixes: the X belt was loose, and an added tensioning wheel caused too much friction, so they moved the pulley on the motor instead. The Y belt got a removable clamp plate, and a slot holds the puzzle base still.
- The team admits that poor early communication led the mechanical and embedded members to blame each other over gimbal tuning. A full meeting before stage two fixed the workflow, but lack of practice still hurt their match result.

## Where to look

| Pages | Topic |
|---|---|
| 1-3 | Task split, mechanism and controller options, solver approach |
| 4-6 | Java code excerpt for the breadth-first search |
| 7-8 | Rejected designs, 3.3 V driver problem, data structure choice |
| 8-9 | Belt fixes, puzzle base slot, control chain |
| 9-10 | Technical lessons on steppers and stability |
| 10-12 | Teamwork reflections and feedback on the camp |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
