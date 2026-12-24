# DreamTeam (North China University of Technology): 2024 embedded control final assessment

<!-- source: https://bbs.robomaster.com/article/857264 -->
<!-- section: team-admin/training -->
<!-- about: One-page final test for embedded recruits: yaw closed loop, three chassis modes, code rules and grading criteria. -->

One-page final task sheet that DreamTeam's embedded control group at North China University of Technology gave its recruits in December 2024, after about three months of STM32 training. It belongs to the team's open-source training package, which goes from zero experience to chassis control.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/0e9c0d169a91492a822bf399558837cd1763885421306/2024%20IFR%20%E6%8E%A7%E5%88%B6%E7%BB%84%E6%9C%80%E7%BB%88%E8%80%83%E6%A0%B8.pdf) · [Forum post](https://bbs.robomaster.com/article/857264) · 1 page · DreamTeam, North China University of Technology · 2025

## Key points

- The task: program a full chassis, either three omni wheels or four mecanum wheels, with closed-loop yaw angle control from gyroscope feedback. Recruits tune the PID gains themselves.
- Three modes, switched by a lever on the remote: stop (no motor output), omnidirectional (left stick moves, right stick rotates the body), and spinning (left stick moves, right stick sets which way counts as forward).
- The robot must be able to move in any direction while spinning, with the stick still setting its forward direction.
- Code rules: use CubeMX and the HAL library, but write no code of your own in CubeMX-generated files. Keep variables few (a struct counts as one), group only related data in a struct, and name variables by function, never in pinyin.
- Code that breaks the linked style guide is sent back. Near-identical submissions are banned, apart from supplied example code; the sheet warns of consequences but names no penalty.
- Grading is a live robot demo to the control group. The final score weights initiative, learning ability, mid-term result and final result, but the sheet does not give the weights.
- The team says it cut the weight of coding skill as the course went on and looked more at attitude, to see who wants to learn and who only wants awards or status.
- On 13 December 2024, work had to be finished by 22:00 and shown in person before 23:00, with no extensions. Scoring was set for 23:00, and the pass list was due the next day at 15:00.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Whole document: task, chassis modes, code rules, submission and grading |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
