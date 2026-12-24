# Group 7 Project Presentation Slides, RoboMaster 2019 High School Winter Camp

<!-- source: https://bbs.robomaster.com/article/5652 -->
<!-- section: events/rmyc -->
<!-- about: 2019 high school winter camp slides on a cube-collecting engineer robot, a belt-driven cube scanner, line following and grid navigation. -->

Project presentation by student Group 7 at the RoboMaster 2019 high school winter camp. It covers an engineer robot that collects cubes and a machine that scans them. The camp had its own game, so the task does not match RMUC or RMUL, and the content is dated.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201903/15/141112qsxel29tjs15wlsx.attach/%E7%AD%94%E8%BE%A9PPT-7%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5652) · 29 pages · Group 7, RoboMaster 2019 High School Winter Camp · 2019

## Key points

- Cube scanner: three parallel timing belts, under 60 mm wide in total, carry 50 mm cubes. Gaps between the belts leave room for a flipping arm, and a 3508 motor reverses the belts quickly to eject finished cubes.
- The flipping arm pivots on a smooth shaft. A photoelectric sensor on the arm triggers the flip only once the cube has climbed far enough, so each flip turns exactly one face.
- Cubes slipped on the smooth belts and did not always climb onto the arm. Small patches of 3M tape on the belts fixed this, and stopping the belt under PID control during a flip greatly raised the success rate.
- A servo swings the camera to look down, left and right. Four faces are read during flipping and the last two from the sides. Clear acrylic side plates let in ambient light, so no fill light was needed.
- Screw heads on the acrylic plates got in the way of the cubes, so the plates were glued to the 3D-printed parts instead. A microswitch and lever let the operator start the scanner with a tap of the robot arm.
- The engineer robot has a custom square chassis with guide rollers so it does not jam against walls, a double gripper, and a raised chassis that clears obstacles and leaves room for the RFID reader.
- Line following began with four pairs of infrared sensors plus a gyro. Sensors were damaged in a chassis swap and spares ran out, so the team moved to 7 grayscale sensors: 5 for line correction, 2 for locating intersections.
- Navigation ran on a DJI Manifold 1 and sent paths to an STM32 over UART. The team tried Floyd, SPFA and a dynamic-tree method. The last version (4.1) uses A*, which can wait or loop until a rotating door changes state, and adds a time margin for uneven speed.
- Route planning: fetch the key first, then always go to the nearest spot that may hold a cube. It is simple, but late targets can be far apart. When two robots meet, that edge is temporarily deleted in one direction to force a new route.
- Cube color detection is simple: stop at a fixed point using the line, crop the image, convert to HSV, then count red and blue pixels.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Division of work |
| 3-7 | Engineer robot: chassis, RFID mount, double gripper, guide rollers |
| 8-12 | Cube scanner mechanism and fixes |
| 13-14 | Embedded topics and 360-degree servo problems |
| 15-16 | Line following: infrared version and 7-sensor layout |
| 18-19 | Control system structure of both machines |
| 20-21 | PID on the chassis and belts |
| 22-23 | UART link between Manifold 1 and STM32, backup control |
| 25-26 | Navigation algorithm versions and complexity |
| 27-28 | Route planning options and handling robots that meet |
| 29 | Red and blue cube detection |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
