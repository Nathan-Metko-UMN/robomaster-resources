# Group 15 technical report: block-grabbing robot, RM2018 high school summer camp

<!-- source: https://bbs.robomaster.com/article/5553 -->
<!-- section: events/rmyc -->
<!-- about: High school camp group report on a block-gripping robot: three gripper versions, a parallelogram lift, cascaded PID and vision options tried. -->

Short report by an eight-person student group at the RM2018 high school summer camp. Their robot picked up building blocks and joined them into castles for points. The task was specific to the camp, not a RMUC or RMUL match, so only the gripper, lift and motor control lessons carry over.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201902/26/195816xfsj3evkkryockro.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A-15%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5553) · 13 pages · Group 15, RM2018 high school summer camp · 2018

## Key points

- Gripper v1.0 pulled blocks in with two rows of three friction wheel sets, each side driven by an M2006 motor through bevel gears. Parallelogram linkages on both sides, each moved by an MG995 servo, carried the gripper.
- A lead screw lift was considered and dropped because the screw's lead was too small, which made lifting too slow. The parallelogram lift was kept because it was fast and stable.
- v2.0 added rubber bands to offset gravity on the lift, moved the wheel intake to belt drive, and used composite material to cut weight. Storage was reduced to a single block after the slide-rail magazine proved unstable.
- v2.1 removed the friction wheels: the belts slipped out of position at high speed and the wheels stopped turning properly. A plain clamp with anti-slip pads inside tested as more stable.
- The chassis used four M3508 motors with C620 ESCs on mecanum wheels, each under speed PID. The plan was automatic control to reduce operator workload, with a manual mode kept as a fallback.
- Two M3508 motors drove the lift directly, so holding height took high current and made PID tuning harder. The fix was cascaded PID, position loop feeding speed loop. Tuning began on one unloaded motor, then was repeated on the robot, raising P and D and narrowing in by bisection.
- Route planning was treated as a dynamic programming problem. Each state is stored as a 9-digit base-5 number plus connectivity, with memory allocated only for states that occur. The text gives theory only, with no code or test results.
- For block detection they listed HSV color thresholding as the current method. Haar cascades adapted poorly and YOLO was too slow, so both were dropped. Locating blocks by their bottom edge from a front camera was unstable and hard to filter; the other option listed was the block center seen from above.
- The group rated efficiency as medium and said the robot missed its goals. Repeated mechanical redesigns left it unstable and needing long repairs, which they blamed on unresolved disagreements and weak teamwork.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Task analysis and goals for each subsystem |
| 4-6 | Gripper, lift and storage versions v1.0 to v2.1 |
| 7-9 | Control topology, motors and PID design |
| 11 | Path planning algorithm theory and start of the vision approach |
| 12 | Block detection and positioning options |
| 12-13 | PID tuning process, results and team reflections |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
