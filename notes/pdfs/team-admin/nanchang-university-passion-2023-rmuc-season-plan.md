# Nanchang University Passion 2023 RMUC season plan

<!-- source: https://bbs.robomaster.com/article/9230 -->
<!-- section: team-admin/season-plans -->
<!-- about: Full 2023 season plan from Nanchang University with targets for every robot, technology plans, training syllabus and a stage-gate review process. -->

129-page RMUC 2023 season plan by Nanchang University's Passion team, dated December 2022. It covers rule analysis, targets for every robot, technology plans, training, budget and team rules. These are plans, not results, and later seasons changed the rules it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202212/21/203857vo3wjymrflf3pyzk.attach/南昌大学%2BPassion战队%2B赛季规划.pdf) · [Forum post](https://bbs.robomaster.com/article/9230) · 129 pages · Passion, Nanchang University · 2023

## Key points

- Goals: at minimum get out of the regional into the national top 32, ideally reach the top 8. The team wants about 40 people at a 4:6 ratio of main to trainee members, and admits earlier seasons suffered from schedule slip.
- Infantry targets: 18 kg with referee system, 3.5 m/s, 35.5 degree slopes, at least 400 projectiles, and spread within a 50 mm circle at 5 m. Bottom feed is chosen to cut gimbal inertia, with a second feed stage to steady projectile entry into the friction wheels.
- The team had never built a balancing infantry and saw that as a major gap. Its first design uses a five-bar leg with two motors to jump a 200 mm step, because wheel motion is easier to solve and motor torque is lower than with a three-bar leg.
- Sentry: omni wheels for low power loss while spinning, and bottom or semi-bottom feed because 750 projectiles weigh about 2.4 kg. Two barrels firing together give 32 Hz for 3 s, then 16 Hz sustained; alternating barrels hold about 16 Hz without the burst.
- Sentry navigation was a blank area for the team. The plan is a 2D LiDAR grid map, Cartographer pure localization to correct drift from wheel slip and spinning, and move_base sending x, y and yaw speeds to the embedded controller.
- Hero targets: under 26 kg, 70 projectiles, and every shot on a small armor plate at 8 m. Lob shots at the base were judged out of reach at first, so work centers on hitting the outpost from about 11 m; the old top-feed hero is the fallback if the bottom-feed one is unstable.
- Engineer economics: 2022 regional wins used about 41 large and 902 small projectiles, or 1512 coins per round. With only five silver ores, level 3 exchange yields about 1925 coins including income, so level 4 is the target if remote purchases are needed.
- Engineer arm: the exchange slot is 240 mm square and the ore 200 mm, so little error is allowed. The plan keeps suction cups, adds end joints and compliance for tilted ore, uses DH-based inverse kinematics, and adds vision to read the slot pose.
- Dart: the outpost is 15.96 m away and the base 25.44 m, so range must reach 28 m. The launcher uses two friction wheel stages and ball-screw yaw and pitch, aiming for a 75% outpost hit rate; rubber bands and springs are compared as alternatives.
- Supercapacitor: the 2022 board lost energy through two DC/DC stages, could not use charge below about 10 V, and could not fill a 24.3 V bank from a 22-26 V battery. The fix is one bidirectional buck-boost converter between the battery/chassis side and the capacitors.
- Power rune: least-squares fitting of the large rune's sine speed curve was slow and sensitive to noise, so the team plans RANSAC. Its practice rune also gets a custom STM32F407 board and key switches in place of vibration sensors that misread hits.
- Reviews use a stage-gate process, Gate 0 (project start) to Gate 5 (testing done). Each gate lists required files, check questions and reviewers, and ends in pass, kill, hold or recycle. Design reviews allow 5 min of talk and 15 min of questions per mechanism.
- Funding listed: 80,000 yuan from innovation projects, 30,000 from the school and 500 from alumni, plus a 50,000 yuan sponsorship target. Purchases over 400 yuan need a written request to the advisor.
- Training plans are detailed enough to reuse: a four-week SolidWorks block with weighted grading, C then STM32 labs with a time for each, a three-stage hardware track, and C++, OpenCV, Ubuntu, CMake and Git for vision. Trainees are paired one-to-one with senior members.

## Where to look

| Pages | Topic |
|---|---|
| 8-12 | 2023 rule changes: field, economy, engineer and sentry |
| 13-18 | Infantry and balancing infantry targets, design and schedule |
| 18-22 | Sentry design choices and firing rate comparison |
| 23-26 | Hero targets, feed choice and lob shot problems |
| 27-36 | Engineer economy analysis, function table and schedule |
| 36-40 | Dart and launcher requirements and launch method comparison |
| 41-45 | Drone targets and radar station modules |
| 45-47 | Operator UI and disconnect detection with LEDs |
| 48-49 | Sentry mapping, localization and navigation plan |
| 50-52 | Supercapacitor redesign and practice power rune hardware |
| 53-58 | Gimbal control, RANSAC rune fitting and engineer arm |
| 63-75 | Training syllabus for mechanical, embedded, hardware and vision |
| 76-86 | Resources, Git workflow, file storage and progress tracking |
| 87-97 | Cost control, purchasing, publicity and sponsorship |
| 100-104 | Stage-gate review process and design review rules |
| 115-129 | Workshop equipment rules, attendance points, handover and safety |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
