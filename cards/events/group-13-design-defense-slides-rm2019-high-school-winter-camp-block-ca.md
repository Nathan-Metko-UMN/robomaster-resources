# Group 13 design defense slides, RM2019 high school winter camp (block-carrying robots)

<!-- source: https://bbs.robomaster.com/article/5654 -->
<!-- section: events/rmyc -->
<!-- about: Slides from a 2019 high school winter camp group on block-handling robots, serial links and SPFA route planning. -->

Defense slides by Group 13 of the 2019 RoboMaster high school winter camp. They cover a block-collecting robot, a block-flipping and scanning robot, and semi-automatic route planning. The task was specific to that camp, not RMUC or RMUL, so only the general methods carry over.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201903/15/165732g9iz7o9e8ufobe83.attach/%E7%AD%94%E8%BE%A9PPT-13%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5654) · 22 pages · Group 13, RM2019 high school winter camp · 2019

## Key points

- Task: follow black lines on the field, pick up and store blocks, pass revolving doors, avoid the opponent and walls, then place each block so that all 6 faces can be scanned.
- Collector robot: a GM3508 motor lifts the arm and a servo opens the gripper. 3D-printed bumps on the gripper add friction so blocks do not slip.
- Block storage is a ramp closed by a servo-driven stop plate; opening the plate lets the blocks slide out. The team redesigned the chassis because the official one had no place for the RFID reader.
- Scanning robot: an acrylic ramp positions the block, a pneumatic mechanism flips it, and a tipping motion like a garbage truck throws it out after scanning.
- Embedded control: position-loop PID for the arm, PWM for the gripper servo, one-button grab and place, and 8 infrared sensors for line following. Position comes from the optical sensors plus RFID.
- Links: a 433 MHz wireless serial module to the PC and USB-to-serial to the Manifold 2. The Manifold link uses fixed-length packets because its serial port cannot run at a high message rate.
- A coprocessor shared a synchronized 128-byte array with the main controller over an 11-wire parallel bus (8 data, 1 flag, 1 enable, 1 read/write). The team admits the coprocessor later burned out.
- Route planning runs SPFA (a shortest-path algorithm) once for each revolving-door state and keeps the best route. Doors are map nodes, so waiting time is easy to compute. Cost covers straight, sideways and direction-change time.
- After a rule change limited manual time, they went semi-automatic: software plans the route, and the operator grabs blocks and reports finds with one key. Block positions are symmetric, so finding an enemy block helps locate their own. The robot waits 3 s at each possible block position for the operator.
- Collision handling: the operator flags a likely crash, and the planner marks the link to the next point as blocked for 5 s, then restores it.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Task breakdown |
| 6 | Collector robot design |
| 7 | Block-flipping robot design |
| 8-10 | Mechanical design pages (almost no text) |
| 11 | Embedded functions |
| 12-15 | Communication links and data formats |
| 16-17 | Map model and SPFA route planning |
| 18-20 | Rule change and semi-automatic strategy |
| 21 | Program flowchart |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
