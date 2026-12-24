<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# PolySTAR (Polytechnique Montréal)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 12 links · Canada

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [PolySTAR robot firmware built on Taproot](https://github.com/PolySTAR-mtl/PolySTAR-Taproot) `EN` | code | C++ robot code for the RoboMaster Development Board, based on ARUW's Taproot library. The robot type is chosen at compile time. The readme covers setup on Linux, macOS, Windows and Docker, scons builds, and ST-Link or J-Link debugging. | PolySTAR (Polytechnique Montréal) · GPL-3.0 | [Repo notes](../../notes/repos/polystar-mtl-polystar-taproot.md) · [Taproot wiki](https://gitlab.com/aruw/controls/taproot/-/wikis/home) · [Taproot API documentation](https://aruw.gitlab.io/controls/taproot/) |
| [PolySTAR Taproot wiki: command-based programming and referee system setup](https://github.com/PolySTAR-mtl/PolySTAR-Taproot/wiki) `EN` | wiki | Explains command-based programming in Taproot (ARUW's C++ library), walks through a standard robot's control file, documents the feeder classes, and covers referee server and client setup. Intro text is mostly from WPILib, setup from ARUW. | PolySTAR (Polytechnique Montréal) | [Command-based programming overview](https://github.com/PolySTAR-mtl/PolySTAR-Taproot/wiki/Intro-to-CBP_Overview) · [Subsystems](https://github.com/PolySTAR-mtl/PolySTAR-Taproot/wiki/Intro-to-CBP_Subsystems) · [Commands](https://github.com/PolySTAR-mtl/PolySTAR-Taproot/wiki/Intro-to-CBP_Commands) · [Robot control file walkthrough](https://github.com/PolySTAR-mtl/PolySTAR-Taproot/wiki/Code-Examples_Robot-Control) · [Feeder pages index](https://github.com/PolySTAR-mtl/PolySTAR-Taproot/wiki/Feeder) · [Feeder unjam command](https://github.com/PolySTAR-mtl/PolySTAR-Taproot/wiki/FeederMoveUnjamCommand) |
| [PolySTAR shared Board A firmware for all robots](https://github.com/PolySTAR-mtl/CS-allRobots) | code | One STM32F4 HAL code base (CubeMX and Keil project) for every robot's Board A. Has source files for motors, PID, shooter, radio receiver, referee system, Jetson link and OLED debugging. No readme; archived in 2022. | PolySTAR (Polytechnique Montréal) | [Source folder](https://github.com/PolySTAR-mtl/CS-allRobots/tree/master/Src) |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [PolySTAR vision stack for Jetson with written setup guides](https://github.com/PolySTAR-mtl/robomaster-cv) `EN` | code | ROS 2 workspace with detection, tracking, decision and serial packages, plus darknet training and DeepStream deployment. Docs cover the ROS architecture, the serial link and building the whole pipeline on a Jetson from scratch. | PolySTAR (Polytechnique Montréal) · 2026 | [Jetson setup from scratch](https://github.com/PolySTAR-mtl/robomaster-2022-cv/blob/main/doc/pipeline_on_jetson_from_scratch.md) · [ROS intro slides and examples (French)](https://github.com/PolySTAR-mtl/formation-ros) |
| [PolySTAR 2026 vision workspace: ROS 2, darknet and DeepStream](https://github.com/PolySTAR-mtl/CV-2025) `EN` | code | ROS 2 Iron workspace for Jetson, with darknet for training and DeepStream for inference. Includes startup services and a recording script. Based on the previous year's repo, and several setup links point to the 2022 repo. | PolySTAR (Polytechnique Montréal) · 2026 | [Jetson setup from scratch (2022 repo)](https://github.com/PolySTAR-mtl/robomaster-2022-cv/blob/main/doc/pipeline_on_jetson_from_scratch.md) |
| [PolySTAR 2022 computer vision stack for Jetson Xavier (ROS, YOLOv3, DeepStream)](https://github.com/PolySTAR-mtl/robomaster-2022-cv) `EN` | code | ROS 1 nodes for detection, target choice and serial output, plus YOLOv3 training. DeepStream at FP16 raised Jetson Xavier NX speed from 8.5 to 36 FPS. English setup guide lists fixes for build errors. Archived November 2022. | PolySTAR (Polytechnique Montréal) · 2022 | [Jetson setup from scratch](https://github.com/PolySTAR-mtl/robomaster-2022-cv/blob/main/doc/pipeline_on_jetson_from_scratch.md) · [Detection training and deployment guide](https://github.com/PolySTAR-mtl/robomaster-2022-cv/blob/main/detection/README.md) · [Jetson serial port setup](https://github.com/PolySTAR-mtl/robomaster-2022-cv/blob/main/doc/serial.md) |
| [PolySTAR 2023 computer vision workspace (ROS, darknet, DeepStream on Jetson)](https://github.com/PolySTAR-mtl/robomaster-2023-cv) `EN` | code | ROS Melodic/Noetic workspace for robot detection, plus dataset preprocessing and darknet training scripts. Runs on a Jetson through DeepStream. Includes systemd services for autostart and recording. The datasets section is still a TODO. | PolySTAR (Polytechnique Montréal) · 2023 | [Repo notes](../../notes/repos/polystar-mtl-robomaster-2023-cv.md) · [Jetson setup guide (2022 repo)](https://github.com/PolySTAR-mtl/robomaster-2022-cv/blob/main/doc/pipeline_on_jetson_from_scratch.md) · [Darknet training and deployment notes (2022 repo)](https://github.com/PolySTAR-mtl/robomaster-2022-cv/blob/main/detection/README.md) |
| [PolySTAR 2021 vision code and dataset setup (archived)](https://github.com/PolySTAR-mtl/cv) `EN` | code | Python research and robot code with the TensorFlow models repo as a submodule. The readme covers Poetry and PyCharm setup, the DJI ROCO dataset, 8 labeled Twitch match videos, and a staged plan for automating aiming. | PolySTAR (Polytechnique Montréal) · 2021 | [DJI ROCO dataset (Google Drive)](https://drive.google.com/drive/folders/1AM3PqwwHzlK3tAS-1R5Qk3edPv0T4NzB) · [Labeled Twitch videos v1 (Google Drive)](https://drive.google.com/drive/folders/1TaxdzB57U9wII9K2VDOEP8vUMm94_cR7) |

## Learning paths

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [PolySTAR introductory ROS training (slides and example workspace)](https://github.com/PolySTAR-mtl/formation-ros) | course | French-language ROS 1 starter material: slides on ROS, client libraries and command-line tools, a sample workspace with Python and C++ packages and custom messages, and a ROS Noetic install guide for Ubuntu 20.04. | PolySTAR (Polytechnique Montréal) | [Quickstart](https://github.com/PolySTAR-mtl/formation-ros/blob/master/quickstart.md) · [ROS Noetic install guide](https://github.com/PolySTAR-mtl/formation-ros/blob/master/install.md) · [Slides folder](https://github.com/PolySTAR-mtl/formation-ros/tree/master/presentation) |

## Teams

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [PolySTAR (Polytechnique Montreal) LinkedIn page](https://www.linkedin.com/company/polystar-polymtl) | community | Mostly French page of a student robotics society founded in 2019. Runs four programs: mentoring, workshops, competition and the StarHACK event. Posts cover the Standard, Hero and Sentry it designed for ARC 2026 at Purdue University. | PolySTAR (Polytechnique Montréal) | login may be needed |

## Videos

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [PolySTAR (Polytechnique Montreal) YouTube channel, in French](https://www.youtube.com/@polystar4109) | website | French-language channel from 2020. Short Q&A clips introduce the mechanical, computer vision and control sub-teams, and a recruiting stream is archived. Shows how a Canadian team explains its structure to new members. | PolySTAR (Polytechnique Montréal) · 2020 | [What is PolySTAR?](https://www.youtube.com/watch?v=yGbX0LcpYxw) · [Mechanical team](https://www.youtube.com/watch?v=XCLEUgQOEho) · [Computer vision team](https://www.youtube.com/watch?v=gsMxnpgoHtg) · [Control and systems team](https://www.youtube.com/watch?v=DO9PlKUKE6M) · [2020 recruiting stream](https://www.youtube.com/watch?v=22gMFqXBPiU) |

## Community

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [PolySTAR GitHub organization (Polytechnique Montreal)](https://github.com/PolySTAR-mtl) `EN` | code | Taproot-based control code (GPL-3.0) and yearly vision repos with ROS workspaces, detector training code and a guide to running the pipeline on a Jetson from scratch. Repo notes mix English and French. | PolySTAR (Polytechnique Montréal) | [Repo notes: PolySTAR-Taproot](../../notes/repos/polystar-mtl-polystar-taproot.md) · [PolySTAR-Taproot](https://github.com/PolySTAR-mtl/PolySTAR-Taproot) · [robomaster-cv (ROS 2)](https://github.com/PolySTAR-mtl/robomaster-cv) · [robomaster-2022-cv](https://github.com/PolySTAR-mtl/robomaster-2022-cv) · [Jetson pipeline guide](https://github.com/PolySTAR-mtl/robomaster-2022-cv/blob/main/doc/pipeline_on_jetson_from_scratch.md) · [CS-allRobots (type A boards)](https://github.com/PolySTAR-mtl/CS-allRobots) · [elec-pcb](https://github.com/PolySTAR-mtl/elec-pcb) |
