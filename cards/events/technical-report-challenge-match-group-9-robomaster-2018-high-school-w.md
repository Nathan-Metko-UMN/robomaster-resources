# Technical Report (Challenge Match), Group 9, RoboMaster 2018 High School Winter Camp

<!-- source: https://bbs.robomaster.com/article/5962 -->
<!-- section: events/rmyc -->
<!-- about: High school winter camp report on a gimbal-mounted hook for dragging blocks, a loop-based route planner and a gimbal motor fault. -->

A 7-page report by a high school group at the RoboMaster 2018 winter camp. They modified their existing robot to drag blocks to matching RFID points against the clock. The task was specific to this camp, so its rules do not apply to RMUC or RMUL.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/26/155800n891tdqgzm69nw68.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%EF%BC%88%E6%8C%91%E6%88%98%E8%B5%9B%EF%BC%89-9%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5962) · 7 pages · Group 9, RoboMaster 2018 High School Winter Camp · 2018

## Key points

- Task choice: the camp offered a block-matching task (deliver floor blocks to paired RFID points) and a sliding-block puzzle. The group chose block matching after weighing its people, resources and time.
- Gripper: a motor-driven arm closing against a fixed arm was rejected because it needed large changes to the robot and could fumble blocks. They fitted a rake-like hook to the gimbal and moved it with the existing pitch axis.
- The hook pulls a block against the sloped side armor plate, which tilts it partly off the ground. This cuts friction and gimbal motor load, and it made a planned telescopic arm unnecessary, which saved build time.
- Cheap prototype: they tied a lead screw to the gimbal with zip ties to watch how a box behaved when grabbed, then used that to choose the hook angle and length. Reversed screws on the arm let it set fallen boxes upright.
- Route planning: pairs are treated as a directed graph. After each delivery the robot takes the block already at that point, so routes form loops. Tarjan's algorithm finds the loops, and those with the most points per distance go first.
- They used a greedy route instead of the theoretical optimum because it suited real driving conditions better. Distance is straight-line, not Manhattan, because a field visit showed that diagonal driving was usually possible.
- Chassis: they kept the independent suspension chassis from the first stage, while other groups rebuilt theirs. Plate stress calculations were far from real values, so they overbuilt the mounting instead.
- Fault: after the rebuild the gimbal shook badly and intermittently, and PID tuning barely helped. After nearly an hour of debugging a mentor traced it to the gimbal motor; a new motor and correct PID settings fixed it.
- Match routine: enter data, compute and print the route in the first minute of the 3-minute setup. Three people work the match: one drives, one relays directions and one reads out the algorithm's instructions.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Task choice, key problems and work schedule |
| 2-3 | Gripper options and route algorithm |
| 3-4 | Design highlights and match-day plan |
| 4 | Chassis and distance calculations, prototype test |
| 4-5 | Design refinements and gimbal shaking fault |
| 5-7 | Lessons learned and camp feedback |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
