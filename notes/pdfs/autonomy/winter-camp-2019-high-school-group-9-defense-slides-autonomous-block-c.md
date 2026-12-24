# Winter Camp 2019 (High School) Group 9 Defense Slides: Autonomous Block-Collecting Robot

<!-- source: https://bbs.robomaster.com/article/5937 -->
<!-- section: autonomy/planning-control -->
<!-- about: Champion group slides from the 2019 high school winter camp, covering time-aware A*, pickup-order planning, arm kinematics and line-count localization. -->

Final defense slides, partly bilingual, from the champion group of the RM2019 high school winter camp. The robot collects blocks on a camp-only field with a moving gate, so the task is not an RMUC or RMUL game. The planning ideas still transfer.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/22/172328y50p9up36y05t9pp.attach/%E7%AD%94%E8%BE%A9PPT-9%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5937) · 40 pages · TEAM 404 NO FOUND (Group 9, RM2019 high school winter camp) · 2019

## Key points

- Path planning uses a graph whose nodes hold position and heading. Edge costs are the time to drive forward and the time to turn 90 degrees, so the planner minimizes time and not just distance.
- The spinning gate changes the map over time. The group ran A* on (position, discretized time) states, so the robot can choose between waiting for the gate and taking another route.
- Ties are broken by path length after time. This was added to stop the robot from switching paths often or driving in circles.
- The match plan has 5 stages: get the key block while exploring, place it at home, catch blocks already found, explore unvisited spots, then catch the rest. Field symmetry helps infer block positions.
- The first exploration route is precomputed with simulated annealing and saved. Block pickup order is treated as a traveling salesman problem with n = 26 and solved by dynamic programming, reported to finish within 1 second.
- The DP value doubles as the current time, which handles travel costs that change as the gate moves.
- The planner runs at 20 Hz and totals about 2,000 lines of code, with about 5 hours of debugging helped by a visual debugging view. The operator only identifies blocks on camera and catches them.
- Arm control solves two-link inverse kinematics with the cosine theorem, so the operator commands straight-line motion in a plane. Small position steps are checked against limit lines to avoid servo interference.
- Localization counts black floor lines with infrared sensors and uses RFID tags for absolute position. The group read the sensors as analog on pin PB0 of the type A board, since the supplied library did not expose analog ports.
- Short moves use a position controller on each wheel; long moves use speed tracking for the whole car. Automatic block recognition and pose-based catching were still unfinished.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Group roles and design goals |
| 4-10 | Intake mechanism, machining limits and redundancy |
| 11-12 | Arm inverse kinematics and motion limits |
| 13 | Analog infrared sensor reading |
| 15-16 | User interface |
| 17-20 | Time-aware A* path planning and spinning gate |
| 21-25 | Five-stage strategy, simulated annealing and DP |
| 26-28 | Real-time performance, debugging and future plan |
| 36 | Localization with line counting and RFID |
| 37-38 | Trajectory generation and wheel control |
| 39 | Unfinished full automation |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
