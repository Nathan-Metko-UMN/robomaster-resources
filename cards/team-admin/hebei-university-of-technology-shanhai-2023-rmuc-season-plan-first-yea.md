# Hebei University of Technology Shanhai 2023 RMUC season plan (first-year team)

<!-- source: https://bbs.robomaster.com/article/9212 -->
<!-- section: team-admin/season-plans -->
<!-- about: First-year team's 2023 RMUC season plan with low-cost robot design choices, tactics, schedules, a 15,600 yuan budget and team rules. -->

A 70-page season plan for RMUC 2023, dated December 2022, by a team founded in 2022 with no school funding and no inherited technology. It is a plan, not a results report, and its tactics are built on the 2023 rules, so check them against the current rulebook.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202212/15/121952vx8bzv6lzyj6jghr.attach/河北工业大学%2B山海机甲战队%2B规划文档.pdf) · [Forum post](https://bbs.robomaster.com/article/9212) · 70 pages · Shanhai Mecha Team (Shanhai Jijia), Hebei University of Technology · 2023

## Key points

- Best read as an example of a rookie team planning on almost no money: funds come from advisors and from members chipping in. The minimum goal is to finish the regional with every robot working and not lose every match.
- The project budget table totals 15,600 yuan: 9,800 for electronics (motors, ESCs, batteries, video link), 3,000 for vision hardware, 2,500 for mechanical parts and 300 for basic training supplies.
- Low-cost gimbal pitch axis for infantry and hero: one pair of KP08 pillow-block bearings, one pair of KFL08 flange bearings and a plain shaft, for under 50 yuan. The stated downside is bulk.
- Spring strips replace U-bearing hard stops for holding projectiles, to save money. Reliability was untested, so the team bought several thicknesses and left holes for two ball plungers in case centering was poor or jams appeared.
- Infantry friction wheels use two Snail motors, which run open loop; the team expects larger spread as a result. The hero uses two 4114 motors with closed-loop control to tighten spread.
- Hero and sentry use top ammo feed because the team could not afford the slip ring and lower feed path. The hero section says this gives up some firing angle and spinning, yet the tactics section still has the hero spin to escape.
- The sentry shares the infantry's single shooter. It is built taller, so its aluminum square tube frame is 1 mm thicker and its mass sits low to resist tipping; this had not been tested at the time of writing.
- Sentry tactic: attack the enemy outpost while invincible, then return to the patrol zone when its own outpost falls below 10% health. This simple logic was chosen to limit the algorithm and control workload.
- The engineer targets ore exchange levels 0 to 3, with storage for two ores plus one on the suction cup. The plan is to contest gold ore in the first 15 s and fall back to silver ore if that fails.
- The dart launcher uses friction wheels rather than rubber bands, for steadier launch speed without fade. Pitch is fixed between 40 and 50 degrees, and yaw uses a lead screw and guide rail with a laser sight.
- Infantry, hero, sentry and engineer share one schedule: study to mid-October, drawings by mid-November, first build in November, second version in December, tuning to February 19, stress and joint tests to mid-March, then final fixes and practice to May 15. The dart has its own timeline.
- The team lists 28 full members, 20 trainees and about 150 reserves. Since most full members are third-years who will leave, each trainee or younger full member is meant to coach about five reserves.
- Spending rules: up to 200 yuan is reimbursed on receipt, 200 to 500 yuan needs team discussion, and above 500 yuan goes to the advisor. Build purchases need a printed proposal signed by advisor, project manager and finance.

## Where to look

| Pages | Topic |
|---|---|
| 4-7 | Team situation, basic and stretch goals per robot, season targets |
| 13-21 | 2023 rule reading and match tactics per robot, with route diagrams |
| 22-25 | Infantry: low-cost gimbal, shooter problems, parts list, schedule |
| 25-28 | Hero: top feed, 4114 friction wheels, schedule |
| 29-32 | Sentry: requirements, cost compromises, vision tasks, schedule |
| 32-35 | Engineer: 2023 exchange levels, ore handling, schedule |
| 35-37 | Dart launcher design choices and schedule |
| 37-39 | Operator UI, debug tools and remote emergency power cut-off |
| 39-45 | Team roles, headcount, requirements and recruiting |
| 45, 58-62 | Training stages and linked mechanical, embedded and vision courses |
| 49-57 | File storage, chat groups and task tracking tools |
| 62-67 | Publicity plan, budget table and sponsor benefits |
| 67-69 | Attendance, decision, meeting, purchasing and finance rules |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
