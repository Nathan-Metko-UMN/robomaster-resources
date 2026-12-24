# RM Academy: offline training website for new RoboMaster members (Chinese, unfinished)

<!-- source: https://github.com/Mae-run/rm-academy -->
<!-- section: learning/getting-started -->
<!-- about: Unfinished Chinese offline training website for new RoboMaster members, with 10 courses, 1,379 written exercises with answers, and case studies of open-source robot projects. -->

A static website that teaches new RoboMaster members programming, embedded control and vision through 10 courses and 1,379 written exercises with answers. It is not robot code. The author, a junior vision group member, says it is far from complete.

[Repository](https://github.com/Mae-run/rm-academy) · JavaScript · license: MIT · last change 2026-10-02

## What you need

- A web browser; the site is static and works offline
- Optional portable build: 64-bit Windows, about 71 MB

## Build and run

1. Download or clone the repository.
2. Open `index.html` in a browser. It shows the home page and the learning path.
3. Alternative on 64-bit Windows: download `RM-Arsenal-Portable.exe` from the repository's Releases page and double-click it. No installation or network is needed.
4. Export a backup (.json file) before changing computers, because progress is stored only in the browser's localStorage.

## Where things are

| Path | What is there |
|---|---|
| [`index.html`](https://github.com/Mae-run/rm-academy/blob/main/index.html) | Home page and learning path |
| [`oss.html`](https://github.com/Mae-run/rm-academy/blob/main/oss.html) | Guide to the RoboMaster open-source projects used as case studies |
| [`practice.html`](https://github.com/Mae-run/rm-academy/blob/main/practice.html) | Exercise center |
| [`rm-embedded.html`](https://github.com/Mae-run/rm-academy/blob/main/rm-embedded.html) | Embedded control course: C board, motors, PID, CAN (120 exercises) |
| [`rm-vision.html`](https://github.com/Mae-run/rm-academy/blob/main/rm-vision.html) | RoboMaster vision course: armor plate detection, PnP, EKF (120 exercises) |
| [`rm-opencv.html`](https://github.com/Mae-run/rm-academy/blob/main/rm-opencv.html) | OpenCV course: full pipeline from pixels to armor plate (120 exercises) |
| [`rm-dl.html`](https://github.com/Mae-run/rm-academy/blob/main/rm-dl.html) | YOLO course: data, training, TensorRT, power rune (120 exercises) |
| [`rm-control.html`](https://github.com/Mae-run/rm-academy/blob/main/rm-control.html) | Advanced control course: feedforward, cascaded loops, LQR, trajectory (120 exercises) |
| [`ros2.html`](https://github.com/Mae-run/rm-academy/blob/main/ros2.html) | ROS 2 course: nodes, TF, navigation (120 exercises) |
| [`c.html`](https://github.com/Mae-run/rm-academy/blob/main/c.html) | C course (154 exercises); C++, Python and Linux are in cpp.html, python.html and linux.html |
| [`assets/`](https://github.com/Mae-run/rm-academy/tree/main/assets) | Site styles in css/; exercise banks and page scripts in js/ |
| [`help.html`](https://github.com/Mae-run/rm-academy/blob/main/help.html) | User manual for the site |

## Good to know

- The README is in Chinese and mentions no English version, so expect to translate the lessons and exercises before an English-speaking team can use them.
- The author wrote it while still learning and asks for reports of bugs, wrong exercises and unclear explanations. Check the technical content before teaching from it.
- Exercises per course: C 154, C++ 129, Python 126, and 120 each for Linux, ROS 2, embedded control, RoboMaster vision, OpenCV, YOLO and advanced control. Another 130 cover open-source projects.
- Case studies draw on Tongji `sp_vision_25`, Nanjing University of Science and Technology `rmcs_auto_aim_v2`, Harbin Institute of Technology `rm_radar`, `pb2025_sentry_nav`, Shenzhen University `breeze` and `CVRM2021-sjtu`.
- The README is inconsistent about the number of case studies: it says 14 in two places and 13 in the course table, and its breakdown (7 vision, 4 embedded control, 2 collections) adds up to 13.
- The site tracks chapter progress, quiz accuracy and a 14-day check-in streak, and collects wrong answers for review. The README describes no shared accounts or way for a team lead to see members' progress.
- The README does not explain how to add or edit exercises or how to build the Windows program. It says only that the exercise banks are among the scripts in `assets/js/`.
- MIT license. The repository was created and last changed on 2026-10-02, so there is no record of ongoing maintenance yet.
- This note is based on the README and file list only. The course pages themselves were not reviewed.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
