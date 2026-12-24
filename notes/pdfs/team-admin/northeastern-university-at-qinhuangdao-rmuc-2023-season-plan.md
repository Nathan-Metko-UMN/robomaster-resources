# Northeastern University at Qinhuangdao: RMUC 2023 season plan

<!-- source: https://bbs.robomaster.com/article/9229 -->
<!-- section: team-admin/season-plans -->
<!-- about: RMUC 2023 season plan from a small Chinese team, with design choices for every robot, admitted 2022 faults, training, budget and team rules. -->

A 94-page season plan for RMUC 2023, released in December 2022 by a small team entering its third season. It covers rule analysis, plans for every robot, skills, staffing, training, money and team rules. It relies on 2023 rules, which later seasons changed, and it reports plans, not final results.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202212/20/171329l4u52u1cx8q1j2g4.attach/%E4%B8%9C%E5%8C%97%E5%A4%A7%E5%AD%A6%E7%A7%A6%E7%9A%87%E5%B2%9B%E5%88%86%E6%A0%A1%E5%BE%81%E9%BE%99%E5%87%8C%E6%B2%A7%E6%88%98%E9%98%9F%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/9229) · 94 pages · Zhenglong Lingcang team (formerly Yinglian sudo), Northeastern University at Qinhuangdao · 2023

## Key points

- Goal: reach the national top 32 at minimum and push for the top 16, after two years without leaving the group stage. The two big technical bets are a balancing infantry and the new fully automatic sentry.
- Infantry: 14-15 kg with referee system, omni wheels with built-in motors and top ammo feed. The adaptive suspension is dropped, and pitch moves from a GM6020 with a four-bar linkage to a direct-drive 6012 motor for more torque and very low backlash.
- A second infantry design feeds projectiles through the gimbal center, using a through-bore slip ring and the hollow GM6020, with a 17 kg limit. They chose an external side feed chain over a gooseneck one.
- The team lists its 2022 infantry faults: slow spinning on mecanum wheels, an oversized and heavy omni-wheel frame, occasional jams that could not be cleared, hard maintenance, and outer guards that broke in collisions.
- Claimed 17 mm shooter result: spread within a 5 cm circle at 5 m at about 20 Hz, ignoring rare outliers from projectile collisions. The top-feed feeder wheel runs without jams up to 25-30 Hz.
- Balancing infantry: two wheels, Watt-linkage suspension and a 10-11 kg target to limit weak acceleration in hard turns and stops. Control starts with LQR, then variable-gain LQR or LQR plus PID. 3508 motors are tried first, with 9025 direct drive as backup.
- Hero: swerve chassis for short, fast moves, but the 6020 is judged too inefficient for steering, so a 3508 rotor is used. They keep 60 mm friction wheels on 3508 motors and blame lob-shot error mostly on feed chain smoothness and feeder drag.
- Hero needs: at least 70 mm ground clearance and a 30 degree approach angle, because many 2022 heroes tipped over or got stuck on steps. The magazine should hold 70 or more projectiles. Their own heroes jammed badly in both earlier seasons.
- Engineer: ore exchange difficulty matters more than winning gold ore, so the target is a stable level 3 and an attempt at level 4. The design has a two-stage straight lift, 500 mm X travel, at least 320 mm Y travel each way, a differential pitch/roll wrist and a vacuum suction cup.
- Supercapacitor: a buck converter feeds the capacitors and chassis. Power switches back to the battery below about 13 V, where C610 ESC undervoltage protection stops the chassis, and a separate module absorbs braking back-EMF. Output was still too low for a ramp jump.
- Sentry: built from a standard infantry, with a pre-made field map, ORB_SLAM localization, ego_planner path planning and a decision tree. The existing YOLOv5 detector reaches 40 fps on a TX2 with TensorRT.
- Software lessons: vision code versions were tracked from memory in 2022, which cost a lot of testing time, so they moved to a self-hosted GitLab. Embedded code also moves to an RTOS because control timing was not guaranteed before.
- Money: the school allowed about 200,000 RMB in 2022, but only 150,000 was spent because cash flow was slow. Sponsors gave 13,000 and 50,000 RMB plus two 3D printers. Purchases over 300 RMB need approval, and members share short-term cash gaps.
- Recruiting runs twice a year, in July-September for students with skills and September-November for beginners, with 3-4 weeks of training and usually a final project. In a survey, 47.5% of recruits found the team through school events and 20% through online media.

## Where to look

| Pages | Topic |
|---|---|
| 4 | Season goals, strengths and expected difficulties |
| 11-13 | 2023 rule changes and what they mean for design |
| 14-21 | Infantry and balancing infantry: faults, design, control, schedule |
| 22-28 | Automatic sentry: needs, software, navigation, schedule |
| 29-36 | Hero: swerve chassis, shooter, lob shot, schedule |
| 37-42 | Engineer: ore exchange, lift, arm, schedule |
| 43-45 | Dart and dart launcher |
| 46 | Radar station |
| 47-50 | Drone |
| 51 | Operator UI plan |
| 52-57 | Skills in hand and skills to develop, by technical group |
| 57-65 | Team structure, roles and headcount |
| 65-69 | Recruiting data and training programs |
| 70-78 | Inventory, software tools and learning links |
| 78-86 | Budget, purchasing, publicity and sponsorship timeline |
| 87-93 | Team rules: project approval, meetings, attendance, rewards and penalties |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
