# Snake game coding assignment for embedded control recruits, DreamTeam (NCUT), 2025

<!-- source: https://bbs.robomaster.com/article/857264 -->
<!-- section: team-admin/training -->
<!-- about: Two-page graded Snake game assignment in C that DreamTeam uses to train new embedded control members, with a full scoring scheme. -->

A two-page graded C assignment from DreamTeam at North China University of Technology: write a console Snake game. It belongs to the team's open-source embedded control training course, which takes beginners to chassis control in three months. Released November 2025.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/4c0e44b6795043798f7b388f5a1cbd621763883487003/%E8%B4%AA%E5%90%83%E8%9B%87.pdf) · [Forum post](https://bbs.robomaster.com/article/857264) · 2 pages · DreamTeam, North China University of Technology · 2026

## Key points

- Code structure comes first: main may only call functions, and game data must be held in structs. Missing either one forfeits the design score, which is worth 10 points.
- Style is graded to prepare recruits for the lab's shared code standard: 1 point off per unclear variable name (single letters such as a or b are banned) and 1 to 3 points off per messy section.
- Core features are worth 60 points: start/quit menu, border, centered snake with adjustable starting length, food that never lands on the snake or border, scoring with growth, and a retry/quit screen after a loss.
- Key handling is specified: pressing the current direction or its opposite must do nothing. Hitting the border or the snake's own body ends the round and shows the score, but the program keeps running.
- Every input prompt must reject bad input. This is worth 10 points, and leaving it out fails the whole assignment.
- Grading is strict: each missing or unfixably broken feature costs 20 points, and two of them mean a fail. Unrelated bugs found in the demo are free if fixed on the spot, otherwise 10 points off.
- A 10-point oral check makes recruits explain their code, the hard parts and how they solved problems. The text mentions Minesweeper here, probably left over from another assignment.
- Bonus points have no cap. Suggestions: difficulty levels that change speed and food value (10), irregular borders or obstacles (10), speeding up when the current direction is pressed (10), better graphics (5).
- The hints cover seeding rand with the time and clearing input with fflush(stdin). Our caution: fflush(stdin) is not portable standard C, so teach another method if you reuse this.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Code rules, required game features with points, hints, style grading |
| 2 | Fail conditions, bug penalties, oral check, bonus ideas |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
