# Group 6 technical report, RM2019 high school winter camp: maze engineer and cube-decoding robots

<!-- source: https://bbs.robomaster.com/article/5651 -->
<!-- section: events/rmyc -->
<!-- about: Short high school camp report on a maze engineer robot with a rotating double clamp and a cube-scanning robot, with design trade-offs and an admitted failure. -->

Three-page project report by Group 6 of the RM2019 high school winter camp, covering two small robots: an engineer that carries cubes through a maze and a decoder that flips and scans them. The task is specific to that camp, not to RMUC or RMUL. Text only in the copy we read.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201903/15/110956kb7bm37x7xh53ztt.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A-6%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5651) · 3 pages · Group 6, RM2019 high school winter camp · 2019

## Key points

- The engineer robot uses the small official chassis for agility in the maze, raised to make room for an RFID reader. The reader supplies position coordinates.
- Gripper choice: friction wheels that suck in cubes were dropped after a rule change and for being complex and intolerant of error. A rotating arm with a clamp at each end won over a single clamp with onboard storage and a double clamp with a lift, because it is quicker to build and also acts as the lift.
- The arm load was judged to be mostly shaft friction, not clamp weight. The group compared 2006 and 3508 motors and found the 2006 sufficient, then switched to a servo to cut embedded work. The shaft was reworked because it carries the load.
- The decoder flips cubes with servos inside a turntable. This turns them reliably, but the servo wires tend to tangle. A mirror design was dropped because three suppliers had stopped production before Chinese New Year.
- A flip-up shovel outside the decoder takes two cubes at once, so the engineer can drop both and leave while the decoder scans them by itself.
- Path planning runs BFS on an equal-weight graph, with the map read from a file. It picks the nearest target, predicts whether the robot can pass any door on the way in time, and replans on the changed map if it cannot.
- A Manifold 2 handles planning and QR scanning (OpenCV, zbar) and talks over UART to an STM32 Type A board. Motion control combines wheel speed loops over CAN, grayscale sensors for sideways error, IMU angle and RFID position.
- Admitted result: the decoding code was efficient, but an unresolved bug kept the project from running successfully in the end. The author also calls the code wasteful of memory and computation, with muddled logic.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Requirements analysis and list of needed skills |
| 2 | Overall design of both robots, control architecture, gripper and decoder options, path planning steps |
| 3 | Motor choice, BFS and PID reasoning, build process, results and lessons |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
