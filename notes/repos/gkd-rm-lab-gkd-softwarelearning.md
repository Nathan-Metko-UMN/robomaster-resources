# GKD_SoftwareLearning: onboarding path for software recruits, GKD (Southwest University)

<!-- source: https://github.com/GKD-RM-Lab/GKD_SoftwareLearning -->
<!-- section: learning/getting-started -->
<!-- about: Onboarding guide from GKD (Southwest University) for software recruits: Linux and C++ setup, CAN, wiring and PID lessons, auto-aim and ROS-free navigation links, and an entry test. -->

A reading and setup guide for new members of the GKD software group at Southwest University, split into embedded control and algorithm tracks. It covers Linux and C++ setup, short lessons on motor control, link lists for auto-aim and navigation, and an entry test. It is teaching material, not robot code to deploy.

[Repository](https://github.com/GKD-RM-Lab/GKD_SoftwareLearning) · C++ · GKD (Southwest University) · license: not stated · last change 2026-03-15

## What you need

- Ubuntu 24.04 or 22.04, installed as a physical dual boot (the guide advises against virtual machines)
- git, ssh, gcc, g++, cmake
- VSCode or CLion as the editor
- Navigation track: Livox MID-360 lidar SDK (Livox-SDK2)
- Navigation track: FAST_LIO, PCL, ndt_omp, Eigen, OpenCV

## Build and run

1. Install Ubuntu 24.04 or 22.04, then git, ssh, gcc, g++ and cmake.
2. Create a workspace folder with `mkdir ~/GKD_WorkSpace`.
3. Write and compile the first program by following `LearningExample/g++example.md`.
4. Build the team's robot code by following `LearningExample/BuildOurRMRepo.md`.
5. Control track: read `CanTutorial.md`, `CircuitTopology.md` and `PIDTutorial.md` in `LearningExample/`, then study the team's ControlLib and GKD_Control repositories.
6. Algorithm track: read `CircuitTopology.md`, then pick auto-aim (gkd_vision_26) or navigation (AutoSentry).
7. Finish with the entry test in `NeoRMControl_OneForALL-newbee/`. Experienced recruits may go straight to it.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/GKD-RM-Lab/GKD_SoftwareLearning/blob/main/README.md) | The learning path, with all links for both tracks |
| `LearningExample/g++example.md` | First program, HelloGKD |
| `LearningExample/BuildOurRMRepo.md` | How to compile the team's robot code |
| `LearningExample/CanTutorial.md` | CAN communication between main controller and motors |
| `LearningExample/CircuitTopology.md` | Wiring topology between robot parts, required for both tracks |
| `LearningExample/PIDTutorial.md` | PID, the main motor control algorithm used by the team |
| [`NeoRMControl_OneForALL-newbee/`](https://github.com/GKD-RM-Lab/GKD_SoftwareLearning/tree/main/NeoRMControl_OneForALL-newbee) | Entry test for recruits |
| [`Images/`](https://github.com/GKD-RM-Lab/GKD_SoftwareLearning/tree/main/Images) | Image files |

## Good to know

- The README is in Chinese. This note rests on the README and top-level file list only; the lesson files and the entry test were not read, so their depth and language are not confirmed.
- Most of the technical value is in linked repositories under GKD-RM-Lab: ControlLib (motor drivers), GKD_Control (embedded control), gkd_vision_26 (auto-aim) and AutoSentry (navigation).
- The team's navigation uses native C++ instead of ROS. It builds on FAST_LIO for point cloud scanning, PCL and ndt_omp for matching, OpenCV for grid maps, and A* with path smoothing for planning.
- The auto-aim reading list points to outside work: NeoZng's vision_tutorial, a CSDN article on traditional vision methods, the TJURM-2024 auto-aim framework, and OpenRM-2024, a vision algorithm library credited as native C++.
- For C++ the guide recommends the Cherno video series on YouTube and says a version with Chinese subtitles is on Bilibili. Practice exercises are in a separate repository, GKD-RM-Lab/rmNewBee.
- The README also links a team code repository, zzLinus/NeoRMControl_OneForALL, and the team's video tutorials on Bilibili.
- The README names no motor models, controller boards or cameras, and does not describe the content or pass criteria of the entry test.
- Some steps are specific to recruits in China, such as setting up access to Google and GitHub and meeting the team in person after finishing.
- No license is stated, so ask the team before reusing the material. The last change was on 2026-03-15.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
