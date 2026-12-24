# Xidian University IRobot: RMUC 2023 season plan

<!-- source: https://bbs.robomaster.com/article/9235 -->
<!-- section: team-admin/season-plans -->
<!-- about: Xidian University's RMUC 2023 season plan, with design plans and parts costs for each robot plus recruiting, training, budgeting and team rules. -->

The 72-page season plan of team IRobot (Xidian University, Xi'an), published December 2022 for RMUC 2023. It covers rule analysis, plans and parts lists for every robot, and how the team is run. It is a plan, not test results, and later seasons changed the rules it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202212/21/215753tvdk4k2detdiskvg.attach/%E8%A5%BF%E5%AE%89%E7%94%B5%E5%AD%90%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%A62023%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92%E5%BC%80%E6%BA%90.pdf) · [Forum post](https://bbs.robomaster.com/article/9235) · 72 pages · IRobot, Xidian University · 2023

## Key points

- Goals: reach the national finals as a minimum, top 8 at the regional, then top 16 nationally. In six earlier competitions the team reached the finals three times and went out at the regional twice.
- Rule reading: paid revives and remote ammo supply make coins matter more, so the team shifts effort to the engineer. The first gold ore can open a large coin gap within the first minute.
- Infantry: they add an omni wheel version with a Watt's linkage and tension-spring suspension, lighter than the mecanum one. Gimbal pitch target is 40° up and 30° down through a parallelogram linkage, kept within GM6020 torque.
- Jam fixes on the infantry: last season's feeder wheel jammed because its D-shaped clamp moved up and down. They add a hard stop, bearings in the ammo path and a taller feeder outer wall for high fire rates.
- Muzzle speed: fixed PID could not cope with differently worn projectiles and feeder backlash, so fuzzy PID is planned. For the large power rune, an extended Kalman filter should speed up the slow motion-curve fit.
- Hero: feed from below through a 44 mm path, a six-claw feeder wheel with bearings, and a one-piece aluminum tube (44 mm inside, 50 mm outside) through the slip ring. They plan to measure how friction wheel temperature affects spread.
- Engineer: a six-axis arm run through ROS, with plate-built links to save weight. The parts list has five joint motors at 1,911 yuan each and one at 2,500 yuan. Arm structures are to be simulated first to avoid wasted spending.
- Dart: friction wheel launcher with 31° to 45° pitch and two light gates to measure launch speed. The unguided target is landing within a 1 m diameter; a later dart adds a ducted fan, control surfaces, OpenMV camera and IMU.
- Recruiting: applicants need 92% on a 50-question rules quiz, then an interview, training and a small group car project. Embedded control candidates are assessed over several months, with people cut along the way.
- Cost control: fiberglass plate where strength is not critical, shared connector parts, one combined order for standard parts, and a store of reused old parts. Machining shops are asked to accept payment after the season.
- Attendance: fingerprint clock-in with a 20 h weekly minimum. Hours from 1:00 to 8:00 do not count, to discourage late nights; good attendance enters a prize draw and missed hours mean cleaning duty.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Season goals and management priorities |
| 9-13 | Rule analysis by robot type |
| 14-18 | Infantry plan, schedule, parts costs |
| 19-20 | Sentry parts list and challenges |
| 21-26 | Hero plan, schedule, parts costs |
| 26-28 | Engineer and arm plan |
| 29-32 | Dart and dart launcher plan |
| 33-34 | Radar station plan |
| 35-37 | Drone plan and parts list |
| 38 | Technology being developed for later use |
| 39-44 | Team structure and role descriptions |
| 45-51 | Recruiting and training |
| 52-58 | Code, drawing and project tools; file naming; resource links |
| 59-60 | Budgeting and cost control |
| 61-65 | Publicity calendar and sponsorship tiers |
| 66-72 | Team charter, reviews, meetings, purchasing, attendance |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
