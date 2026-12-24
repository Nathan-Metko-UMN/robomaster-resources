# Group 7 technical report, RoboMaster 2019 High School Winter Camp: maze robots

<!-- source: https://bbs.robomaster.com/article/5652 -->
<!-- section: autonomy/planning-control -->
<!-- about: Short 2019 high school camp report on line following, HSV box detection and maze path planning with timed revolving doors. -->

Five-page report by Group 7 of the RM2019 high school winter camp, dated March 2019. It covers a two-gripper engineer robot and a cube-decoding robot for a maze game with revolving doors. This is not an RMUC or RMUL match, but the line following and path planning lessons still apply.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201903/15/141113b79rb9jxbyxqf29u.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A-7%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5652) · 5 pages · Group 7, RM2019 High School Winter Camp · 2019

## Key points

- Line following uses 7 grayscale sensors: five in a front row and two at the sides. Sensor 3 marks the centered position, 2 and 4 trigger rotation until 3 sees the line again, and 6 and 7 detect intersections.
- Rotating to recover from large errors failed in tests: the mecanum chassis sometimes drifted sideways, moved its rotation center and lost the line. Outer sensors 1 and 5 now trigger a sideways translation instead.
- When two or more front sensors see black, the robot drives straight for a short distance to clear the black RFID trigger block. A hit on sensor 6 or 7 then confirms a real intersection.
- The decoding robot uses 3 timing belts as a conveyor, driven by a 3508 motor. Servos flip the cube on an acrylic plate and turn the camera, so all six faces get scanned; the belt then reverses to eject the cube.
- Box color detection crops the image to the known box position, converts to HSV and counts red and blue pixels against preset limits. Maze walls made the lighting uneven, so brightness thresholds varied by location; the team suggests adding a light sensor.
- Path planning went from Floyd (precomputed, ignores door changes) to SPFA rerun at short intervals, then to a depth-first search with a Manhattan distance estimate. The search can accept a slower approach to a door when that shortens the total time.
- A later version adds a tolerance time, for example 2 s: a door counts as passable only if the robot could pass both that much early and that much late. This cuts replanning but needs a steady driving speed.
- When two robots meet, the planner temporarily removes that edge in one direction, which forces a new route instead of backing up and returning the same way. For pickup order, the team chose the simplest plan: get the key first, then go to the nearest possible cube location each time.
- A firmware flash on the Manifold 1 onboard computer failed and it would not boot, so full automation failed. The planner had to run on the STM32, where recursive search was dropped for lack of memory and computing power.
- The report contradicts itself on the final planner: page 5 names version 2.1, implemented as breadth-first search, in one place and version 4.0 in another.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Task analysis, overall plan, decoding robot mechanism |
| 1-2 | Grayscale sensor layout |
| 2 | Navigation versions and robot-meeting rule |
| 2-3 | Line following logic, PID, HSV color detection |
| 3 | Planner complexity and pickup order options |
| 4 | Tests, UART plan, lighting problems |
| 4-5 | How the path planner evolved |
| 5 | Onboard computer failure, results, lessons |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
