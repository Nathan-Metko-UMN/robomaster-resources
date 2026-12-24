# rm-vision-training-2027: 14-week auto-aim course for new vision members, season 2027

<!-- source: https://github.com/kychen-bit/rm-vision-training-2027 -->
<!-- section: team-admin/training -->
<!-- about: 14-week training plan that takes first-year students from Ubuntu and C++ basics to a simplified auto-aim project, with weekly tasks and a scoring rubric. -->

A written training plan that takes first-year students from Ubuntu and C++ basics to a simplified auto-aim program, MiniAutoAim, then into the team's ROS2 code. It is version 1, dated 2026-11-16, written for 4 new students and 3 senior members. The README does not name the team. It is not robot code.

[Repository](https://github.com/kychen-bit/rm-vision-training-2027) · 2027 · license: not stated · last change 2026-11-16

## What you need

- Ubuntu (installed in week 1, version not stated in the README)
- C++, Git and CMake
- OpenCV, including solvePnP
- ROS2 for weeks 11 to 14 (distribution not stated)
- About 7 hours per student per week
- Senior members to answer questions and grade weekly work
- Your own armor plate video, since none is included

## Build and run

1. Students: read `README.md`, then open the folder for the current week under `weeks/`. Each week has a knowledge file (why to learn it) and a task file (what to do and how it is accepted).
2. Start the real work at `weeks/week02/`: systemd autostart, linear algebra and a C++ skills check. Week 1 is a review of environment setup and rules.
3. Use `examples/week02/` for the systemd test script and the unfinished C++ skeleton that students complete.
4. Submit by Sunday 23:59 (UTC+8) on a personal branch or pull request, with a README, screenshots or video, and a problem log.
5. Leaders: read the files in `management/` on training and grading rules, the weekly workflow for senior members, and GitHub organization setup.
6. Leaders: post the week's files on Monday, collect progress and blockers on Wednesday or Thursday, then grade on the following Monday or Tuesday.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/kychen-bit/rm-vision-training-2027/blob/main/README.md) | 14-week schedule, checkpoints, weekly routine and grading summary |
| [`weeks/`](https://github.com/kychen-bit/rm-vision-training-2027/tree/main/weeks) | Folders week01 to week14, each with a knowledge file and a task file |
| `weeks/week02/` | First full week, with extra lessons on systemd services and on linear algebra with coordinate transforms |
| `weeks/week10/` | MiniAutoAim final project review |
| `examples/week02/` | systemd test script and C++ skeleton to complete |
| [`data/`](https://github.com/kychen-bit/rm-vision-training-2027/tree/main/data) | Dataset instructions and manifest, without the videos |
| [`templates/`](https://github.com/kychen-bit/rm-vision-training-2027/tree/main/templates) | Templates for homework, pull requests and help requests |
| [`management/`](https://github.com/kychen-bit/rm-vision-training-2027/tree/main/management) | Grading rules, weekly score sheet, senior member workflow, GitHub setup |
| [`.github/`](https://github.com/kychen-bit/rm-vision-training-2027/tree/main/.github) | Pull request description template |

## Good to know

- Schedule (2026-11-09 to 2027-02-14): weeks 1-4 basics (systemd, C++, Git, CMake, OpenCV video), 5-6 image processing and camera model, 7-10 PnP and MiniAutoAim, 11-14 the team's ROS2 project, with a small real change in week 13 and a specialty trial in week 14.
- MiniAutoAim takes video in, finds corner points, runs PnP and draws the result. Hand-labeled corners are enough to pass; automatic armor plate detection is an advanced option.
- EKF tracking, countering spinning robots, trajectory control and competition-level accuracy are outside the course.
- Weekly score: completion and correctness 40%, understanding 25%, independent debugging 20%, submission and conventions 15%. Checkpoints are in weeks 3, 6 and 10. There is no fixed number of students to cut.
- The two prepared videos (a still armor plate and one rotating in place) are not in the repository, pending copyright and internal permission checks.
- The match between the videos and the camera calibration is unconfirmed. Early work uses synthetic intrinsics, so results do not prove real distance accuracy.
- Weeks 11-14 depend on the team's existing ROS2 project, which the README does not link. Another team must substitute its own code.
- The plan was new when published: the README says to run it for two weeks and then adjust the later tasks. No results from students are reported.
- No license is stated. This note is based on the README and top-level file list; the weekly files were not read. The README also credits public training material from Zhejiang, Tongji and Qingdao universities.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
