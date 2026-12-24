# Group 13 technical report, RoboMaster 2019 high school winter camp

<!-- source: https://bbs.robomaster.com/article/5654 -->
<!-- section: events/rmyc -->
<!-- about: Short 2019 high school camp report on a block-grabbing robot and a cube-scanning robot, with frank notes on what failed. -->

Two-page report by Group 13 of the RoboMaster 2019 high school winter camp on a block-grabbing robot and a cube-scanning "decoding" robot. It is old and covers a camp-only task, not RMUC or RMUL, so its value is mostly in the lessons.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201903/15/165732g4nun84yyvvbnqoz.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A-13%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5654) · 2 pages · Group 13, RoboMaster 2019 high school winter camp · 2019

## Key points

- The job was split between two robots: one grabs and stores blocks, the other (the decoding robot) turns a block so that all 6 faces can be scanned.
- The decoding robot uses four acrylic plates turned by a 3510 motor to show the four side faces, plus a pneumatic flip for the remaining ones.
- The gripper arm follows an educational robot car design. 3D-printed studded pads add friction so blocks do not slip, and a ramp with a servo-driven flap stores blocks.
- Firmware is built on the HAL library with FreeRTOS. Motor drivers were ported from official code, while the position and speed PID loops were written by the team.
- A 433 wireless serial module links the embedded controller to the PC side, and the Manifold 2 onboard computer on the robot talks to the main controller over serial.
- The path planner runs SPFA (a shortest-path algorithm) once per revolving-door state and keeps the best route. The team claims optimal paths only when a route crosses a single door.
- Block visiting order comes from comparing all permutations, but uncertain grab times make the result only approximate.
- Results were mixed: modules and communication worked, but autonomous navigation did not run at the match, for reasons the team could not identify. The decoding robot underperformed because it was too complex and building the grabbing robot used up too much time.
- The coprocessor burned out during the project. The team warns to cut power before unplugging a motor power cable, or the board will burn.
- Other advice: get low-level communication working before handling message content, tune P first and then slowly add I and D, and finish a simple working robot before trying novel mechanisms.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Task analysis, required techniques, and the design of each module |
| 2 | Theory, build and test steps, results, and lessons learned |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
