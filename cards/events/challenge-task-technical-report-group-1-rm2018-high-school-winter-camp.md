# Challenge Task Technical Report, Group 1, RM2018 High School Winter Camp

<!-- source: https://bbs.robomaster.com/article/5962 -->
<!-- section: events/rmyc -->
<!-- about: High school winter camp report on a cube-dragging robot with a slotted chassis, servo clamps and a randomized path search. -->

Five-page report by a high school group at the RoboMaster 2018 winter camp. It covers a robot that drags 200 mm cubes to set positions in a matching-game task, plus a path-planning program. This was a camp task, not an RMUC or RMUL one, so only the general lessons carry over.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/26/155628db8lwpsrk8ywt9aj.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%EF%BC%88%E6%8C%91%E6%88%98%E8%B5%9B%EF%BC%89-1%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5962) · 5 pages · RM2018 High School Winter Camp, Group 1 · 2018

## Key points

- The cubes are 200 mm on each side with smooth faces, so lifting was judged awkward. The group chose to hold each cube and drag it along the floor, which needs only a small horizontal push.
- They reused their match chassis: cut it into two halves, left a gap of about 50 mm, and joined the halves with aluminum square tube so the space between the wheel guards fit a cube with some margin for operator error.
- The first gripper used aluminum square tube and M4 screws, with rubber bands pulling the sides inward and a servo-driven tab pushing them open. It worked, but became unstable once shortened to meet the size limit, so it was dropped.
- The replacement was a newly cut chassis with a slot in the front and short servo-driven clamps. About 3/4 of the cube sits inside the chassis, which reduced the footprint and made turning easier.
- The acrylic sheet on the field sits slightly lower than the main surface, so a pushed cube could catch and tip forward. The group raised the gripper to prevent this.
- The path program generates random valid routes for 30 seconds on multiple threads (the report claims over a billion tries) and keeps the best. The group says its routes were twice as good as brute force on the same computer.
- Testing exposed three faults: the servo range could not close on the cube until the servo was remounted 90 degrees around, loops in a route broke the algorithm, and keyboard control of the robot did not work at first.
- The group admits a poor afternoon result because they misread the rules and swapped the RFID and cube setup, so the input data was wrong. Their fix: read the rules closely and test against the sample case before a match.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Task constraints, drag-not-lift decision, split chassis |
| 2 | Gripper figures and force reasoning |
| 3 | Raised gripper, rejected first gripper, slotted chassis |
| 3-4 | Randomized path search and multithreading |
| 4 | Servo, route loop and keyboard faults |
| 4-5 | Lessons learned, rule-reading mistake, teamwork advice |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
