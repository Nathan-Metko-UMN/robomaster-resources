# AIM rookie training courses, 2026-2027 (University of Nottingham Ningbo China)

<!-- source: https://github.com/unnc-aim/aim-2627-rookie-courses -->
<!-- section: team-admin/training -->
<!-- about: AIM's 2026-2027 rookie courses: shared Python, Linux, C++ and ROS 2 Jazzy lessons, then control, navigation or vision routes, plus a mechanical track using Autodesk Inventor. -->

Course repository that team AIM uses to train new members. Computing recruits share Python, Linux, C++ and ROS 2 lessons, then split into control, navigation or algorithm (vision) groups; mechanical has its own route. It is teaching material, not robot code, and is still being updated.

[Repository](https://github.com/unnc-aim/aim-2627-rookie-courses) · Jupyter Notebook · AIM (University of Nottingham Ningbo China) · 2027 · license: not stated · last change 2026-12-24

## What you need

- Computing track: Windows or macOS; a Windows PC needs a 64-bit CPU with virtualization support
- Mechanical track: Windows and Autodesk Inventor
- 8 GB RAM or more (16 GB or more recommended)
- 50 GB or more of free disk space
- VirtualBox virtual machine with Ubuntu 24.04 LTS
- ROS 2 Jazzy
- Python, C++, OpenCV, Git, VS Code
- Stable internet connection; the README says a proxy is needed off the campus network

## Build and run

1. Set up the computer by following `ENV_SETUP.md`.
2. Pick a track: open `Computing/README.md` or `Mechanic/README.md` for the learning route.
3. Computing: complete `01-Python`, `02-Linux`, `03-Cpp` and `04-ROS2` in that order.
4. Then open the `README.md` in `Computing/Control/`, `Computing/Navigation/` or `Computing/Algorithm/` and follow that group's lessons, numbered from `05`.
5. Algorithm group: start with `05-OpenCV`, then take the `Aiming/` (auto-aim) or `Radar/` (radar station) route.

## Where things are

| Path | What is there |
|---|---|
| [`ENV_SETUP.md`](https://github.com/unnc-aim/aim-2627-rookie-courses/blob/main/ENV_SETUP.md) | Environment setup and quick start |
| `Computing/README.md` | Overview of the computing track and its three groups |
| `Computing/01-Python/` | Python basics, 3 lessons |
| `Computing/02-Linux/` | Linux basics, 2 sections |
| `Computing/03-Cpp/` | C++ basics, 2 lessons, building on the Python course |
| `Computing/04-ROS2/` | ROS 2 basics, last of the shared courses |
| `Computing/Control/` | Control group route: STM32, EtherCAT, motor control |
| `Computing/Navigation/` | Navigation group route: SLAM, path planning, behavior trees; includes a `05-Nav2` course |
| `Computing/Algorithm/05-OpenCV/` | First course of the algorithm group: computer vision |
| `Computing/Algorithm/Aiming/` | Auto-aim learning route |
| `Computing/Algorithm/Radar/` | Radar station learning route |
| [`Mechanic/`](https://github.com/unnc-aim/aim-2627-rookie-courses/tree/main/Mechanic) | Mechanical courses and route: Inventor modeling and assembly |

## Good to know

- No license is stated, so ask the team before reusing or redistributing the lessons.
- The README is in Chinese. The language of the lessons themselves was not checked, because only the README and the top-level file list were read for this note.
- Lessons 01 to 04 are required for all computing recruits. Numbers from 05 up are unique only within a group, so `05-OpenCV` and `05-Nav2` belong to different groups.
- Changes from 2025-2026: routes and lessons share folders, the embedded control group is now called control, navigation is its own group, and algorithm courses focus on vision. The algorithm group also handles referee protocol, data tools and whole-robot integration.
- The previous year's courses are in `unnc-aim/aim-2526-rookie-courses` (archived). `unnc-aim/aim-rookie-courses` holds the overview and general usage guide across years.
- The README links the team's past projects as examples, including `27UL_Sentry_behavior` (sentry decisions), `26UL_sp_vision_25_rosy` (auto-aim adapted from Tongji's) and `26UL_dji_referee_protocol` (referee system parser).
- The linked sentry workspace `27UL_Sentry_ws` has some submodules that are not public yet, so the README offers it as a reference for structure.
- Some of the linked example projects are for RoboCon, not RoboMaster. The prefix gives season and competition: `26RC` means RoboCon 2026.
- The repository has a `.gitmodules` file, so some content may be in submodules. The README does not explain which folders use them or how to fetch them.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
