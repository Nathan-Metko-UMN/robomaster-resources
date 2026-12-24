# SUSTech ARTINX 2021 RMUC Season Plan (v2.0)

<!-- source: https://bbs.robomaster.com/article/7747 -->
<!-- section: team-admin/season-plans -->
<!-- about: SUSTech ARTINX's 2021 season plan, with robot goals and budgets, role descriptions, training syllabus, project tools and team policies. -->

67-page season plan by ARTINX, the RoboMaster team of Southern University of Science and Technology (SUSTech), dated December 2020. It covers rule analysis, plans for every robot, budgets, roles, tools and team policies. The rules are from 2021 and have changed since, so the management half has aged better.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202012/04/143543yeyaq3b2e118r1q1.attach/RoboMaster%202021%20%E5%8D%97%E6%96%B9%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%A6%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92v2.0.pdf) · [Forum post](https://bbs.robomaster.com/article/7747) · 67 pages · ARTINX, Southern University of Science and Technology (SUSTech) · 2021

## Key points

- Rule reading for 2021: ore now buys all ammo, so losing the fight for the 5 large ores can starve the whole team. They rate 42 mm as 2.7 times as efficient as 17 mm against buildings, so the economy lead becomes an attacking lead.
- They list 10 uses for the 3.4 kg, 1 m obstacle blocks, such as filling the ramp jump gap, building shortcuts to enemy high ground and blocking the bumpy road. They rank clearing blocks at least as important as placing them.
- The automatic infantry gets top priority: 30 m/s muzzle speed, 120 W chassis power and 500 rounds. Targets are hit rates above 90% (still), 60% (moving) and 50% (spinning), position error within 0.5 m and feedback within 1 s.
- Its planned software builds on DJI's RoboRTS, with stereo ORB-SLAM2 for localization, optional radar station data and A* global planning that treats blind spots and enemy crossfire as high cost. These are plans; no test results are given.
- Balancing infantry stays an experiment. The team sees design potential and a possible fast attacker role, but the 50% cooling bonus is modest and a robot knocked over in a collision cannot fight back. Two-wheel, mecanum and wheel-legged chassis are on the test list.
- Listed budgets in yuan: hero 11,800; engineer 29,000; infantry 17,000; drone 34,500; sentry 11,800. The dart total is printed as 7,500, but its items (3,000 + 2,500 + 3,000) add up to 8,500.
- Radar station targets: map error under 0.1 m for own robots and 0.5 m for enemies, automatic infantry responding to commands within 2 s, computer under 750 W, and a sensor unit within 10 kg, ideally light enough to carry in one hand.
- Tool choice: Feishu, DingTalk and ONES were rejected over clutter, a 30-user limit on Feishu's free OKR plug-in (the team has 43 members) or weak wiki support. They chose self-hosted Nextcloud on the team NAS, plus GitLab for embedded code.
- File rules worth copying: one GitLab project per robot generation covering all its main controllers, and match robots run only the master branch. For CAD, do final assembly on one computer and copy shared standard parts locally to avoid broken links.
- Each project passes through request, needs review, project approval, design review, design and physical validation. A review panel can stop it at several points, and finished or failed work is archived.
- Training is short and project-based: 8 mechanical lessons in about a week, 19 embedded lessons over a month ending in a chassis, gimbal and auto-aim project, and about 33 vision lessons from Linux and C++ to ROS.
- Attendance is strict: 9:00 to 22:00 every day outside class, with three days off before each exam. Members whose projects are on schedule are not held closely to it, while trainees who miss training more than twice are asked to leave.

## Where to look

| Pages | Topic |
|---|---|
| 4-5 | Team culture and season goals |
| 6-8 | 2021 rule analysis and obstacle block tactics |
| 8-13 | Hero and engineer plans with budgets |
| 13-17 | Infantry, balancing infantry and automatic infantry |
| 17-21 | Drone and sentry plans |
| 21-24 | Dart and radar station requirements |
| 25-31 | Team structure and role descriptions |
| 32-36 | Equipment, parts and machining inventory |
| 37-43 | GitLab, NAS and Nextcloud workflow |
| 43-45 | Reference list with links to other teams' open-source work |
| 45-46 | Purchasing and cost control |
| 47-51 | Publicity, recruiting and sponsorship |
| 52-57 | Review process, purchasing, meetings and OKR templates |
| 57-61 | Recruiting steps and training syllabus |
| 62-64 | Attendance, evaluation and test procedure |
| 65-66 | Team charter |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
