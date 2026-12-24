# WMJ (Northwestern Polytechnical University) balancing infantry season plan, RM2022

<!-- source: https://bbs.robomaster.com/article/8766 -->
<!-- section: team-admin/season-plans -->
<!-- about: WMJ's 2022 plan for a balancing infantry robot, with design choices, schedule, staffing and budget. -->

Short 2022 season plan by team WMJ of Northwestern Polytechnical University for the infantry race and smart shooting event, balancing infantry group. It states plans only, with no test results. It dates from late 2021, so check its rule points against the current manual.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/28/195742uxcjyxebbuuyhjh1.attach/%E8%A5%BF%E5%8C%97%E5%B7%A5%E4%B8%9A%E5%A4%A7%E5%AD%A6WMJ%E6%88%98%E9%98%9F%E6%AD%A5%E5%85%B5%E7%AB%9E%E9%80%9F%E4%B8%8E%E6%99%BA%E8%83%BD%E5%B0%84%E5%87%BB%28%E5%B9%B3%E8%A1%A1%E6%AD%A5%E5%85%B5%E7%BB%84%29%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/8766) · 11 pages · WMJ, Northwestern Polytechnical University · 2022

## Key points

- Rule reading: 2022 added a balancing infantry version of the event and a heaving device during power rune activation. The team concluded it needed better self-balancing and stability, plus stronger auto-aim for the rune.
- Chassis plan: a balancing chassis with a movable center of mass, a smaller frame once new wiring is settled, and lightened carbon fiber plates. Wheels get vertical suspension or an experimental wheel-legged layout.
- Gimbal and shooter plan: a crossed roller bearing on the yaw axis to take ramp jump impacts, a quick-release gimbal for repairs, a reworked feeder wheel to cut jams at high fire rate, and tests of a three-point projectile preload. Barrel bore stays unchanged.
- Control plan: LQR for the ordinary balancing infantry, but a simpler two-loop PID (upright loop plus speed loop) for the version with a movable center of mass.
- Power rune: traditional detection was sensitive to field conditions and took long tuning before matches, so the team planned to switch to deep learning. First tests run in a simulator, then on the finished robot.
- Electrical plan: a modular slip ring using board-to-board connectors instead of KF terminals, a common wiring standard, a more efficient in-house digital power supply, and a supercapacitor on the balancing infantry.
- A TM200-1906-1105 gyroscope (listed at 800, presumably RMB) sits near the barrel on the ordinary infantry. Its absolute-angle feedback, used instead of motor angle, keeps the barrel direction fixed while the chassis shakes.
- Test approach: build a trial chassis from fiberglass and aluminum square tube so embedded control can tune early. Schedule: six weeks of design and trial tuning from Oct 25, 2021, two weeks of testing from Dec 5, a redesign over winter, five weeks of joint tuning from Mar 1, 2022, then fixes until the regional.
- Staffing is nine places: 3 mechanical, 1 infantry group lead, 2 embedded control, 1 hardware, 2 vision.
- Budget (currency not stated, presumably RMB): 5,000 mechanical parts, 20,000 electronics and motors, 5,000 tools, 7,110 lodging, 2,710 meals, 500 team building. Planned funding: 20,000 school, 20,000 sponsorship, 10,000 other contests.

## Where to look

| Pages | Topic |
|---|---|
| 3 | Rule analysis, mechanical and hardware plans |
| 4 | Hardware block diagram and gyroscope choice |
| 5 | Software, control algorithm and test plans |
| 5-6 | Schedule from October 2021 to the regional |
| 6-8 | Group duties and staffing |
| 8 | Team building and culture |
| 8-9 | Budget and funding |
| 9-10 | Reference links on balancing robots, supercapacitors and Kalman filters |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
