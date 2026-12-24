# Training new members

[Home](../README.md) › [Guides](README.md)

**In short:** Train in stages: 3 to 4 weeks of basics by technical group, then a contest inside the team or school, then supervised work on real robots<sup>[1](https://bbs.robomaster.com/article/9222) [2](https://bbs.robomaster.com/article/1316520) [3](https://bbs.robomaster.com/wiki/78920236/1974293)</sup>. Do not rely on self-study: TCN (Liaoning Petrochemical) lost over 60% of newcomers in one month that way and moved to a 4-week group course<sup>[4](https://bbs.robomaster.com/wiki/46351571/1884955)</sup>. Start with that course, checked homework, one mentor per 2 to 3 newcomers and one small robot contest<sup>[5](https://bbs.robomaster.com/article/1969866) [6](https://bbs.robomaster.com/wiki/46329876/1884608) [2](https://bbs.robomaster.com/article/1316520)</sup>.

If you just joined, go straight to the table of tasks for your group.

## Plan the season in six steps

1. **Count mentors before you recruit.** EGA (Fudan) allows at most 2 newcomers per mentor, and mentors need one full season of development<sup>[7](https://bbs.robomaster.com/wiki/50477308/1970103)</sup>.
2. **Week 1: rules and equipment.** TUP (Shenyang Aerospace) has newcomers study both, write a report and pass an online test<sup>[8](https://bbs.robomaster.com/wiki/21459839/1100130)</sup>. Rules change by season, so use the current manual.
3. **Weeks 1 to 4: group lessons.** ENTERPRIZE (HKUST) runs two a week, each 2 hours plus 1 hour of discussion<sup>[9](https://bbs.robomaster.com/article/813318)</sup>. Check work after every lesson and recheck fixes at the next<sup>[10](https://bbs.robomaster.com/wiki/104148053/2155895)</sup>.
4. **Test, with a retake.** TCN lost slow starters by dismissing them after one failure. It now plans a week of coached retraining and a second test<sup>[4](https://bbs.robomaster.com/wiki/46351571/1884955)</sup>.
5. **Contest: about 5 weeks to build.** DreamChaser (Beijing Institute of Technology) checks progress around week 3<sup>[2](https://bbs.robomaster.com/article/1316520)</sup>.
6. **Real work with a mentor.** At Nebula EGA, training ends when the newcomer can take over the mentor's module alone<sup>[7](https://bbs.robomaster.com/wiki/50477308/1970103)</sup>.

## What to learn first in each group

| Group | First month | Next | You pass when |
|---|---|---|---|
| Mechanical | CAD parts, assemblies, materials, 3D printing<sup>[3](https://bbs.robomaster.com/wiki/78920236/1974293)</sup> | Redraw last season's robot with a veteran<sup>[11](https://bbs.robomaster.com/article/1970261)</sup> | Your chassis model is complete and workable, with motors and wiring<sup>[12](https://bbs.robomaster.com/wiki/79756928/2000054)</sup> |
| Control | Blink an LED and run a timer on an STM32 microcontroller<sup>[3](https://bbs.robomaster.com/wiki/78920236/1974293)</sup> | Drive motors over CAN (the motor data bus); tune speed and angle control<sup>[3](https://bbs.robomaster.com/wiki/78920236/1974293)</sup> | A remote drives a motor, which stops safely on signal loss<sup>[10](https://bbs.robomaster.com/wiki/104148053/2155895)</sup> |
| Hardware | Design a minimal STM32 board<sup>[3](https://bbs.robomaster.com/wiki/78920236/1974293)</sup> | Solder and debug it; build a power meter<sup>[3](https://bbs.robomaster.com/wiki/78920236/1974293)</sup> | You can explain a small board and measure its power and clock<sup>[10](https://bbs.robomaster.com/wiki/104148053/2155895)</sup> |
| Vision | Find the light bars on armor plates (hit sensors) with OpenCV<sup>[3](https://bbs.robomaster.com/wiki/78920236/1974293)</sup> | Detect the full plate and estimate its position<sup>[3](https://bbs.robomaster.com/wiki/78920236/1974293)</sup> | Purdue: plate found in at least 90% of frames, point error score below 3<sup>[13](https://github.com/Sarcasticsquadd/Robomaster-onboarding)</sup> |
| Operations | Photos, one post and one poster ([TUP plan](../translations/team-admin/training/tup-publicity-training/tup-publicity-training.pdf)) | Edit a video, design a team shirt, read the [Sponsorship guide](sponsorship.md) and [Purdue's business handbook](https://broadleaf-hare-6e9.notion.site/rmpurduebussinesshandbook) | You can make simple photos, posts and videos alone |

**English homework you can use:**
- **Control, first task:** Northstar (Minnesota) has you spin a GM6020 motor by filling four code blocks, checked by unit tests<sup>[14](https://github.com/Northstar-Advanced-Robotics/northstar-intro)</sup>.
- **Control, weekly:** Triton Robotics (UC San Diego) assignments reach a small robot codebase by week 5<sup>[15](https://github.com/Triton-Robotics-Training/Embed-Training-2026)</sup>.
- **Vision:** Northstar has seven self-checking exercises that need only basic Python. Six run on a laptop (Windows, Mac or Linux); exercise 2 needs an NVIDIA Jetson<sup>[16](https://github.com/Northstar-Advanced-Robotics/Northstar-CV-Learning)</sup>.

## How much time and dropout to expect

- **Hours:** PIE (Capital Normal) teaches about 120 hours over 13 to 15 weeks<sup>[17](https://bbs.robomaster.com/article/146285)</sup>. FGT (Chongqing University of Education) plans 460 hours for control, October to May<sup>[18](https://bbs.robomaster.com/wiki/98109555/2002841)</sup>.
- **Time to usefulness:** EGA's September recruits usually need 2 to 3 months before they can own a module<sup>[19](https://bbs.robomaster.com/wiki/28708500/1263747)</sup>.
- **Dropout:** Kael Vanguard (Fujian University of Technology) kept 37 of 200 recruits from September 2025 to May 2026<sup>[6](https://bbs.robomaster.com/wiki/46329876/1884608)</sup>.

## Run a cheap contest

- Score mainly on collecting and placing blocks. Make vision a bonus, so teams without it can compete<sup>[2](https://bbs.robomaster.com/article/1316520)</sup>.
- Build the field from tape, sponge blocks and aluminum profile<sup>[2](https://bbs.robomaster.com/article/1316520)</sup>. RoboPioneers (China University of Petroleum, East China) spent 680 yuan in total in 2024<sup>[20](https://bbs.robomaster.com/article/810708)</sup>.
- Stock spare motors, boards and sensors. A burnt board cost one 2019 team its final<sup>[21](https://bbs.robomaster.com/article/6877)</sup>.
- Hold warm-up matches one week before, while faults can still be fixed<sup>[22](https://bbs.robomaster.com/article/5207)</sup>.
- Select people on how they work, not on the result<sup>[9](https://bbs.robomaster.com/article/813318)</sup>.

## Avoid these mistakes

- **Relying only on one-to-one mentoring.** It failed at two teams when mentors lacked time or teaching experience. Teach in groups and use mentors for questions<sup>[23](https://bbs.robomaster.com/article/813303) [24](https://bbs.robomaster.com/wiki/91166/28348) [6](https://bbs.robomaster.com/wiki/46329876/1884608)</sup>.
- **Skipping the full build.** HERO (HIT Weihai) dropped smart-car contests in 2026, and newcomers got worse at solving problems alone. Have them build one complete small system<sup>[25](https://bbs.robomaster.com/wiki/50445425/1969733)</sup>.
- **No robot to practice on.** Keep last season's robots, reset key parameters to zero and have recruits retune them<sup>[7](https://bbs.robomaster.com/wiki/50477308/1970103) [26](https://bbs.robomaster.com/article/6644)</sup>.
- **Mixing levels.** Kael Vanguard lost over 40% early and now splits recruits after a basic test<sup>[6](https://bbs.robomaster.com/wiki/46329876/1884608)</sup>.
- **Noticing dropouts late.** Ask mentors for weekly reports, then talk to the person at once<sup>[6](https://bbs.robomaster.com/wiki/46329876/1884608)</sup>.
- **No machine training.** TARS Go (Jilin) newcomers broke three print heads, costing about 400 yuan<sup>[27](https://bbs.robomaster.com/wiki/957031/59279)</sup>.
- **Code nobody can explain.** Whatever your AI policy, make trainees explain their code<sup>[28](https://github.com/unnc-aim/aim-2627-cpp-1-coursework) [29](https://github.com/0X5A0X480X52/hfut_rm_vision_training_materials)</sup>.

## Read next

- **[Northstar intro project: spin a GM6020 with a joystick](https://github.com/Northstar-Advanced-Robotics/northstar-intro)** `EN`: Start here for control: spin a GM6020 motor in English, with starter code and unit tests.
- **[Northstar CV course: armor plate detection from scratch in seven exercises](https://github.com/Northstar-Advanced-Robotics/Northstar-CV-Learning)** `EN`: Start here for vision: seven self-checking English exercises, from model file to 3D plate position.
- **[Triton Robotics 2026 embedded training: weekly labs up to yaw-oriented drive](https://github.com/Triton-Robotics-Training/Embed-Training-2026)** `EN`: Next step for control: weekly English assignments that build a small robot codebase with yaw-oriented drive.
- **[Beijing Institute of Technology campus contest kit: rules, referee software, circuit boards](https://bbs.robomaster.com/article/1316520)**: For contest organizers: rules, referee software and circuit boards, plus the training and contest schedule.
- **[HKUST ENTERPRIZE RM2026 internal competition package](https://bbs.robomaster.com/article/1938179)**: A second contest model: HKUST's internal competition package for mixed newcomer teams.
- **[DreamTeam embedded training program: zero coding experience to chassis control](https://bbs.robomaster.com/article/857264)**: Embedded course from zero coding to chassis control, with task documents, tests and reported results.

<details><summary>Sources (29)</summary>

1. [Tongji University SuperPower: RMUC 2023 Season Plan](https://bbs.robomaster.com/article/9222), 2022
2. [Beijing Institute of Technology campus contest kit: rules, referee software, circuit boards](https://bbs.robomaster.com/article/1316520), DreamChaser (Beijing Institute of Technology), 2026
3. [Three-stage new member training and selection plan](https://bbs.robomaster.com/wiki/78920236/1974293), Artisans (Anhui Institute of Information Technology), 2027
4. [TCN new member training process, from recruiting to full member](https://bbs.robomaster.com/wiki/46351571/1884955), TCN (Liaoning Petrochemical University), 2026
5. [Ling BUG RM2026 handover review: people, code framework, robot testing](https://bbs.robomaster.com/article/1969866), Ling BUG, 2026
6. [New member training: what failed in 2026 and the three-level fix](https://bbs.robomaster.com/wiki/46329876/1884608), Kael Vanguard (Fujian University of Technology), 2026
7. [New member training pipeline at Fudan Nebula EGA](https://bbs.robomaster.com/wiki/50477308/1970103), EGA (Fudan University), 2026
8. [TUP lab rules, workflow and mechanical design standards](https://bbs.robomaster.com/wiki/21459839/1100130), TUP (Shenyang Aerospace University), 2026
9. [Outstanding Captain Experience: HKUST ENTERPRIZE Team (2025)](https://bbs.robomaster.com/article/813318), 2025
10. [New member training stages, tests and roster selection for the 2027 season](https://bbs.robomaster.com/wiki/104148053/2155895), Polar Dragon (Shenzhen University of Information Technology; Shenzhen MSU-BIT University), 2027
11. [TDT handover review: captains, mentoring and schedule control](https://bbs.robomaster.com/article/1970261), TDT (Northeastern University, China), 2026
12. [New member training stages and selection tests by technical group](https://bbs.robomaster.com/wiki/79756928/2000054), Mas robot (Hebei University of Technology), 2027
13. [Armor detection onboarding project in C++, ROS and OpenCV](https://github.com/Sarcasticsquadd/Robomaster-onboarding), 2025
14. [Northstar intro project: spin a GM6020 with a joystick](https://github.com/Northstar-Advanced-Robotics/northstar-intro), Northstar (University of Minnesota), 2026
15. [Triton Robotics 2026 embedded training: weekly labs up to yaw-oriented drive](https://github.com/Triton-Robotics-Training/Embed-Training-2026), Triton Robotics (UC San Diego), 2027
16. [Northstar CV course: armor plate detection from scratch in seven exercises](https://github.com/Northstar-Advanced-Robotics/Northstar-CV-Learning), Northstar (University of Minnesota), 2026
17. [PIE 2025 recruiting and new-member training program](https://bbs.robomaster.com/article/146285), PIE (Capital Normal University), 2025
18. [New member training stages and pass/fail checkpoints by group](https://bbs.robomaster.com/wiki/98109555/2002841), FGT (Chongqing University of Education), 2027
19. [Fudan EGA resource review and 2026 season budget](https://bbs.robomaster.com/wiki/28708500/1263747), EGA (Fudan University), 2026
20. [RPS low-cost campus robot contest kit (RMCC 2024)](https://bbs.robomaster.com/article/810708), RoboPioneers (China University of Petroleum, East China), 2025
21. [North China Univ. of Science and Tech. Horizon: First Campus Contest Review, 2019](https://bbs.robomaster.com/article/6877), 2019
22. [Shanghai Jiao Tong University Jiaolong: 2018 campus RoboMaster contest organizing review](https://bbs.robomaster.com/article/5207), 2018
23. [RM2025 outstanding captain write-up, South China Agricultural University Taurus](https://bbs.robomaster.com/article/813303), Taurus (South China Agricultural University), 2025
24. [RM Award 2024 management report: HUST Langya team restructuring and trainee program](https://bbs.robomaster.com/wiki/91166/28348), Langya (Huazhong University of Science and Technology), 2024
25. [HERO 2026: three-stage new member training and selection](https://bbs.robomaster.com/wiki/50445425/1969733), HERO (Harbin Institute of Technology, Weihai), 2026
26. [Shanghai Jiao Tong University Jiaolong Season Plan (RM2019)](https://bbs.robomaster.com/article/6644), 2019
27. [TARS Go RM2025 resource review: labs, spending and cost tracking](https://bbs.robomaster.com/wiki/957031/59279), TARS Go (Jilin University), 2025
28. [AIM Robotics 2026-27 programming assessments with auto-grading](https://github.com/unnc-aim/aim-2627-cpp-1-coursework), AIM Robotics (University of Nottingham Ningbo China), 2027
29. [HFUT Algorithm Group Midterm Assessment Rules (2026)](https://github.com/0X5A0X480X52/hfut_rm_vision_training_materials), 2026

</details>

<sub>Written from 1400 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
