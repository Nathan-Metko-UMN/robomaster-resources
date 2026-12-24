# Knowledge handover

[Home](../README.md) › [Guides](README.md)

**In short:** Teams with written handover rules keep each file type in one place, record reasons while they work, and overlap old and new leaders<sup>[1](https://bbs.robomaster.com/wiki/50477308/1970108) [2](https://bbs.robomaster.com/article/1969879)</sup>. Start with one wiki, one team Git organization (shared code storage), one backed-up file store, and a backup person for each key area. The handover works when the next member can set up, run and fix the robot without the original owner<sup>[3](https://bbs.robomaster.com/wiki/50477308/1970101)</sup>. Horizon (NCST) lost its engineer robot handover in the 2023 season and needed about two seasons to catch up<sup>[4](../translations/mechanical/engineer/ncst-horizon-engineer-modular-design-2025/ncst-horizon-engineer-modular-design-2025.pdf)</sup>.

## Give each file type one home

| What | Home | Do this | What goes wrong otherwise |
|---|---|---|---|
| Designs, standards, test notes | One wiki | Link every platform the team uses from one page<sup>[5](https://bbs.robomaster.com/wiki/6723/16620)</sup> | With no index or manager, searches take a long time<sup>[6](https://bbs.robomaster.com/article/8443)</sup> |
| Code | Team Git organization | Tag or branch every competition version<sup>[1](https://bbs.robomaster.com/wiki/50477308/1970108)</sup> | Adam (Qilu) lost vision code kept as separate copies<sup>[7](https://bbs.robomaster.com/article/9226)</sup> |
| CAD, datasets, video | NAS (shared network storage) | Add monthly cloud and yearly local backups, like Dream Chaser (BIT)<sup>[8](https://bbs.robomaster.com/article/9234)</sup> | A failed drive cost ENTERPRIZE (HKUST) its final power board files<sup>[9](https://bbs.robomaster.com/article/1889455)</sup> |
| Accounts, contacts, equipment, funds | Captain's written checklist<sup>[10](https://bbs.robomaster.com/article/2257267)</sup> | Record the password for Qingflow, the organizers' forms platform | Organizers cannot look it up for you<sup>[11](https://bbs.robomaster.com/wiki/103459077/2153126)</sup> |

## Write down why, not only the value

RPS (China University of Petroleum, East China) found that its documents gave parameter values, but not the reasons or how to troubleshoot<sup>[12](https://bbs.robomaster.com/article/1942978)</sup>. Record these as you work:

- **Module page:** design idea, key parameters with reasons, troubleshooting guide, references<sup>[12](https://bbs.robomaster.com/article/1942978)</sup>.
- **Failed designs:** what you tried and why you dropped it<sup>[1](https://bbs.robomaster.com/wiki/50477308/1970108)</sup>.
- **Test record:** time, environment, content, results, problems found<sup>[13](https://bbs.robomaster.com/article/1970332)</sup>.
- **README (the code's front page):** purpose, environment, dependencies, build steps, hardware, maintainers<sup>[1](https://bbs.robomaster.com/wiki/50477308/1970108)</sup>.
- **Fault log:** season, robot type, group, and problem with solution. These four fields are enough when people are busy<sup>[14](https://bbs.robomaster.com/article/8685)</sup>.

## Keep the main code working and readable

- Block direct pushes to main, the shared working version. Every change goes through a pull request (a proposed change that a teammate reviews) and must pass build and tests<sup>[15](https://github.com/CU-Robotics/firmware)</sup>.
- Limit each pull request to one module or problem. If robot behavior changes, add test notes and a way to undo it<sup>[16](https://github.com/kanbudongyeyaokan/SYSU_Infantry)</sup>.
- Keep changes small. One student team estimates 5 minutes to review 30 lines, and says 800 lines do not get reviewed<sup>[17](https://github.com/PierreOlivier-28/robomaster-projet_EP)</sup>.
- Comment your code. Uncommented vision code doubled takeover time for trainees at QiDian (Zhongkai)<sup>[18](https://bbs.robomaster.com/article/1969511)</sup>.

## Hand over in this order

1. **Start of season:** name an owner and at least one backup per key area, as Nebula EGA (Fudan) plans<sup>[19](https://bbs.robomaster.com/wiki/50477308/1970100)</sup>.
2. **During the season:** teach in person too. T-DT (Northeastern University) suggests three trainees per veteran, because some may leave<sup>[20](https://bbs.robomaster.com/article/1970261)</sup>.
3. **One month before the national finals:** tell the next leaders, as Taurus (SCAU) does<sup>[2](https://bbs.robomaster.com/article/1969879)</sup>.
4. **Within one week after the event:** collect CAD, drawings, parts lists, code, wiring diagrams, circuit board projects and camera calibration<sup>[21](../translations/team-admin/culture/nantong-z-wolf-team-culture-guide-2026/nantong-z-wolf-team-culture-guide-2026.pdf)</sup>.
5. **After the event:** overlap old and new leaders. Taurus takes about half a month, QiDian 45 days<sup>[2](https://bbs.robomaster.com/article/1969879) [18](https://bbs.robomaster.com/article/1969511)</sup>.
6. **Before anyone leaves:** the successor confirms the handover checklist<sup>[12](https://bbs.robomaster.com/article/1942978)</sup>.

IMCA (Wuyi University) changes leaders earlier, after the regional, and old leaders back them up until the national finals<sup>[22](../translations/team-admin/knowledge/wyu-imca-team-handover-2026/wyu-imca-team-handover-2026.pdf)</sup>. Choose this if new leaders need practice under match pressure.

**2027 rules for RMUC, the main championship:** the regional roster must name a reserve captain, who is next season's captain<sup>[23](https://bbs.robomaster.com/article/1969149)</sup>. For national top-16 teams, 10% of the prize money depends on evidence of member retention and technical handover<sup>[23](https://bbs.robomaster.com/article/1969149)</sup>. Check the current manual, because rules change.

## Test the handover before you trust it

Most teams keep documents, but newcomers rarely use them, the organizers' 2026 alumni program found<sup>[24](https://bbs.robomaster.com/article/1315876)</sup>.

- **Try it cold:** once per season in each key area, someone other than the owner deploys the project from its documents alone<sup>[1](https://bbs.robomaster.com/wiki/50477308/1970108)</sup>. New members are a good choice. Fix the document wherever they get stuck.
- **Set a time limit:** Huanan Tiger (SCUT) targets 2 hours from blank computer to running vision software<sup>[25](https://bbs.robomaster.com/wiki/50467823/1969855)</sup>. At HERO (HIT Weihai), unrecorded tuning cost a successor 3 days<sup>[26](https://bbs.robomaster.com/wiki/50445425/1969732)</sup>.
- **Close projects late:** a project is finished only after the next owner has reproduced or operated it once<sup>[27](https://bbs.robomaster.com/wiki/50467823/1969859)</sup>.
- **Refuse undocumented work:** RCS (Xiamen University) set this rule for 2027 after losing all material on a leg robot that could already stand<sup>[28](https://bbs.robomaster.com/wiki/79252748/1977037)</sup>.

## Read next

- **[Document and knowledge tool setup at Fudan Nebula EGA](https://bbs.robomaster.com/wiki/50477308/1970108)**: Rules for storing documents, code and CAD, plus a project record template and handover targets.
- **[Team Culture and Operations Starter Guide, Nantong Institute of Technology Z Wolf (2026)](../translations/team-admin/culture/nantong-z-wolf-team-culture-guide-2026/nantong-z-wolf-team-culture-guide-2026.pdf)** `EN`: English starter guide with a post-season file list for each technical group, ready to copy.
- **[Team Knowledge Handover Analysis, Wuyi University IMCA (RM2026)](../translations/team-admin/knowledge/wyu-imca-team-handover-2026/wyu-imca-team-handover-2026.pdf)** `EN`: English handover analysis from IMCA: when to change leaders and what technical records must contain.
- **[South China Tiger technical handover: shared code, boards and knowledge base](https://bbs.robomaster.com/wiki/50467823/1969855)**: Full handover sequence with measurable acceptance targets for a vision group.
- **[CU Robotics robot-agnostic firmware for Teensy 4.1](https://github.com/CU-Robotics/firmware)** `EN`: English firmware repository with clear rules for branches, reviews and tests.
- **[BNBU-UIC embedded library and robot firmware with an English guide](https://github.com/UIC-RoboMaster/UICRM-Embedded)** `EN`: English firmware guide with commit message, pull request, format and build check rules.

<details><summary>Sources (28)</summary>

1. [Document and knowledge tool setup at Fudan Nebula EGA](https://bbs.robomaster.com/wiki/50477308/1970108), Nebula EGA (Fudan University), 2026
2. [Taurus RM2026 handover report from a top-16 team](https://bbs.robomaster.com/article/1969879), Taurus (South China Agricultural University), 2026
3. [Technical handover and the EGAdapter firmware rewrite at Fudan](https://bbs.robomaster.com/wiki/50477308/1970101), Nebula EGA (Fudan University), 2026
4. [Engineer Robot Modular Design: Two Years of Development, NCST Horizon (2025)](../translations/mechanical/engineer/ncst-horizon-engineer-modular-design-2025/ncst-horizon-engineer-modular-design-2025.pdf), Horizon, 2025
5. [Knowledge handover guide: shared team workspace and handover process](https://bbs.robomaster.com/wiki/6723/16620), 2024
6. [Wuhan University of Science and Technology Chongshi Team RM2021 Season Summary](https://bbs.robomaster.com/article/8443), 2021
7. [Qilu University of Technology Adam: RMUC 2023 season plan](https://bbs.robomaster.com/article/9226), 2022
8. [Beijing Institute of Technology Dream Chaser: RMUC Season Plan (2023)](https://bbs.robomaster.com/article/9234), 2022
9. [RM2026 drone soft-start module with active pre-charge for X6Plus motors](https://bbs.robomaster.com/article/1889455), ENTERPRIZE (Hong Kong University of Science and Technology), 2026
10. [RMU 2027 Captain Training Program, Session 1 (Official)](https://bbs.robomaster.com/article/2257267), 2026
11. [Team account and permission handover checklist](https://bbs.robomaster.com/wiki/103459077/2153126), RoboMaster Organizing Committee, 2027
12. [China University of Petroleum (East China) RPS: Team Handover and Processes (2026)](https://bbs.robomaster.com/article/1942978), RoboPioneers, 2026
13. [Tongji University SuperPower: 2026 season captain's experience report (Ye Xindi)](https://bbs.robomaster.com/article/1970332), SuperPower, 2026
14. [XJTLU GMaster: Season Plan (RMUC 2022)](https://bbs.robomaster.com/article/8685), 2021
15. [CU Robotics robot-agnostic firmware for Teensy 4.1](https://github.com/CU-Robotics/firmware), CU Robotics (University of Colorado Boulder), 2026
16. [SYSU 2026 infantry firmware framework (STM32F407, FreeRTOS)](https://github.com/kanbudongyeyaokan/SYSU_Infantry), Sun Yat-sen University, 2026
17. [RoboMaster EP student project with 2D simulator (ESIGELEC)](https://github.com/PierreOlivier-28/robomaster-projet_EP), 2026
18. [QiDian RM2026 season summary: leadership handover, roles and retention](https://bbs.robomaster.com/article/1969511), QiDian (Zhongkai University of Agriculture and Engineering), 2026
19. [Leadership selection and member retention at Fudan Nebula EGA](https://bbs.robomaster.com/wiki/50477308/1970100), Nebula EGA (Fudan University), 2026
20. [T-DT handover review: captains, mentoring and schedule control](https://bbs.robomaster.com/article/1970261), T-DT (Northeastern University, Shenyang), 2026
21. [Team Culture and Operations Starter Guide, Nantong Institute of Technology Z Wolf (2026)](../translations/team-admin/culture/nantong-z-wolf-team-culture-guide-2026/nantong-z-wolf-team-culture-guide-2026.pdf), Z Wolf, 2026
22. [Team Knowledge Handover Analysis, Wuyi University IMCA (RM2026)](../translations/team-admin/knowledge/wyu-imca-team-handover-2026/wyu-imca-team-handover-2026.pdf), IMCA, 2026
23. [RMUC 2027 Participant Manual V1.1.0 (December 2026)](https://bbs.robomaster.com/article/1969149), 2026
24. [RoboMaster 2026 alumni activity program with plan and report templates](https://bbs.robomaster.com/article/1315876), 2026
25. [South China Tiger technical handover: shared code, boards and knowledge base](https://bbs.robomaster.com/wiki/50467823/1969855), South China Tiger (South China University of Technology), 2026
26. [HERO 2026: project management process and lessons learned](https://bbs.robomaster.com/wiki/50445425/1969732), HERO (Harbin Institute of Technology, Weihai), 2026
27. [South China Tiger project management rules and role responsibilities](https://bbs.robomaster.com/wiki/50467823/1969859), South China Tiger (South China University of Technology), 2026
28. [RCS 2026 season review: root causes and fixes for team problems](https://bbs.robomaster.com/wiki/79252748/1977037), RCS (Xiamen University), 2027

</details>

<sub>Written from 593 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
