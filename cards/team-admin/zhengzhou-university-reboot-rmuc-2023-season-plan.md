# Zhengzhou University REBOOT: RMUC 2023 season plan

<!-- source: https://bbs.robomaster.com/article/9233 -->
<!-- section: team-admin/season-plans -->
<!-- about: Zhengzhou University's 2023 RMUC season plan: design choices for every robot, module budgets, known faults, recruiting tests and team rules. -->

81-page season plan by the REBOOT team of Zhengzhou University, published December 2022 for RMUC 2023. It covers every robot, staffing, budgets, recruiting tests and team rules. It is a plan, not a results report, and its rule analysis applies to 2023 only.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202212/21/214630uspi6gdgvg96oi7p.attach/%E9%83%91%E5%B7%9E%E5%A4%A7%E5%AD%A6%E4%BB%8E%E5%BF%83%E5%90%AF%E5%8A%A8%20REBOOT%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9233) · 81 pages · REBOOT, Zhengzhou University · 2023

## Key points

- Goal: reach the University Championship and win one or two matches with robots that run reliably. The team admits that poor knowledge handover left new members short of design and assembly experience, so each robot now gets a senior adviser and all documents go into a shared Yuque knowledge base.
- Sentry: first ground version, with two shooters side by side on one gimbal, fed separately from both sides of the pitch axis. The magazine turns with the yaw axis, so projectiles skip the slip ring. Omni wheels were picked for faster spinning, which forces a light build because they carry less load.
- Sentry wheel mount: they buy Shanghai Jiao Tong University's open-source coupling. In their tests the press cap came loose or added motor drag, so they use it only during assembly: tighten cap, tighten coupling evenly, fix wheel, remove cap.
- Hero: keep the chassis and rebuild the gimbal with a low magazine and side ammo feed, so the feed path length stays constant. Targets are 45 degrees up, 20 degrees down (another passage says 35) and over 30% lob shot hits, while fixing the old jams and dropped projectiles.
- Hero control: the gimbal spun out of control at the previous championship, possibly because interference reset the external IMU. The fix is two different IMU models running together, with an operator key that switches the PID loop to the second while the first restarts.
- Balancing infantry: first version with two air-filled tires, parallel four-bar suspension, LQR balance control and top ammo feed. Without leg linkages to estimate ground friction, they plan a neural network for slip detection, budgeted at 12 weeks for one person.
- Engineer: one-stage lift on a timing belt with two 3508 motors, upper and lower claws, and 255 mm of sideways travel each way. The aim is at least level 3 ore exchange. Listed risks are lift interference, bending aluminum tubes and suspension they could not simulate.
- Dart launcher faults and fixes: the lead screw's plum coupling could not take axial load, so a double-diaphragm type replaced it. Gaps between stacked dart carriers were fixed with shims, a slipping trigger lock with a new tooth shape, and large fin angle errors with a hinged four-bar linkage.
- Vision: classical armor detection is claimed to be 95% accurate at close range but weak at long range, so a CNN backs it up. The team admits poor PnP distance estimates and weak prediction of erratic targets. YAML files and sliders allow tuning without recompiling.
- Sentry autonomy plan: ROS 2 Foxy, Gazebo simulation, Cartographer mapping, then VINS-Fusion, and Nav2 for navigation. Decisions split into an aggressive phase while the outpost stands (first three minutes) and a defense phase in the patrol zone.
- Resources: page 60 lists about 150,000 yuan from the university, a 200 square meter lab and about 30,000 yuan from sponsors. Page 64 instead expects 30,000 in project reimbursements plus 30,000 to 50,000 from the college. Tables give people, weeks and cost per module, such as 5,000 yuan for the drone frame.
- Recruiting: mechanical has four test rounds plus an interview. Round 1 drew 75 submissions, round 2 had 62 people, and about 40 were to remain after round 3. Vision goes from C to C++/Python, OpenCV, then a specialty; embedded control goes from C to the 51 microcontroller to STM32.

## Where to look

| Pages | Topic |
|---|---|
| 5-10 | Season goals, lessons from last season, team culture |
| 11-12 | 2023 rule analysis by robot |
| 12-22 | Infantry: mecanum and balancing designs, control, budget |
| 23-27 | Sentry: dual shooter, omni chassis, schedule |
| 27-31 | Hero: side-feed gimbal, dual IMU, budget |
| 31-39 | Engineer: ore pickup, lift, risks, budget |
| 39-41 | Dart launcher faults and fixes |
| 42-43 | Radar station functions |
| 43-45 | Drone: layout, gimbal, weight reduction, budget |
| 45-46 | Operator screen graphics by function |
| 46-50 | Sentry autonomy, auto-aim and engineer vision |
| 50-53 | Known vision and mapping problems, debugging lessons |
| 54-59 | Team structure, job descriptions, recruiting, training |
| 60-64 | Resources, tools, reference links, cost control |
| 65-70 | Publicity calendar and sponsorship plan |
| 71-80 | Team rules, recruit tests, rewards, meetings |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
