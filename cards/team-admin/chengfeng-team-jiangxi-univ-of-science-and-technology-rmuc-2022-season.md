# Chengfeng Team (Jiangxi Univ. of Science and Technology) RMUC 2022 season plan

<!-- source: https://bbs.robomaster.com/article/8687 -->
<!-- section: team-admin/season-plans -->
<!-- about: RMUC 2022 season plan from a young Chinese team: design plans, schedules and costs for every robot except the drone, last season's faults for four robots, plus team rules and budget. -->

87-page season plan by the Chengfeng team, Jiangxi University of Science and Technology (Nanchang campus), dated December 2021 for RMUC 2022. It covers every robot except the drone, plus staffing, budget and team rules. It is a plan, not test results, and later seasons changed the rules it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/01/205019xcgxjjzjj3jju931.attach/江西理工大学%2B乘风战队%2B规划文档.pdf) · [Forum post](https://bbs.robomaster.com/article/8687) · 87 pages · Chengfeng Team, Jiangxi University of Science and Technology · 2022

## Key points

- Useful as a model for a young team: founded in 2019, in its third season, aiming for the top 8 or top 4 in the University League. Infantry, sentry, hero and engineer sections cover rules, last season's strengths and faults, risks, changes, people, weeks and cost. Dart and radar have no review of last season.
- Infantry faults admitted from 2021: messy wiring, unstable ammo path, too many key combinations, no target prediction or trajectory model, no number recognition, and a supercapacitor that charged too slowly and left the chassis short of power on slopes.
- Infantry plan: adaptive suspension, a linkage on the gimbal to take bump loads off the motor, IMU control of pitch as well as yaw, and a buck-boost supercapacitor board (STM32H7, UCC27211 driver) that holds chassis voltage constant.
- The sentry moves from two parallel barrels on one gimbal to separate upper and lower gimbals, so it can track two targets or focus on one. Its SSD neural detector had mistaken light strips on field walls for armor plates, so SVM number recognition is planned.
- Hero plan: ammo feed from below through the slip ring and a crossed-roller bearing, a 20x20x1 mm aluminum square tube frame, linkage-driven pitch and belt-driven yaw. A sensor at the muzzle plus a time lockout in the feeder code should stop double shots.
- Engineer faults from 2021: air leaks left the cylinders too weak to grip ore late in matches, linear rails rusted and could bind, and the code had no real-time OS. There was also no rescue or obstacle-block mechanism.
- Engineer plan: two-stage belt lift with M3508 motors for gripping from 160 to 1000 mm, microswitches to re-level the lift, and a pneumatic claw triggered by a photoelectric sensor (E3Z-D62) to catch falling ore. The code moves to FreeRTOS.
- First dart system for this team: 700KV 3508 motors as friction wheels, a revolver-style loader turned by an M2006 with a ratchet, and steered fins guided by a camera and gyro. Estimates are 5 weeks and 3,000 yuan for the launcher, 3 weeks and 1,000 yuan for the dart body.
- Cost estimates in yuan: infantry chassis 6,000, gimbal 2,000, shooter 3,000, auto-aim 4,000, supercapacitor 2,000. Hero is similar (gimbal 3,000, shooter 2,000). Radar station vision is 8,000: a YOLO-type network puts enemy positions and health on the map with a threat score.
- Funding in yuan: 60,000 from the school, 50,000 from student innovation projects, 20,000 from advisors and 15,000 from sponsors, plus 30,000 of leftover parts and 5,000 of CNC machining. The sponsorship target is about 20,000.
- Team rules: six days a week, at least 3 hours a day in term and 6 on holidays, with at most 3 absences a month. The weekly all-hands meeting became one every two weeks, plus two short meetings per robot each week.
- Recruiting target is 32 people: 8 mechanical, 12 embedded control, 5 vision and 7 operations. Code, tasks, wiki and test records are kept on the Coding platform, circuit boards in LCEDA, and drawings in QQ groups.

## Where to look

| Pages | Topic |
|---|---|
| 6-9 | Team culture, history and 2022 goals |
| 10-17 | Infantry: faults, design plan, schedule and cost |
| 17-21 | Sentry: dual-gimbal plan |
| 22-27 | Hero: ammo path, suspension, shooter |
| 27-35 | Engineer: lift, claw, ore storage, rescue |
| 36-39 | Dart system |
| 39-41 | Radar station |
| 41-44 | Operator interface, current skills and planned technical advances |
| 45-55 | Team structure, roles and member assignments |
| 55-60 | Recruiting, training and team culture |
| 61-63 | Equipment inventory and funding sources |
| 63-73 | Collaboration tools and reference links |
| 74-76 | Budget, purchasing and reimbursement |
| 77-81 | Publicity and sponsorship plan |
| 82-86 | Design review stages, attendance, meetings, confidentiality |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
