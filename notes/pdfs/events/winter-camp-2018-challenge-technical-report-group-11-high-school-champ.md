# Winter Camp 2018 Challenge Technical Report, Group 11 (high school champions)

<!-- source: https://bbs.robomaster.com/article/5960 -->
<!-- section: events/rmyc -->
<!-- about: Short 2018 high school winter camp report on simple block-pushing and gripping add-ons for a mecanum infantry robot, including the ideas that failed. -->

Four-page report by the champion high school group at the RoboMaster 2018 winter camp. It covers add-on mechanisms that let their infantry robot push and grab blocks in two puzzle tasks used only at the camp, not in RMUC or RMUL. It mentions simulation, but the text gives no results or code.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/26/151437z0izikqx1xx5fttd.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%EF%BC%88%E6%8C%91%E6%88%98%E8%B5%9B%EF%BC%89-11%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5960) · 4 pages · Group 11, RoboMaster 2018 High School Winter Camp · 2018

## Key points

- The camp challenge had two tasks: a sliding-block puzzle scored on step count and time, and a matching game scored on how many blocks were moved by the shortest path in limited time. The group chose the sliding puzzle first and added the matching game later.
- They reused their existing mecanum infantry robot instead of building a new machine. Mechanical, embedded and algorithm work ran in parallel, from rules discussion on February 3 to the contest on February 11.
- Matching-game gripper: two arms extend from the front of the chassis, each with a servo-driven rod at the end. The left arm is longer than the right, and one servo sits parallel while the other is angled.
- They report that this uneven layout held blocks most reliably with two servos while the robot turned. Their arm width was close to the block width, so two parallel servos could not handle blocks at odd angles. No success rates are given.
- A vertical lift for the gripper was dropped: the lift axis was hard to mount, and the servo version lacked the torque the clamp needed. Dragging blocks along the floor worked fairly well in tests.
- A syringe-based hydraulic pusher was rejected because the seal was unreliable, the stroke was fixed and short, and the servo could not deliver enough torque at the end of the rod.
- Using the gimbal to move a probe was also rejected. Yaw and pitch both move in arcs, which made manual control too hard, and two days was too short to automate and tune it.
- Final sliding-puzzle solution: a fixed L-shaped probe on the chassis, with the mecanum wheels providing all planar motion. They lowered wheel output power to limit speed and gain precision.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Schedule and task analysis |
| 1-2 | Work split and overall design approach |
| 2 | Matching-game gripper; rejected hydraulic pusher |
| 2-3 | Gimbal-driven probe idea and why it was rejected |
| 3 | Final L-shaped probe on the mecanum chassis; brief mention of simulation |
| 3-4 | Development history and design changes |
| 4 | Member reflections |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
