# China University of Petroleum (East China) RPS Team: RM2023 Season Review

<!-- source: https://bbs.robomaster.com/article/9423 -->
<!-- section: team-admin/season-plans -->
<!-- about: Frank RM2023 season review from the RPS team covering goals against results for every robot, staffing mistakes, budget overruns and team rules. -->

End-of-season review of RoboMaster 2023 by the RPS team, published August 2023. It compares planned and actual results for every robot, staffing, budget and team rules, and is frank about failures. Rules have changed since 2023, so treat its rule analysis as history.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202309/08/211601zf9vfu55uznhuuzf.attach/%E4%B8%AD%E5%9B%BD%E7%9F%B3%E6%B2%B9%E5%A4%A7%E5%AD%A6%EF%BC%88%E5%8D%8E%E4%B8%9C%EF%BC%89RPS%E6%88%98%E9%98%9F%E8%B5%9B%E5%AD%A3%E6%80%BB%E7%BB%93.pdf) · [Forum post](https://bbs.robomaster.com/article/9423) · 66 pages · RPS, China University of Petroleum (East China) · 2023

## Key points

- Result against goal: the team aimed for the national top 16 but lost in the repechage after reaching the top 16 of the North regional. It blames unstable robots, weak and unstructured testing, inexperienced operators and staff changes that left about half a season of real preparation.
- Hero: a lead-screw pitch axis (self-locking), iron weights on the friction wheels and a second-stage feeder wheel gave 60-90% hits on the outpost from 12 m at the regional. After a late change of friction wheels and a new operator, this fell to 5-10% in the repechage.
- Hero side effects: the lead screw limited pitch travel too much for lob shots at the base. The second-stage feeder wheel wore quickly, let 42 mm projectiles slip out and was slow to replace. A stretched yaw timing belt caused backlash and clicking.
- The pneumatic hero was dropped. It was given to a newcomer with no background, and muzzle speed never reached the 14 m/s target (one section says it stayed under 10 m/s). The team's lesson is to develop a conventional hero in parallel.
- Infantry: swerve chassis handled most terrain and ramp jumps succeeded over 95% of the time, but the robot could roll over when descending a drop slowly. That case was not tested early, so it was found too late to fix. The balancing infantry never became match-ready.
- Gimbal response: a Kalman filter fills in between vision frames, and its speed estimate is used as feedforward to the speed loop. On the sentry, a new neural network also raised auto-aim output from 60 to 120 Hz, and reported hit rate rose from about 45% to 80%.
- Sentry navigation: a cheap single-line LiDAR, partly blocked by the structure, gave skewed maps and bad relocalization. A multi-line LiDAR fixed mapping, but code was barely tested and worked only on the red side. One person had both navigation and the full-robot state observer.
- Engineer: the arm managed the hardest ore exchange level and the robot stored two ores. Catching gold ore in the air was dropped because the Unitree A1 motor could not drive the arm. Relay boards burned out several times before a 40 A design proved stable.
- Dart: unguided darts hit the outpost about 3 times in 4 in testing. Radar station: rough single-camera positioning worked, but armor plate IDs were often misread; fix recognition first. Drone: it hovered indoors on an A3 flight controller, but jams, spread and weak auto-aim meant it never took down the outpost.
- Money: usable funds were about 250,000 yuan and spending about 350,000, including 50,000 paid by students to attend. About 50,000 was still owed to students. Infantry is listed at 60,000 against 50,000 planned (its own chapter says 45,000 against 25,000); hero and sentry 20,000 each against 15,000.
- Cost control: the team bought a milling machine that can cut nearly half of its plate stock, and added group leader and captain approval before any purchase, after order mistakes cost thousands of yuan the season before.
- Team rules: 20 hours of work plus 10 hours of study per week, a 30-point score reviewed every two weeks, and removal after three last places in a row. Attendance rules clashed with classes and were nearly abandoned by the repechage.

## Where to look

| Pages | Topic |
|---|---|
| 5-6 | Results against goals and main causes |
| 6-11 | Technical goals, gaps and lessons by group |
| 11-16 | Team building, recruiting and training review |
| 17-21 | Team culture activities by quarter |
| 22 | 2023 rule changes as the team read them |
| 22-28 | Infantry, including swerve and balancing |
| 28-33 | Sentry: auto-aim and navigation |
| 33-35 | Engineer |
| 36-39 | Hero: lead screw, feeder and pneumatic attempt |
| 39-41 | Drone |
| 42-43 | Dart and dart launcher |
| 44-45 | Radar station |
| 46-50 | Team roles and requirements |
| 51-54 | Resources and collaboration tools |
| 55-60 | Budget, cost control and sponsorship |
| 61-64 | Team rules, meetings, attendance and purchasing |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
