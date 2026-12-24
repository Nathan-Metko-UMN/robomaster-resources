# Small 2v2 infantry robot: technical report, Group 1, RM2018 high school winter camp

<!-- source: https://bbs.robomaster.com/article/5962 -->
<!-- section: mechanical/infantry -->
<!-- about: Short beginner report on a compact mecanum infantry robot with a box gripper from the RM2018 high school winter camp, with candid build mistakes. -->

Eight-page report by student Group 1 of the RM2018 high school winter camp on a compact mecanum infantry robot with a box gripper, built for a 2v2 match. It is beginner level and dates from the 2018 season, so check rules and referee system details against current documents.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201904/26/155626yf2xb92mg2b2mzx3.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A%EF%BC%88%E5%AF%B9%E6%8A%97%E8%B5%9B%EF%BC%89-1%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5962) · 8 pages · Group 1, RM2018 high school winter camp · 2018

## Key points

- The group made the robot as small as possible because it judged agility to matter most on the 2v2 map. An earlier, larger chassis was meant to be stable and easy to assemble, but without suspension it proved unsteady.
- The referee system lies flat between the two chassis layers, in a cutout in the lower plate. This saves space, but some ports could not be reached and rewiring at the match was awkward.
- The chassis uses three carbon fiber plates: one lower plate for the wheels and a split upper plate. The front piece, holding the front armor and battery box, had only 2 screws and was very unstable; the rear piece had 4.
- The gimbal combines the group's own 3D-printed pitch motor mounts with aluminum square tube. Its height made the robot unsteady, and it nearly tipped over during a match.
- The box gripper slides on a rail and is closed by rubber bands; one servo works the bands and two lift the assembly. Rubber wheels laid flat along the whole aluminum bar pressed harder in hand tests than the other layout, so that version was used.
- Chassis and gimbal motors run on PID, with chassis motor feedback and current commands sent over CAN. The first motor test fed constant current and the motors ran far too fast; closed-loop PID fixed it.
- The shooter uses Snail motors on the friction wheels and a CAN motor on the feeder wheel. Jam detection by motor current and reversing the feeder was only an idea; in practice jams were reduced through the magazine shape and fire rate.
- Lessons admitted: the chassis was redrawn more than 20 times, no holes were left for later parts, the wiring layout was poor and needed more time, and only two people handled code. The group placed only 7 boxes in the second stage.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Size goal, referee system placement, chassis plates and screws |
| 3-4 | Mecanum drive, gimbal parts, gripper design and tests |
| 4-5 | Software structure, gimbal calibration, remote control layout |
| 6-7 | Gimbal, chassis and shooter control, jam handling |
| 7-8 | Results, mistakes and how they would divide work next time |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
