# 24-JLU-AI-Exam: ROS 2 and navigation exam, Jilin University campus contest 2024

<!-- source: https://github.com/GnehSizum/24-JLU-AI-Exam -->
<!-- section: learning/robotics-courses -->
<!-- about: Nine exam tasks from Jilin University's 2024 campus contest covering ROS 2 communication, path planning, behavior decision and Nav2, with optional point cloud and simulation tasks. -->

Nine exam tasks for the AI group of Jilin University's 2024 RoboMaster campus contest, with a short primer on mobile robots. Tasks cover ROS 2 communication, path planning, behavior decision and Nav2, plus optional point cloud and simulation work. It is teaching material, not robot code.

[Repository](https://github.com/GnehSizum/24-JLU-AI-Exam) · C++ · TARS Go (Jilin University) · 2024 · license: not stated · last change 2024-03-11

## What you need

- ROS 2 Humble (recommended by the README)
- Navigation 2 (Nav2) for task 7
- Gazebo: the index entry places the Nav2 work in it, and the README lists it for simulation
- PCL (Point Cloud Library), recommended for optional task 8
- URDF, RViz and rqt for optional task 9
- C++ (the repository's main language)

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/GnehSizum/24-JLU-AI-Exam/blob/main/README.md) | Primer on perception, localization, decision, planning, control and simulation, showing which task tests each topic |
| [`Problems.md`](https://github.com/GnehSizum/24-JLU-AI-Exam/blob/main/Problems.md) | Full statements of the exam tasks |
| [`exam01-04/`](https://github.com/GnehSizum/24-JLU-AI-Exam/tree/main/exam01-04) | Folder for tasks 1 to 4: ROS 2 communication |
| [`exam05/`](https://github.com/GnehSizum/24-JLU-AI-Exam/tree/main/exam05) | Folder for task 5: path planning algorithms |
| [`exam06/`](https://github.com/GnehSizum/24-JLU-AI-Exam/tree/main/exam06) | Folder for task 6: behavior decision methods |
| [`exam07/`](https://github.com/GnehSizum/24-JLU-AI-Exam/tree/main/exam07) | Folder for task 7: deploying Navigation 2 |
| [`exam08/`](https://github.com/GnehSizum/24-JLU-AI-Exam/tree/main/exam08) | Folder for optional task 8: point cloud processing |
| [`simulation/`](https://github.com/GnehSizum/24-JLU-AI-Exam/tree/main/simulation) | Simulation folder; its contents are not described in the README |
| [`img/`](https://github.com/GnehSizum/24-JLU-AI-Exam/tree/main/img) | Image folder |

## Good to know

- The README gives no install, build or run steps. Read `Problems.md` first; its text was not available for this note, so any setup steps there are unknown.
- It is not stated whether the exam folders hold starter code, reference solutions or both. Check this before handing them to recruits as an exercise.
- Tasks 1 to 4 test ROS 2 communication (topics, services and actions), 5 path planning, 6 behavior decision and 7 Nav2 deployment. Tasks 8 (point clouds) and 9 (simulation and visualization) are optional extras.
- SLAM is explained briefly but not tested, because it needs some math background.
- Camera-based target detection and auto-aim are left to the vision group, and motor and chassis control to the embedded control group. Neither is tested.
- The README points out a naming trap: Nav2 calls the local motion planner a controller.
- There is no separate folder for task 9 at the top level. The `simulation/` folder may relate to it, but the README does not say so.
- No license is stated, so the terms for reusing the code or tasks are unclear. Ask the authors before redistributing.
- The last change was on 2024-03-11, and the README recommends ROS 2 Humble. The README text is in Chinese.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
