# DreamTeam (North China University of Technology) C training task: write a 2048 game

<!-- source: https://bbs.robomaster.com/article/857264 -->
<!-- section: team-admin/training -->
<!-- about: Two-page C programming assignment (console 2048 game) with a point-by-point grading scheme for new embedded control members. -->

A 2-page assignment and grading sheet from the DreamTeam embedded control training program, posted November 2025. New members with no background write a console 2048 game in C and defend the code before a reviewer.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/aeb3eb344b2a4e7894de7bc6a3b39a441763883489135/2048.pdf) · [Forum post](https://bbs.robomaster.com/article/857264) · 2 pages · DreamTeam, North China University of Technology · 2026

## Key points

- Code rules: main() may only call functions, never hold the implementation; needed data must live in structs; and the code must follow a consistent style. Meeting these is worth 10 points.
- The game itself is worth 60 points: start/quit menu, random 2 or 4 on an empty cell at a 9:1 ratio, aligned board redraw with zeros hidden, arrow or WASD input, merging, score, win and loss handling, and protection against bad input.
- Grading is strict: one missing or unfixable required item costs 20 points, and two missing items fail the assessment. Unrelated bugs found in the review cost 10 points only if the trainee cannot fix them on the spot.
- A 10-point oral check makes trainees explain their approach, how each function works, the hard parts and how they solved problems. This is easy to copy for a team that wants proof that recruits understand their own code.
- Bonus tasks: play on after 2048 (5 points), a leaderboard sorted by score and then time (10 with a struct array, 15 with a linked list), and save files (10). Better sorting algorithms can earn extra credit.
- The sheet has leftovers from sibling tasks: it mentions Snake and Minesweeper in places, and continuing after a win appears both as a requirement and as a bonus. Clean this up before reusing it.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Code rules, required game features with points, hints on random numbers and input buffer |
| 2 | Grading rules, oral code check, bonus tasks |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
