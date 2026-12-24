# RM2018 High School Winter Camp: Group 12 Challenge Technical Report

<!-- source: https://bbs.robomaster.com/article/5962 -->
<!-- section: events/rmyc -->
<!-- about: Short high school winter camp report on a block-gripping robot, its route search, and a puzzle machine that was built too small. -->

Five-page report by student Group 12 at the RM2018 high school winter camp, a build of about ten days. It covers a block-matching robot and a sliding-block puzzle machine. The tasks were specific to the camp, not RMUC or RMUL, and the report has little detailed design data.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/28/115411zzrcqqg72hzpcrh5.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%EF%BC%88%E6%8C%91%E6%88%98%E8%B5%9B%EF%BC%89-12%E7%BB%84..pdf) · [Forum post](https://bbs.robomaster.com/article/5962) · 5 pages · Group 12, RM2018 High School Winter Camp · 2018

## Key points

- Block-matching task: 36 blocks had to be carried to matching sensors. The group judged a full clear impossible, since it leaves under 10 s per block, so they planned routes for a chosen number of blocks instead.
- Route search: try all 36 starting blocks, then branch only to the four nearest blocks after each delivery. Branches slower than the best known time are cut. About 18 blocks could be solved within one minute of computing.
- Breadth-first search with stored predecessor points gives the actual cell-by-cell path. The same search solves the sliding-block puzzle in a few seconds because it has few states.
- Gripper: a servo-driven acrylic prototype gripped poorly. Serrated jaws worked acceptably on the vertical edges of blocks, and the final arms were carbon fiber because acrylic was weak and broke easily.
- Operator control was kept simple: one lever on the handheld controller ran both actions, grab and lift, for two arms. Arm spacing, grip and lift angles, and driver technique were then tuned together in testing.
- Puzzle machine: a Makeblock controller, two stepper motors for x and y travel, and one servo to push blocks. It was slow, so the group raised the distance and speed of each key press.
- Admitted failure: they skipped prototyping the puzzle machine for lack of time. It came out too small to reach the top right corner, so that block could not be moved in the match.
- Team lesson: the algorithm and mechanical members worked separately, found many errors when they combined their work, and then blamed each other. They name constant communication as the main way to save time.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Chassis and gripper plan, route-planning options |
| 2-3 | Search time limits and path output |
| 3 | Gripper prototype, material change, controller layout |
| 4 | Puzzle machine hardware, joint testing, reach failure |
| 4-5 | Lessons learned and team communication |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
