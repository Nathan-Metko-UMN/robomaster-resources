# Guilin Univ. of Electronic Technology, Evolution team: RMUC 2022 season plan

<!-- source: https://bbs.robomaster.com/article/8675 -->
<!-- section: team-admin/season-plans -->
<!-- about: 2022 RMUC season plan from Guilin's Evolution team: design goals for every robot, supercapacitor ideas, per-robot budgets, training and team rules. -->

Full 2022 University Championship season plan (Dec 2021) by the Evolution team of Guilin University of Electronic Technology, a top-eight team in 2021. It covers every robot, budget, staffing and team rules. It is a plan, not test results, and later seasons changed the rules it relies on.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202112/01/165642zm2573557r26l5mw.attach/%E6%A1%82%E6%9E%97%E7%94%B5%E5%AD%90%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%A6Evolution%E6%88%98%E9%98%9F%E8%A7%84%E5%88%92%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/article/8675) · 146 pages · Evolution, Guilin University of Electronic Technology · 2022

## Key points

- Rule reading: larger bumpy-road areas make suspension a priority and weaken spinning. Cheaper hero shots from the sniping point (10 coins back per 42 mm round) move the fight to high ground, and each dart hit blanks enemy operator screens for 10 s.
- Balancing infantry: two-legged wheeled chassis with Unitree A1 joint motors, chosen after Adams torque simulation, plus hub motors from sponsor Benmo. A torsion spring at the knee offloads the joint motor. LQR control handles balance, and the legs act as active suspension and jump.
- Supercapacitor: last season the battery path shut off while the capacitor discharged, wasting chassis power. Example: a 200 W, 10 s move uses 2000 J from the capacitor alone, but adding 50 W from the chassis leaves 500 J, at least 3 s more.
- Two ways to run battery and capacitor in parallel are compared. The ideal-diode controller option is safe and stable but gives less control, so it needs a controllable high-power supply on the capacitor side, which is hard to design.
- Sentry: two independent 360-degree gimbals. The upper magazine moves into the chassis because its inertia slowed the upper gimbal. A brake that stores energy against the rail posts speeds up reversals. Targets: 30 rounds/s and landing points within a 10 cm circle at 12 m.
- Hero: friction-wheel and pneumatic versions are both planned. The pneumatic one is more precise but cannot spin and fires slowly. Feed advice: make chain length a whole multiple of the projectile diameter and keep the channel about 46 mm wide for 42 mm rounds.
- Dart: friction wheels replace last season's rubber bands for steadier, quickly adjustable launch speed, with stepper motors for yaw and pitch. Two darts are planned: a purely mechanical one and one guided by a Raspberry Pi and tail propeller. Goal: 4 darts in 15 s.
- Budget per robot in RMB: manual or automatic infantry 26,849; friction-wheel hero 35,487; pneumatic hero 37,807; dart system 7,666. Shared tools, stock and practice field come to 101,927, of which the field is 40,000.
- Funding: the university gives 500,000 RMB for RoboMaster plus 100,000 for competition travel. Sponsorship is small by comparison: one motor company gives 2,000 RMB cash and motors worth 12,000 RMB in return for logos and media posts.
- Management: the team admits that tracking tasks by hand and on paper was slow and inefficient last season. It moves tasks to ONES and keeps DingTalk for attendance and purchase approval. Weekly progress must be shown by photo or video.

## Where to look

| Pages | Topic |
|---|---|
| 9-14 | Rule analysis by operators and each technical group |
| 14-26 | Infantry: standard, balancing and automatic |
| 26-33 | Sentry |
| 33-40 | Hero: friction-wheel and pneumatic |
| 40-46 | Engineer |
| 46-50 | Dart and dart launcher |
| 50-52 | Radar station |
| 52-58 | Drone |
| 58-62 | Operator interface, circuit boards, control and navigation |
| 63-65 | Supercapacitor and power control |
| 65-77 | Team roles, recruiting and training |
| 80-86 | Funding, sponsors and inventory |
| 98-107 | Links to other teams' open-source work |
| 108-121 | Budget tables and cost control |
| 121-132 | Publicity and sponsorship plan |
| 132-146 | Team rules, meetings, testing, attendance, expenses |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
