# Minesweeper C programming test for embedded recruits, DreamTeam (NCUT), 2025

<!-- source: https://bbs.robomaster.com/article/857264 -->
<!-- section: team-admin/training -->
<!-- about: Two-page Minesweeper assignment in C with a grading scheme, used by DreamTeam to test new embedded control trainees. -->

A two-page assignment sheet from DreamTeam at North China University of Technology, part of its open-source three-month embedded control training that runs from zero experience to chassis control. Trainees write a text-based Minesweeper game in C and defend it in person.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/cccee85ebc6a4f45b0687f197b2728191763883489998/%E6%89%AB%E9%9B%B7.pdf) · [Forum post](https://bbs.robomaster.com/article/857264) · 2 pages · DreamTeam, North China University of Technology · 2026

## Key points

- The task tests C basics before any robot hardware: all work must sit in functions called from main, and game data must be held in structs. Missing either one loses the marks for that item.
- Required game behavior: a start/quit menu, a configurable mine count, a first pick that never hits a mine, a count of mines in the 8 surrounding cells, error messages for out-of-range or already opened cells, and win and loss endings that do not close the program.
- The highest-scoring feature (15 points) is recursion: picking a cell with zero neighboring mines must open the cells above, below, left and right, and keep spreading until it reaches cells with a nonzero count.
- Every input prompt must handle bad input. This is worth 10 points and is a hard gate: a trainee who skips it fails the test.
- Grading is strict: 10 points for code design, 70 for program features and 10 for an oral defense. One missing feature costs 20 points, and two missing features fail the test.
- Code style is scored: each badly named identifier costs 1 point and each messy section 1 to 3 points. The stated reason is easier teamwork, review and maintenance in later robot code.
- At the check, unrelated bugs cost nothing if the trainee fixes them all on the spot; failing to fix one costs 10 points. Trainees must also explain their approach, the hard parts and how they solved problems.
- Open-ended bonus points reward extras such as a configurable board size (10 points) and better graphics (5 points).

## Where to look

| Pages | Topic |
|---|---|
| 1 | Three code design rules, nine program features with points, hints on random numbers and clearing input |
| 1-2 | Grading: code design, features, bug check, oral defense, bonus |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
