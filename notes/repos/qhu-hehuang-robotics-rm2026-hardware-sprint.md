# RM2026 Hardware Sprint: 7-day LTspice and Git course, Hehuang Robotics (Qinghai Univ.)

<!-- source: https://github.com/QHU-Hehuang-Robotics/RM2026-Hardware-Sprint -->
<!-- section: learning/electrical-courses -->
<!-- about: 7-day hardware onboarding course from Hehuang Robotics with LTspice tasks on RC/LC filters, an LDO and a 12 V to 5 V buck, ending in a Git pull request and oral check. -->

A 7-day beginner hardware course from Hehuang Robotics, Qinghai University. Daily LTspice tasks go from R, C and L basics through filters and an LDO to a 12 V to 5 V, 1 A buck converter, then end with a pull request and a 5-minute oral check. It is training material, not a robot board design.

[Repository](https://github.com/QHU-Hehuang-Robotics/RM2026-Hardware-Sprint) · AGS Script · Hehuang Guren (Qinghai University) · 2026 · license: not stated · last change 2026-12-06

## What you need

- LTspice (version not stated)
- Git, plus a GitHub account for the pull request
- About 1 to 2 hours per day for 7 days (10.5 hours in the plan table)
- A reviewer to merge pull requests and run the oral check

## Build and run

1. Clone the repository and enter it: `git clone <repository URL>`, then `cd RM2026-Hardware-Sprint`.
2. Create a personal branch: `git checkout -b stu/<name>`.
3. Copy the student template: `cp -r students/_template students/<name>`.
4. Open the `.asc` files in `day1/` with LTspice and press Run.
5. Before changing a circuit, copy it to `students/<name>/dayX/`. The originals in `dayX/` are meant to stay read-only.
6. Commit at least once a day, for example `git add students/<name>/day1`, `git commit -m "day1: run rc demo, change C to 1u"`, `git push -u origin stu/<name>`.
7. On day 7, before opening the pull request: `git fetch origin`, `git rebase origin/main`, `git push --force-with-lease`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/QHU-Hehuang-Robotics/RM2026-Hardware-Sprint/blob/main/README.md) | Pass criteria, 7-day table, quick start and rules |
| [`PLAN.md`](https://github.com/QHU-Hehuang-Robotics/RM2026-Hardware-Sprint/blob/main/PLAN.md) | Index of the seven days |
| [`GIT.md`](https://github.com/QHU-Hehuang-Robotics/RM2026-Hardware-Sprint/blob/main/GIT.md) | Branch, folder, pull request and issue rules |
| [`day1/`](https://github.com/QHU-Hehuang-Robotics/RM2026-Hardware-Sprint/tree/main/day1) | Git setup and three LTspice circuits; change one R, C or L value |
| [`day2/`](https://github.com/QHU-Hehuang-Robotics/RM2026-Hardware-Sprint/tree/main/day2) | R and C: loaded divider, RC charging, decoupling |
| [`day3/`](https://github.com/QHU-Hehuang-Robotics/RM2026-Hardware-Sprint/tree/main/day3) | L: RL step, buck power stage, freewheeling diode |
| [`day4/`](https://github.com/QHU-Hehuang-Robotics/RM2026-Hardware-Sprint/tree/main/day4) | RC and LC filtering of a PWM signal, cutoff frequency, resonance |
| [`day5/`](https://github.com/QHU-Hehuang-Robotics/RM2026-Hardware-Sprint/tree/main/day5) | LDO: datasheet reading, feedback resistors, load step, dropout, dissipation |
| [`day6/`](https://github.com/QHU-Hehuang-Robotics/RM2026-Hardware-Sprint/tree/main/day6) | Buck: 12 V to 5 V, 1 A, 500 kHz, with load step |
| [`day7/`](https://github.com/QHU-Hehuang-Robotics/RM2026-Hardware-Sprint/tree/main/day7) | Rebase, pull request, 5-minute talk and live parameter change |
| [`students/`](https://github.com/QHU-Hehuang-Robotics/RM2026-Hardware-Sprint/tree/main/students) | One folder per student, with `_template` to copy |
| [`.github/`](https://github.com/QHU-Hehuang-Robotics/RM2026-Hardware-Sprint/tree/main/.github) | Issue and pull request templates |

## Good to know

- Passing needs all three: working filter, LDO and buck tasks with calculations; a compliant pull request; and the 5-minute oral check. A pull request alone does not pass.
- The oral check covers why a capacitor was chosen, how to read a load transient, and what to change when the input goes from 12 V to 24 V.
- Deliverables are concrete: waveform screenshots, a table of calculated against simulated time constants, ripple before and after filtering, and LDO dropout and dissipation.
- Faked results, pushing straight to main, skipping the rebase, overwriting others' files or asking for full answers means failing. Unsafe lab work, such as plugging live or skipping current limiting, stops practical work.
- The seven listed tasks are LTspice and Git work. The README has lab safety rules but describes no PCB layout, soldering, bench measurement or RoboMaster-specific board.
- The README does not name the LDO or buck parts, give the ripple limit, or mention reference solutions. The daily folders were not read for this note, so check them for these details.
- The README is in Chinese, so an English-speaking team should expect to translate the task text. The `.asc` files are LTspice schematics.
- No license is stated, so ask the team before copying or adapting the material.
- The repository was created on 2026-12-02 and last changed on 2026-12-06. It had 0 stars when indexed.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
