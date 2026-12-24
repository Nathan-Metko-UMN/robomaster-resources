# Horizon docs: two-week summer embedded training plan (NCST, 2025)

<!-- source: https://github.com/NCST-Horizon-RM/docs -->
<!-- section: team-admin/training -->
<!-- about: Two-week, day-by-day embedded training plan from team Horizon for STM32-capable members, with a deliverable for each task but no teaching material. -->

A 10-day summer training plan by team Horizon (North China University of Science and Technology) for members who already know STM32. It covers Git, Markdown docs, the Hunan University firmware framework, competition devices and joint debugging. It is a single document with no code or lesson material.

[Repository](https://github.com/NCST-Horizon-RM/docs) · Horizon (North China University of Science and Technology) · 2025 · license: not stated · last change 2025-06-27

## What you need

- Prior STM32 embedded development experience
- Git in a terminal, plus VSCode for merges, pull requests and rollback
- Hunan University firmware framework (not included)
- A robot with a chassis and gimbal to demonstrate firmware changes
- Referee system and video link hardware
- Supercapacitor management module and UWB positioning module
- Mechanical and vision group members for the joint debugging task

## Build and run

1. Day 1, Git: commit, push, pull, fetch and branch in the terminal; resolve a merge conflict in VSCode and get a pull request merged into the team repository.
2. Day 2, Markdown: write a document describing one framework module and submit it to the repository.
3. Days 3-4, framework study: draw the layer diagram (hardware, BSP, MODULE, APP), then analyze how 2 peripheral drivers are implemented.
4. Day 5, APP layer: change chassis control parameters and adjust the gimbal calibration routine. The task list also asks for switching board configurations by conditional compilation.
5. Day 6, devices: upgrade the referee system and video link, and set the video link frequency band. The task list also asks for fault handling and a device operation report.
6. Day 7, modules: test the supercapacitor management module, verify UWB positioning accuracy and write a test report.
7. Day 8, joint work: take a request from the mechanical or vision group, connect over CAN or UART, test together and write an interface document.
8. Days 9-10: submit 2 optimization proposals as a design document, then demonstrate the full process from framework change to device debugging as the final assessment.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/NCST-Horizon-RM/docs/blob/main/readme.md) | The full plan: task requirements, deliverables, day-by-day tables and daily timetable |
| [`readme.pdf`](https://github.com/NCST-Horizon-RM/docs/blob/main/readme.pdf) | PDF file with the same base name; probably the same plan, but its contents were not checked |

## Good to know

- Each training day runs 9:30-12:00, 14:00-17:00 and 19:00-21:00: 1 h reading framework docs, 1.5 h demonstration, 2 h task work, 1 h same-day check, 2 h self-study.
- The plan lists tasks and deliverables but not how to do them. There are no tutorials, answers, grading rubrics or device procedures, so a mentor must supply them.
- The README gives no link or version for the Hunan University framework. It points to that framework's `.Doc` directory for reading and names `powerful_framework` for evening self-study.
- Example optimization topics are closed-loop friction wheel control and a fast-charge strategy for the supercapacitor.
- To reuse it with another codebase, replace days 3-5, which assume a BSP, MODULE and APP layer structure. The Git, documentation and joint debugging tasks carry over with little change.
- The GitHub description calls the repository a tentative place for assorted plans and tutorials. It was created and last changed on 2025-06-27.
- No license is stated.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
