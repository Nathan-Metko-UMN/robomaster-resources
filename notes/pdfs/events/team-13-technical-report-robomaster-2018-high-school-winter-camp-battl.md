# Team 13 Technical Report, RoboMaster 2018 High School Winter Camp (Battle and Challenge)

<!-- source: https://bbs.robomaster.com/article/5962 -->
<!-- section: events/rmyc -->
<!-- about: High school winter camp team's 2018 report on a quickly built infantry robot and two challenge machines, with frank notes on failed auto-aim, wiring faults and planning. -->

Report by Team 13, a group of high school students who met at DJI's 2018 winter camp and built an infantry robot plus two challenge-task machines in about 10 days. Tasks and rules were specific to that camp, so its value today is the build and debugging lessons, not rules or a modern design.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/26/155827j3i35gji7n3t0jv4.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%EF%BC%88%E5%AF%B9%E6%8A%97%E8%B5%9B%20%E6%8C%91%E6%88%98%E8%B5%9B%EF%BC%89-13%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5962) · 25 pages · Team 13, RoboMaster 2018 High School Winter Camp · 2018

## Key points

- Chassis: the planned double-layer carbon plate design was never cut because plate stock was too small and late. The team built an aluminum frame instead, with 4 extra struts per wheel and a steel beam under the gimbal, and reports it held an 80 kg person.
- Gimbal: carbon fiber and fiberglass plate to save weight, with two motors driving yaw and pitch directly. The magazine proved too small, so they taped on a cardboard remote-controller box, which tripled capacity and stayed stable when full.
- Auto-aim: Python and OpenCV with Gaussian blur, color filtering on the robot's lights, then yaw and pitch angles from the pixel offset. It ran on the CPU of a DJI Manifold after trouble installing CUDA, with about 0.3 s delay even after optimization.
- Auto-aim was dropped the night before the match: the gimbal lagged and swung around the target. The vision code was finished with under 10 hours left, and the team admits it had not assessed the risk.
- Obstacle gripper: two aluminum strips on a 15 kg-class servo opened to about 120 degrees inside the block's round recess, with sandpaper for grip. It was abandoned a day before the match because it blocked the muzzle at some angles. The lift motor was also hard to control.
- Block-matching challenge: the infantry chassis became a U-shaped pusher, with a servo-driven bar to stop blocks sliding out during turns. In the match, uneven ground made blocks catch and get knocked over.
- Sliding-block puzzle challenge: a lead-screw XY stage with stepper motors pushed the tiles from behind with a pen. A planned servo and anti-slip pad were cut for lack of time. Separately, a compiler version mismatch during the competition made code that compiled cleanly give wrong answers.
- Firmware bugs: closed-loop motors did not run because the demo passed a wrong argument to the PID init function. Motor 1 misbehaved because test_custom.c conflicted with the chassis task. A separate gripper thread would not run alongside the chassis task, so its code was moved into chassis_task.
- Wiring lessons: missing UART data between the Manifold and main controller came from different pin orders on the two ports. A video link connector touched a circuit board, shorted and burned out. The referee system's mini PC port never powered the Manifold.
- Team lessons: too few mechanical members meant hardware was finished late and left little time for code tuning. For the challenge stage they ranked the tasks and started the second only once the first was mostly working, and completed both in two days.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | Day-by-day plan for mechanical and code work |
| 5-6 | Battle robot: chassis, gripper and auto-aim approach |
| 7-8 | Challenge machines: U-shaped pusher and XY stage |
| 9-11 | Mechanical design, changes made and feasibility tests |
| 12-14 | Flowcharts: infantry firmware and both challenge algorithms |
| 15-16 | Problems met and how they were solved |
| 17-23 | Personal reflections from members |
| 24 | Captain's review of both competitions |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
