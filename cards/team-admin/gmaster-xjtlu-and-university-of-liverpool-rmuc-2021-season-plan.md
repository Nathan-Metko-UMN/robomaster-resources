# GMaster (XJTLU and University of Liverpool) RMUC 2021 season plan

<!-- source: https://bbs.robomaster.com/article/8477 -->
<!-- section: team-admin/season-plans -->
<!-- about: GMaster's RMUC 2021 season plan with goals, staffing, weeks and budgets per robot, plus its testing, code management and sponsorship methods. -->

Season plan by GMaster, the joint team of Xi'an Jiaotong-Liverpool University and the University of Liverpool, for RMUC 2021. It covers all robots, staffing, budgets, sponsorship and testing. It is a plan, not a results report, and later seasons changed the rules it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202108/27/164057ocfccv99z2c2c924.attach/GMaster%20%E8%B5%9B%E5%AD%A3%E8%A7%84%E5%88%92%202021.pdf) · [Forum post](https://bbs.robomaster.com/article/8477) · 42 pages · GMaster, Xi'an Jiaotong-Liverpool University and University of Liverpool · 2021

## Key points

- Each robot has a table of people, weeks and cost per module. Infantry gimbal, chassis and shooter each get one mechanical and one embedded member, 5 weeks and about 2,000 (currency not stated, presumably RMB), not counting leftover stock. Infantry auto-aim gets one vision member, 10 weeks and 6,000.
- Infantry: use finite element analysis to rank parts by required strength, then in low-stress spots use epoxy board instead of fiberglass plate, or 3D prints instead of CNC parts. Other plans are a self-developed dual-damper suspension, a slip ring for spinning, a supercapacitor and a balancing version with PID control.
- Sentry: try two barrels stacked vertically. The upper one gets more elevation and range to shoot down darts, the lower one a wide view for ground robots. The chassis must work within 30 W plus a 200 J energy buffer, and the gimbal should detach quickly for repairs.
- Hero: feed 42 mm projectiles from below to lower the center of gravity, raise the chassis and redesign the suspension for rough ground, and add gravity compensation to the infantry auto-aim. Long range matters because the sniper spot gave 2.5 times damage to the outpost and base in 2021.
- Engineer: 2021 rules replaced ammo pickup with ore mining, so the gripper is new. The 2020 electric lift and pneumatic grip stay, ore and obstacle blocks may need separate grippers, and card and towing rescue are both tested first. The gripper is the costliest engineer module: three people, 5 weeks and 6,000.
- Drone and dart: the drone needs a lighter frame, a gimbal that stays steady while firing, and a jam-free feed at a high fire rate. The dart plan uses a pneumatic launcher, light and simple darts with spares, a small circuit board and fast control, because the flight is short.
- Radar station: a neural network detects whole robots instead of armor plates, while classical vision finds the fixed field tags used to compute map positions. About 15 FPS is considered enough, and the plan stresses accuracy so that false reports do not mislead the team.
- Testing goes from single functions to inspection self-check, performance, vision, integration, robustness and sparring against two infantry. Faults go into an FMEA-style log with cause, effect, linked functions, fix and prevention, to stop blind debugging and repeated mistakes.
- Tools: CODING hosts embedded and vision code. The vision group uses forks, merge requests, code review and Jenkins builds, with English comments to avoid encoding problems and help both campuses. Other files go to a private NAS plus OneDrive. SVN for SolidWorks files was planned but not yet in regular use.
- Admitted weak points: experienced members are mostly senior students with little time, and new members lack debugging, OpenCV and complex PCB experience. Five of the eight vision members are new. The existing auto-aim ran at about 60 fps and was to be rewritten.
- Sponsorship runs in five phases from September 2020 to July 2021: recruit staff, prepare material and practice pitches, first round, second round, then sign contracts. The goal is for sponsors to supply over 40% of team resources, in return for advertising space and access to talent.

## Where to look

| Pages | Topic |
|---|---|
| 5 | Team culture and season goals |
| 6-10 | Infantry plan, budget and staffing |
| 10-13 | Sentry plan with dual barrels |
| 13-16 | Hero plan |
| 16-19 | Engineer plan and mining gripper |
| 20-22 | Drone plan |
| 23-24 | Dart system plan |
| 24-26 | Radar station plan |
| 27-29 | Team roles and structure |
| 30-31 | People and resources, weak points |
| 31-33 | Collaboration tools, backups, finance |
| 34-36 | Publicity and sponsorship timeline |
| 37-39 | Reviews, test list and fault log method |
| 39-40 | Lab safety, promotion and team culture |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
