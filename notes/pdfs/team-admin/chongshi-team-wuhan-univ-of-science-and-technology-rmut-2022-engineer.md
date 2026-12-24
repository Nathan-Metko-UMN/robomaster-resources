# Chongshi team (Wuhan Univ. of Science and Technology): RMUT 2022 engineer mining season plan

<!-- source: https://bbs.robomaster.com/article/8737 -->
<!-- section: team-admin/season-plans -->
<!-- about: 2022 season plan for a mining-only engineer robot, with gripper concept comparison, electronics, vision alignment, test targets and budget. -->

A 43-page season plan from December 2021 by the Chongshi team for one robot: an engineer for the 2022 RMUT ore-mining technical challenge. It is a plan, not a build report, so most numbers are targets. The ore task follows the 2022 rules, so check the current rules before reusing it.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/14/214313gosspssposssf5vz.attach/%E6%AD%A6%E6%B1%89%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%A6%E5%B4%87%E5%AE%9E%E6%88%98%E9%98%9F%E5%B7%A5%E7%A8%8B%E9%87%87%E7%9F%BF%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/8737) · 43 pages · Chongshi, Wuhan University of Science and Technology · 2022

## Key points

- Task: 1 min setup and a 3 min match on a 10 x 8 m field, ranked by ores exchanged and time. Five ores come in four situations: two dropped at random from 10 s into deep slots, one tilted 37 degrees, one with its barcode facing up, and one on the ground.
- Air catch versus waiting: the team compares three ways to catch falling ores and finds all of them unstable or too demanding on precision. It favors letting ores settle, then digging them out with an extra mechanism tied to the second lift stage, while picking other ores during the wait.
- Ground ore: six concepts are compared. The preferred one is a rear linkage gripper that one motor flips over, putting the ore straight into the ore slot. It was only simulated at this stage, and the team rates the design as difficult.
- Ore flipping: a rotating section at the front of the gripper, driven by two servos (LX-224HV), turns the barcode to the correct side. A cheap straightening mechanism handles the tilted ore, but its final ore pose still needed testing.
- Chassis: aluminum square tube, aluminum reinforcements and carbon fiber plate, with a frame limit of 7 kg. Since the challenge has few collisions, wheel mounting is simplified. Targets are about 4 m/s top speed, 1 s to accelerate and 0.5 s to brake.
- Electronics: RoboMaster C board, TB47 battery, four M3508 mecanum drive motors plus five M3508 for the mechanisms, a Jetson Xavier NX and a RealSense D435i. Through-beam photoelectric sensors were chosen over reflective ones (arena light) and slot types (short range).
- Vision: depth segmentation removes the background, HSV color isolates the ore, and depth plus camera intrinsics locate it. To find the ore's orientation, the code looks for the blank face opposite the barcode; the four side faces all carry a letter R.
- Alignment aid: a PD controller adds a simulated magnetic pull toward the ore on top of the operator's speed command, so no extra key is needed. The plan credits the open repository chinaheyu/wust_engineer_robot_ws for this idea.
- Test targets: ground ore in 4-5 s, deep ore in 5-6 s, normal ore in 2-3 s, tilted ore in 5-7 s, and each exchange in 2-3 s. At most 2 drops per 50 grabs are allowed, and none for ores in the normal pose.
- Budget: mechanical 6,655, embedded control 5,550, vision 5,200, operations 8,300 (8,000 of it travel) and lab 5,000, presumably in yuan. Planned income is 20,000 from the school and 10,000 from sponsors; about 90% of funds come from the college.

## Where to look

| Pages | Topic |
|---|---|
| 4-6 | Team culture and goals |
| 7-9 | Rule analysis, ore poses and robot requirements |
| 10-13 | Comparison of gripper concepts for each ore |
| 14-16 | Chosen chassis, ore flipper, deep-slot and ground-ore mechanisms |
| 17-21 | Electronics, board risks and sensor selection |
| 22-24 | Software: ROS, Gazebo, embedded control functions |
| 25-26 | Vision algorithms and alignment aid |
| 27-28 | Test plan with time targets |
| 29-30 | Schedule by group |
| 31-35 | Roles, recruiting, team building and knowledge handover |
| 36-39 | Equipment and collaboration tools |
| 40-41 | Budget and funding |
| 42 | References and open-source links |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
