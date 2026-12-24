# Season plan, WMJ team, Northwestern Polytechnical University, RMUC 2022

<!-- source: https://bbs.robomaster.com/article/8738 -->
<!-- section: team-admin/season-plans -->
<!-- about: RMUC 2022 season plan from the WMJ team with targets, budgets and staffing for every robot, plus review, testing, sponsorship and attendance rules. -->

The 125-page season plan of the WMJ (Water Melon Juice) team, dated December 2021, for RMUC 2022. It covers rule analysis, plans for every robot, staffing, budget, sponsorship and team rules. It is old: later seasons changed many of the rules it relies on, and most numbers are targets, not test results.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/15/000610pnwmi2h78l222wcd.attach/%E8%A5%BF%E5%8C%97%E5%B7%A5%E4%B8%9A%E5%A4%A7%E5%AD%A6WMJ%E6%88%98%E9%98%9F%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/8738) · 125 pages · WMJ, Northwestern Polytechnical University · 2022

## Key points

- Infantry targets: chassis under 14 kg, 7 m spread within one small armor plate, and at least 22 Hz fire rate. Because 2022 rules count swerve steering motors in the power limit, the team suggests trying a layout with two swerve modules instead of four.
- Hero focuses on long-range sniping: about 22 kg total, at least 60 degrees of upward pitch, 12 m spread within a small armor plate, 70% auto-aim hits and 33% lob shot hits. Planned changes include rubber-wheel projectile staging to stop double shots and a tensioner on the yaw timing belt.
- Engineer aims for a linked two-stage lift, driven by one motor, rising from 600 to 1000 mm. It compares a claw with a yaw axis (about 140 mm of catch height lost) with untested suction cups (no height lost, but ore may drop and a stalled vacuum pump can burn out).
- The engineer section compares options for ore grabbing, side shift, lift, ore storage, ore flipping and rescue, with pros and cons for each. This is useful for seeing the trade-offs even though the ore rules are from 2022.
- Rail sentry targets: 80% auto-aim hits at 10 m on small armor, over 50% against spinning robots at 8 m, and assembly within 30 s before a match. It also plans to detect rising darts by frame differencing and fill the air above the outpost with fire.
- Drone plan: the main target is the enemy sentry, from over 10 m. The team will test a friction wheel shooter with T-Motor F80 Pro motors, hold position without GPS using visual tags and optical flow, and weigh one or two Raspberry Pis against a mini PC to save weight.
- Dart plan: guide the dart with a camera, gyro and either fins or a momentum wheel, tracking the green guide light. Image reading should move off OpenCV VideoCapture to raise frame rate. The guidance part alone is budgeted at 20,000 (currency not stated, presumably RMB).
- Radar plan: replace inaccurate affine-transform positioning with LiDAR and camera-only 3D methods (15 cm target), and use two-layer asynchronous YOLO to read robot numbers. Separately, the team states its existing vision ranging is within 20 cm at 5 m with one camera and 5 cm at 7 m with two.
- The mechanical group admits that drawings were passed on only through chat files and senior members, so each year redesigned mature parts or repeated mistakes. It is trying SOLIDWORKS PDM plus a 2 TB backup disk, with license and Windows 11 problems still open.
- Robot development runs from concept through design review, drawings, a second review by the whole team, machining, module tests and full tests to a final archive. If an accepted feature fails later, all of its tests are repeated.
- Management rules are strict: fingerprint attendance (20 hours in a normal week, 8 hours a day on holidays), weekly reports and rewards based on logged hours. A third unexplained shortfall in hours leads to being asked to leave.
- The sponsorship section works from a budget of 500,000 RMB. A title sponsor is asked for at least 40% (200,000 RMB), and the plan lists what each sponsor level receives, including logo positions on robots and shirts.

## Where to look

| Pages | Topic |
|---|---|
| 9-11 | 2022 rule changes and their effect |
| 12-17 | Infantry plan, including balancing and autonomous infantry |
| 17-21 | Sentry plan |
| 21-27 | Hero plan |
| 27-42 | Engineer plan and mechanism comparison |
| 42-50 | Drone plan |
| 50-54 | Dart and dart launcher plan |
| 54-57 | Radar station plan |
| 57-62 | Technical abilities the team has and wants |
| 63-79 | Team structure, roles and staffing |
| 79-83 | Recruiting, knowledge handover and training |
| 85-89 | Funding sources, tools and equipment lists |
| 89-101 | Collaboration tools and reference links |
| 101-103 | Finance records, purchasing and reimbursement |
| 103-110 | Publicity and sponsorship plan |
| 110-125 | Review process, testing, attendance and other team rules |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
