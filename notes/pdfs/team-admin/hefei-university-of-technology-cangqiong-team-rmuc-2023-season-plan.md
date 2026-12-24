# Hefei University of Technology Cangqiong team: RMUC 2023 season plan

<!-- source: https://bbs.robomaster.com/article/9215 -->
<!-- section: team-admin/season-plans -->
<!-- about: RMUC 2023 season plan from Hefei University of Technology with robot design choices, schedules, team roles, training, purchasing and sponsorship rules. -->

Season plan published in December 2022 by the Cangqiong team of Hefei University of Technology for RMUC 2023. It covers robot plans, team structure, training, budget, sponsorship and team bylaws. It relies on 2023 rules, which later seasons changed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202212/15/205111wrarohoa2heojaz0.attach/%E5%90%88%E5%B7%A5%E5%A4%A7%E8%8B%8D%E7%A9%B9%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92.pdf) · [Forum post](https://bbs.robomaster.com/article/9215) · 74 pages · Cangqiong, Hefei University of Technology · 2023

## Key points

- The team blames its poor reliability in the two previous seasons on robots built late, too little embedded control testing (especially abuse testing) and almost no vision testing. The 2023 fix is strict schedule control so control and vision get real debugging time.
- Balancing infantry: a conventional balancing robot comes first, with wheel-legged work limited to modeling and simulation unless money allows. Three-loop PID and LQR are both tried and the better one kept. A slider helps balance and acceleration, and off-ground detection helps ramp jumps.
- Sentry: reuses an improved, lighter infantry chassis to leave more time for algorithms. The plan is 2D SLAM with a single-line LiDAR fused with IMU and odometry, chosen for stability and cost, plus a gimbal that switches between two barrels.
- Hero: fixes listed are concave friction wheels for low muzzle speed, an adjustable projectile hard stop against jams and dropped projectiles, a lower feeder motor reduction ratio for steadier feeding, a yaw belt tensioner and a stiffer pitch linkage.
- Engineer: vacuum pump and suction cups replace a claw because the exchange slot is only 240 x 240 mm for a 200 mm ore cube. It adds sideways travel of about +/-255 mm plus pitch and roll joints on DAMIAO motors, whose absolute encoders remember zero.
- Engineer lift: chain and sprocket with a tensioner replaces the timing belt, in two stages. Last season's robot tipped forward when grabbing ore and its wheels splayed outward, so both are priority fixes. New recruits build the practice exchange station as training.
- Dart: the old launcher had weak soft-material dart guides, vibration and a loose pitch hinge. The new one uses plates with bearings as guides, a larger base and a bigger bearing. Spinning unguided darts get priority over guided ones, with simulation before live tests.
- People: about 30 core developers is the target. The role table lists 10 mechanical, 11 embedded control and 4 vision members plus group leads, and a reserve squad of 10 mechanical, 10 control, 4 vision and 2 operations trainees.
- Recruiting: autumn intake takes beginners, trains them and selects through an on-campus competition. Spring intake takes students with some background. Exceptional students can join directly with a one-month trial. Control candidates build a balancing car in one month.
- Money: the school provided 140,000 RMB for development, travel and operations. The sponsorship goal is at least 3 partners worth over 20,000 RMB. Purchases need a request form, group lead signature, captain review and teacher approval.
- Tools: the team left ONES because of its user limit and moved tasks, weekly reports and documents to Tencent CODING DevOps. Everyone can view all tasks but edit only their own, and new members' documents need review by a veteran.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Goals, last season's problems, progress tracking |
| 10-13 | Rule analysis, infantry and balancing infantry |
| 13-15 | Sentry design and schedule |
| 15-18 | Hero needs, module fixes and schedule |
| 19-24 | Engineer: ore rules, mechanism choices, schedule |
| 24-30 | Dart and dart launcher |
| 31-32 | Radar station, drone, operator UI |
| 33-36 | Team roles and headcount |
| 36-42 | Recruiting, training and selection by group |
| 43-45 | Available resources and collaboration tools |
| 45-49 | CODING DevOps setup, permissions, progress rules |
| 49-51 | Reference links to papers and open-source designs |
| 51-55 | Budget, purchasing and reimbursement |
| 56-60 | Publicity channels and calendar |
| 60-65 | Sponsorship plan and benefit tiers |
| 66-73 | Team bylaws, attendance, rewards and penalties |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
