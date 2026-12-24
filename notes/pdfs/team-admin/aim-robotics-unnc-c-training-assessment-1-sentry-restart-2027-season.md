# AIM Robotics (UNNC) C++ training assessment 1: Sentry Restart, 2027 season

<!-- source: https://github.com/unnc-aim/aim-2627-cpp-1-coursework -->
<!-- section: team-admin/training -->
<!-- about: English task sheet for a beginner C++17 coursework from AIM Robotics (UNNC): ten sentry-themed exercises with exact specs, scoring and an AI use policy. -->

Task sheet for the first C++ coursework AIM Robotics gives its trainees in 2026-2027, revised 29 October 2026. The PDF is already in English. It has eight required tasks and two bonus tasks built around a sentry's data link, and it runs offline without a robot.

[Chinese PDF](https://raw.githubusercontent.com/unnc-aim/aim-2627-cpp-1-coursework/main/%E9%A2%98%E9%9D%A2_en.pdf) · [Repo](https://github.com/unnc-aim/aim-2627-cpp-1-coursework) · 28 pages · AIM Robotics, University of Nottingham Ningbo China · 2027

## Key points

- Level: basic C++17 with the standard library only. Plain structs are allowed; custom classes, inheritance and ownership design are banned. It follows an earlier Python coursework, and a second C++ assessment is mentioned.
- Each task is one .cpp file with fixed function signatures, numbered acceptance rules and worked examples. Trainees edit only a marked region, which the grader extracts and recompiles with its own trusted types.
- Q1-Q4 (40 raw points): clamp health and battery into an exact status string, edit comma-separated device labels, find sliding-window sums above a threshold in O(n), and run ADD/SET/RESET commands that change nothing unless fully valid.
- Q5 (12 raw points) is a small step toward a navigation cost map: each free cell in a grid of up to 300 x 300 counts obstacles in its 4 neighbours. Diagonals and map edges do not count, and malformed maps must throw an exception.
- Q6 (14 raw points) picks one target to stop the gimbal swinging between opponents: drop hidden, dead or out-of-range targets, then compare lowest health, shortest distance and lowest id. Input order must not affect the result.
- Q7 (16 raw points) simulates barrel heat frame by frame: cool first, then fire only if ammo remains and heat stays at or below 100. The sheet says this is a coursework model, so do not treat it as the competition heat rule.
- Q8 (18 raw points) sorts up to 20,000 telemetry records into valid, duplicate or invalid, then returns the three counts, total clamped health and sorted ids. Validation comes before the duplicate check, so a bad record never reserves an id.
- Bonus tasks give 10 points each: a signed 32-bit integer parser that rejects overflow before it happens, and an in-place array filter that keeps sample order with O(1) extra memory.
- Scoring: the 100 raw points of Q1-Q8 are scaled by 0.6 to 60 automatic points. Manual review adds 40, split evenly between process transparency and code quality. Bonus points are not scaled, so the maximum is 120.
- AI help is allowed and not penalised, but it must be disclosed, checked and explained. A Git hook tool (agent-session-commit 0.1.5) stores AI chat logs in the repository. The sheet warns that these logs are unencrypted and not redacted.
- Trainees also write up their approach to each task, at least three extra boundary tests, and one real bug with its diagnosis and fix. GitHub CI checks which files changed and runs the public tests; 15 commits is only a guide for reviewers.
- Reusable grader limits: 45 s per compilation, 5 s per test group and 512 MiB of address space on Linux. The PDF holds only the task statements, with no solutions.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | Task overview, allowed C++ features, input and output rules |
| 6-7 | Q1 status report with integer arithmetic |
| 8-9 | Q2 device label editing |
| 10-11 | Q3 sliding-window alarms |
| 12-13 | Q4 transactional commands and string stream help |
| 14-15 | Q5 grid obstacle risk |
| 16-17 | Q6 target selection |
| 18-19 | Q7 barrel heat and ammo simulation |
| 20-21 | Q8 telemetry summary |
| 22-23 | B1 integer parser (bonus) |
| 24-25 | B2 in-place filter (bonus) |
| 26 | Submission steps and GitHub CI |
| 27-28 | AI use policy and session records |
| 28 | Scoring breakdown and grader limits |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
