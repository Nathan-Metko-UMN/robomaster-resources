# Group 1 technical report: Lego block robot, RM2018 high school summer camp (third place)

<!-- source: https://bbs.robomaster.com/article/5550 -->
<!-- section: events/rmyc -->
<!-- about: Report on a 2018 high school camp robot that collects, stores and places Lego blocks, with intake, magazine and lift design and match failures. -->

Technical report by Group 1 (third place) of the RoboMaster 2018 high school summer camp, posted February 2019. Their robot picks up, stores and places Lego blocks to build roads and castles. The game is not a standard RoboMaster match, so mainly the mechanism ideas are reusable.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201902/26/123801d9aou10i1oa1evi1.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A-1.pdf) · [Forum post](https://bbs.robomaster.com/article/5550) · 13 pages · Group 1, RM2018 High School Summer Camp · 2018

## Key points

- Strategy: lay as much road as possible in stage one. In stage two, pull off whole castles or reinforce their own. They skipped taking castles apart because stuck blocks are hard to separate, which would need an extra clamp for few points.
- Intake: two GM3510 motors run at a set current and drive six wheels by timing belt. The front pair is mecanum to get blocks over the angle iron at the resource zone, the middle pair is rubber friction wheels, and the inner pair is omni so blocks can still move vertically.
- The claw is opened and closed by an air cylinder with a solenoid valve, because it needs high force and only two positions. It also grips castles so the lift can carry them.
- The magazine holds 5 blocks, stacked diagonally with each offset by half a stud so they do not lock together. Storing them end to end would have made it over 1 m long.
- A linkage drives a one-way carriage that drops below a block and lifts it. A separate clamp holds the second block during release so it does not stick to the bottom one.
- Auto loading: a rear ultrasonic sensor triggers the lift cycle when a block is under 50 mm from the back plate. The V key switches between manual and auto, and the mode shows in the client's custom data.
- The whole intake and magazine rides on drawer slides, raised by one 3508 P19 motor through a timing belt. Default height is about 1 cm above the floor to clear angle iron.
- Chassis: kept small for agility and built around the other mechanisms, with a simple frame of POM plate and extrusion to save space while staying strong.
- Torque check: one 2006 P36 motor gives about 1.1 kgf of continuous lift at the linkage's worst position. They judged this enough, but noted a 3508 or two 2006 motors might be needed.
- Failures: practice went well, but in matches many sheet-cut parts had deformed from long use, so blocks jammed in the magazine or failed to enter it. The last match had no fault, but an operator mistake put the robot out after one minute.
- A path search program fills the grid and links the castles by shortest routes for stage one. For stage two it ranks the links by length, so the operator builds castles on the longest first. They report a result within 5 seconds.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Task analysis, strategy, intake and lift controls |
| 2 | Release, pneumatics and emergency reset controls |
| 3 | Intake wheels and air cylinder claw |
| 4 | Magazine, lifting linkage and block clamp |
| 5 | Lift with drawer slides and timing belt |
| 6 | Chassis frame and motor torque check |
| 7 | Results, failures and algorithm run time |
| 13 | Path search flowchart |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
