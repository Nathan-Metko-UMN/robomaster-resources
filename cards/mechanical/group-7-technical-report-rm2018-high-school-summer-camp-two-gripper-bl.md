# Group 7 technical report, RM2018 high school summer camp: two-gripper block robot

<!-- source: https://bbs.robomaster.com/article/5553 -->
<!-- section: mechanical/engineer -->
<!-- about: High school camp report from 2018 on a block-collecting robot with two pneumatic grippers and a lead screw lift, including faults and fixes. -->

A 10-page report by six high school students (Group 7) on the block-collecting robot they built at the RoboMaster 2018 summer camp. It is old and covers a camp-specific task, not RMUC or RMUL. Useful mainly for its pneumatic gripper and lead screw lift lessons.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201902/26/194206mrymlqgn7s7kr7yr.attach/%E6%8A%80%E6%9C%AF%E6%8A%A5%E5%91%8A-7%E7%BB%84.pdf) · [Forum post](https://bbs.robomaster.com/article/5553) · 10 pages · Group 7, RM2018 high school summer camp · 2018

## Key points

- Concept: a small gripper takes a block by its two short sides and lifts it, a large gripper then holds it by the long sides, and the small gripper goes back down for the next block. This lets the robot carry several blocks.
- Both grippers are pneumatic and close in parallel. The small one can bend if it is not lined up with the block. After trying several pad materials, the team chose anti-slip sponge for grip.
- The robot stores air in 6 containers. The team reports roughly 100 or more pickup actions at 4 atmospheres.
- In theory the robot could clear the whole second row of blocks. In testing it picked up 6 at most while still running reliably.
- The chassis is 525 x 510 mm, built from aluminum profile plus fiberglass plate for stiffness. It rides high enough to drive over blocks stacked 2 or even 3 layers high, but the team admits this height made the robot less agile.
- The lift uses a lead screw, chosen for stiffness and efficiency. It was hard to fix in place, and the reduction ratio of the 3508 motor kept it from performing as hoped.
- In version 1 the screw drifted off axis and broke the coupling. Version 2 moved the two guide shafts closer together and added limit switches on the screw for smoother gripper handover. The shafts were also tied together at the top and bottom profiles to stay vertical and parallel.
- Microswitches at the top and bottom of the small gripper's travel trigger the grab, release and handover steps automatically, with a status array tracking both grippers. Infrared obstacle avoidance was partly designed, then dropped.
- For alignment, a camera sits directly above the gripper and an infrared laser gives the operator a reference mark.
- Team lesson: members disagreed, so they built two designs in parallel and planned to choose during final testing. They say this split their effort and lowered efficiency, and that it taught them to weigh up designs at the start. They still felt the detour was worth it for the team.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Team roles and day-by-day schedule, 12 to 30 July |
| 2 | Two-gripper concept and microswitch logic |
| 3-4 | Chassis, grippers, lead screw lift, air storage, camera and laser |
| 5-6 | Embedded and algorithm headings, with no extracted text |
| 7 | Test numbers and control problems |
| 8-9 | Version 1 faults, version 2 fixes, shaft mounting and grip material |
| 9-10 | Teamwork reflections |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
