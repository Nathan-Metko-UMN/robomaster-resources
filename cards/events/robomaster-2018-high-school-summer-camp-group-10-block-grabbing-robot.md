# RoboMaster 2018 High School Summer Camp, Group 10: block-grabbing robot technical report

<!-- source: https://bbs.robomaster.com/article/5553 -->
<!-- section: events/rmyc -->
<!-- about: High school camp report on a 2018 block-grabbing robot with lead-screw lift, belt-driven claw, software limits and a list of test fixes. -->

An 11-page report by a high school group at the 2018 RoboMaster summer camp, dated 31 July 2018. Their robot lifts colored blocks and places them on a camp-only field. The game is not RMUC or RMUL, so only the mechanism and testing lessons carry over.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201902/26/194901whq55w5d4w1ow51x.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A-10%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5553) · 11 pages · Group 10, RoboMaster 2018 High School Summer Camp · 2018

## Key points

- The robot works like a claw machine: it grabs blocks from above and can store 2. The chassis is 2424 aluminum extrusion driven by 4 M3508 motors, with cardboard on the top surface so stored blocks slide out the back more easily.
- M2006 motors turn 8 mm lead screws beside 8 mm smooth rods to raise the claw platform. An M3508 with a timing belt moves the claw forward and back, and another M2006 on a lead screw opens and closes it.
- Listed sizes: 150 mm track width, 185 mm wheelbase, lead screws 300 mm and 100 mm long, smooth rods 350 mm long, and about 90 W total motor power.
- One remote switch selects three modes: drive, grab with software limits, and grab without limits. The last mode is for re-zeroing and for recovering if a limit locks a motor during a match.
- Software limits use total motor turns, for example 0 to -720 for the lift and 0 to 100 for the claw, so the nuts cannot run off the screws. An interlock on lift height keeps the claw from catching on the storage area.
- Test fixes: rubber tubing offset the claw's weight when the lift jammed, a slide rail stopped the claw swaying sideways, and the referee system moved to the top because it blocked the lift.
- One video link view was not enough to line up the claw with a block. They added a cross-shaped laser for alignment and a two-axis servo gimbal so the camera could follow the claw.
- The 3D-printed servo bracket broke in use. After redesign with filleted roots, simulation at 3 N showed about 2.1 MPa peak stress and 0.015 mm displacement.
- A Java desktop program takes the field colors by mouse click and computes a block layout for the operator to follow. In the second phase it compares castle upgrades by brute-force enumeration.
- The team rates the robot as stable but slow at grabbing, and suggests line-following sensors and vision alignment. The final design was started only one day before the warm-up match.
- A software bug made the motors move unexpectedly, which wrecked the mechanism and scratched the programmer's hand.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Task, strategy, solver program and control modes |
| 2 | Software limits and mechanical layout |
| 5 | Dimensions, motor speed formulas and PID values |
| 6 | Test problems, fixes and self-evaluation |
| 7-10 | Servo bracket stress simulation |
| 10 | Baidu links for the UI and embedded code |
| 11 | Member reflections, including the bug accident |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
