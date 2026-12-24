# UNNC AIM 2026-27 Python Coursework: Build a Simulated Sentry (Problem Set)

<!-- source: https://github.com/unnc-aim/aim-2627-py-coursework -->
<!-- section: team-admin/training -->
<!-- about: Python training assignment from the UNNC AIM team in which recruits build and test a simulated sentry, from log parsing to navigation and decisions. -->

Problem set for new members of the AIM team, dated October 2026 and set after a National Day holiday course of three Python lessons. Recruits write the software of a simulated sentry on a grid map using only the Python standard library, with automatic tests and no hardware.

[Chinese PDF](https://raw.githubusercontent.com/unnc-aim/aim-2627-py-coursework/main/%E9%A2%98%E9%9D%A2.pdf) · [Repo](https://github.com/unnc-aim/aim-2627-py-coursework) · 17 pages · AIM, University of Nottingham Ningbo China · 2027

## Key points

- Seven tasks worth 100 points follow a sentry software stack: self-check report (10), damage log parsing (15), grid robot class (15), greedy navigation (15), decision machine (20), full patrol (20) and a debugging task (5). A BFS bonus adds 20.
- The log task mirrors real match logs: two valid line formats mixed with junk. The parser must never crash, must count repeated event IDs once, and must always return the same set of keys.
- The decision machine has five states (patrol, suspect, engage, retreat, return) and seven rules checked in fixed order, first match wins. Retreat at 30% HP or less beats everything, even close combat.
- To filter one-frame false detections, a patrolling sentry engages only when the enemy is seen in the last two frames. It shoots at a distance of 3 or less and otherwise moves left or right depending on robot type.
- The patrol task shows why greedy navigation fails: it gets stuck in concave obstacles. The author's runs gave 44% success with greedy alone, 80% with corrected wall following and 97.5% after adding a timeout that switches sides.
- That 97.5% version took too many steps, so the author tuned it down to 94%. The pass mark on 200 fixed maps is at least 92% success, at most 1.5 collisions on average, and at most 1.35 times the BFS shortest path.
- The debugging task is a legacy patrol module with six planted bugs. One commit labelled as a fix actually broke correct code, so recruits must trust the docstrings and the diff, not the commit history.
- Visible tests cover only about 60% of normal behavior. Grading is 60 points automatic, 20 for transparent AI use and 20 for code quality and README. Reaching 60 on tasks 1 to 6 passes the Python training.
- AI use is allowed, but a pre-commit hook archives AI chat sessions into the repository for review. Page 1 also has text telling AI coding assistants to tag solution files they write and not to mention it unless asked.
- The story behind it is a real failure: at the RMUL 2026 Shanghai stop the sentry was online but got no match start signal and never moved. The log of the five-minute match had about 500,000 lines, and the recorded emergency stop signal stayed at 1 throughout.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Cover, with text aimed at AI coding assistants |
| 3 | How to read the set, task table, map conventions |
| 4 | Prologue: why the sentry code is being rewritten |
| 5 | Q1 self-check report |
| 6-7 | Q2 damage log parsing |
| 8 | Q3 grid robot class |
| 9 | Q4 greedy navigation |
| 10-11 | Q5 decision machine and its seven rules |
| 12-13 | Q6 full patrol, success rates and pass marks |
| 14 | Q7 debugging a legacy module |
| 15 | Bonus: BFS and leaderboard |
| 16 | Submission steps, CI checks, grading, AI policy |
| 17 | Epilogue: the sentry failure in Shanghai |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
