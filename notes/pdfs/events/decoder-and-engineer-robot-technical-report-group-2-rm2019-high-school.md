# Decoder and Engineer Robot Technical Report, Group 2, RM2019 High School Winter Camp

<!-- source: https://bbs.robomaster.com/article/5656 -->
<!-- section: events/rmyc -->
<!-- about: Short high school winter camp report on a maze robot that collects coded cubes and a mirror-and-turntable robot that reads all six faces. -->

Three-page final report by Group 2 of the RoboMaster 2019 high school winter camp. It covers an engineer robot that collects coded cubes in a maze and a decoder robot that reads all six cube faces. The task was specific to the camp and is not an RMUC or RMUL match.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201903/15/170430lc6cf43fx5jpx981.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A-2%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5656) · 3 pages · Group 2, RM2019 High School Winter Camp · 2019

## Key points

- Decoder: a turntable driven by a timing belt shows the camera the four side faces. Mirrors above and below, plus a servo that tilts the camera, cover the top and bottom faces.
- Rejected ideas: six mirrors with one camera made each face too small in the image and got in the way of cube ejection. A mechanical cube flipper was judged too slow, and a poor design could jam or throw the cube.
- Cube ejection: the next cube pushes the old one down a clear acrylic slope, which lets light through so it does not disturb reading of the new cube.
- The engineer robot carries two cubes with one official gripper and one small gripper that also lifts slightly. Two cross-shaped lasers on the front mark the floor to line up a one-button grab.
- A parallelogram suspension softens starts and stops, which cuts wheel slip and odometry error. Side rollers on the front help the robot dock with the decoder, which has two rails for this.
- Chassis navigation combines infrared line following, RFID tags counted as grid squares, and cascaded angle and speed PID using a single-axis gyro on CAN. The angle is zeroed at each turn to remove drift.
- Control is shared: the chassis drives itself, while the operator triggers grab and place commands and corrects large chassis position errors by hand.
- Path planning visits dead ends first and uses BFS for shortest paths. An enemy cube's position is mapped to the team's own half, so at worst half the map is searched. A blocking enemy robot is treated as a temporary wall.
- Vision enlarges the image, converts it to grayscale, then applies a local adaptive threshold before AES decryption. Enlarging first keeps the 2D code edges from blurring.
- The Manifold onboard computer sends the next coordinate over UART in a format modeled on the remote-control packet. The program blocks at key steps until the embedded controller replies. The team reports stable line following and accurate turns, but gives no measurements.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Task analysis, rejected decoder ideas, engineer robot concept, pathfinding outline |
| 2 | Requirements, overall plan, grippers, line following, turning control |
| 2-3 | Lasers, UART link, decoder build, BFS search, vision steps |
| 3 | Test claims, build order, lessons on teamwork |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
