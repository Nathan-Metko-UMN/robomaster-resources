<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# CU Robotics (University of Colorado Boulder)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 25 links · USA

Shares robot-agnostic Teensy 4.1 firmware, Docker tools for multi-camera calibration, Rust bindings for NVIDIA and LiDAR libraries, and a design guide with Onshape CAD for a 42 mm hero screw feeder used since 2023. Placed 4th at the 2021 North American league. Everything is in English; the firmware and calibration tools are MIT, but most other repos state no license.

## Mechanical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [CU Robotics 42 mm screw feeder](https://docs.google.com/presentation/d/1lXdE0LEHKuhr2VSyFsHxEvC9DVIqyMf3kDmxLNW-c5Y/edit) `EN` | CAD | Design guide and example Onshape CAD for a hero screw feed: one turn feeds one ball, driven by an M2006 without gear reduction. Used on CU's hero since 2023; only jam was with very dirty balls. Covers jam causes, fixes and minimum hopper footprint. | CU Robotics (University of Colorado Boulder) · 2025 | [Onshape model](https://cad.onshape.com/documents/33e41d0336f157171911d4e1/w/26cd51c79d6fc36a2a65c719/e/4ad91744f9d6d89620d92486) · [Assembly (STEP)](https://drive.google.com/file/d/1z7ImuNVA_EA3FMAnv8DLDEz2hA8L6waL/view) · [All CAD exports and license](https://drive.google.com/drive/folders/1JT4NUGq7hKoa-PWliytbiU5wc59fwcPD) · [Conference talk video](https://www.youtube.com/watch?v=IOvTszezsFc) · [Project page](https://cad.onshape.com/documents/33e41d0336f157171911d4e1) |
| [Infantry robot walkthrough by CU Boulder, 2021](https://www.youtube.com/watch?v=4cPAmSQSOs8) `EN` | video | A 6-minute guided tour of the infantry robot CU Robotics took to the 2021 North American league at Texas A&M, where the team placed 4th. | CU Robotics (University of Colorado Boulder) · 2021 |  |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [CU Robotics firmware platform for Teensy 4.1](https://github.com/CU-Robotics/firmware) `EN` | code | Robot-agnostic firmware for a PJRC Teensy 4.1 instead of a DJI board. It talks to any device running hive. Make targets build, upload and test the code, and documentation is built on every merge to main. External libraries carry their own licenses. | CU Robotics (University of Colorado Boulder) · 2027 · MIT | [Repo notes](../../notes/repos/cu-robotics-firmware.md) · [Generated docs](https://cu-robotics.github.io/firmware/) |
| [Rust bindings for the Unitree L2 LiDAR SDK](https://github.com/CU-Robotics/unilidar_sdk2_cxx) `EN` | code | Rust wrapper around Unitree's unilidar_sdk2 (vendored v2.0.10, aarch64 and x86_64 binaries), with examples and Ethernet setup commands. The author says struct order and packet types still need testing. | CU Robotics (University of Colorado Boulder) · 2026 | [Original Unitree SDK](https://github.com/unitreerobotics/unilidar_sdk2) |
| [Buff-Code: CU Boulder robot code and build tool (archived)](https://github.com/CU-Robotics/buff-code) `EN` | code | Rust ROS nodes, Teensy firmware (PlatformIO), and detector and tracker nodes, plus buffpy, a command-line tool that builds the code and installs it on robots over Ethernet. Ubuntu or Docker. Deprecated; last push October 2023. | CU Robotics (University of Colorado Boulder) | [Getting started wiki](https://github.com/CU-Robotics/buff-code/wiki/Getting-Started) |
| [CU Robotics 2021 mecanum infantry firmware](https://github.com/CU-Robotics/robomaster-2021) `EN` | code | STM32 control code in C (Keil MDK) for one 17 mm infantry robot with mecanum wheels, 120 degree pitch range and continuous yaw through a slip ring. The build and upload instructions were never finished. | CU Robotics (University of Colorado Boulder) · 2021 |  |
| [Prebuilt tycmd binary for flashing and monitoring Teensy boards on macOS](https://github.com/CU-Robotics/tycmd) `EN` | tool | Universal macOS 11+ binary (Apple Silicon and Intel) of the TyTools command-line Teensy flasher and monitor, used by the team's firmware setup script. README gives the source commit and rebuild steps. | CU Robotics (University of Colorado Boulder) · Unlicense | [TyTools setup script (firmware repo)](https://github.com/CU-Robotics/firmware/blob/main/tools/install_tytools.sh) · [Upstream source (Koromix/rygel)](https://github.com/Koromix/rygel) |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [CU Robotics camera calibration and synthetic armor plate images](https://github.com/CU-Robotics/perception-tools) `EN` | tool | Docker tools for multi-camera calibration with mrcal, plus a Blender script that renders armor plate images with known poses for training or testing a detector, using the real camera model. | CU Robotics (University of Colorado Boulder) · 2027 · MIT | [Code tour](../../notes/code-tours/cu-robotics-perception-tools.md) |
| [CU Boulder Buff-Code: ROS auto-aim and robot deployment tools](https://github.com/CU-Robotics/buff-code-public) `EN` | code | October 2022 public snapshot of the team's main codebase. Has YOLOv5 armor detection, target tracking, a serial-to-ROS bridge and BuffPy, a Python tool to build and install robot code. For Ubuntu 18, Jetson or Docker; unfinished. | CU Robotics (University of Colorado Boulder) | [Getting started wiki (main repo)](https://github.com/CU-Robotics/buff-code/wiki/Getting-Started) · [Team website](https://curobotics.net) |
| [trt-rs: Rust inference runtime for NVIDIA TensorRT](https://github.com/CU-Robotics/trt-rs) `EN` | code | Small Rust runtime for running models through the NVIDIA TensorRT SDK, with bindings generated by CXX. Started May 2026. The readme is two sentences, with no usage guide or license. | CU Robotics (University of Colorado Boulder) · 2026 |  |
| [BuffBot 2022 vision scripts for YOLOv5 on the Luxonis OAK-D](https://github.com/CU-Robotics/vision-scripts) `EN` | code | Python scripts to run YOLOv5 on a Luxonis OAK-D, make synthetic training images by pasting green-screen photos onto new backgrounds, and move models to and from AWS S3 (unfinished). Includes one model blob. Last updated May 2022. | CU Robotics (University of Colorado Boulder) · 2022 | [Colab: YOLOv5 training and OAK-D blob conversion](https://colab.research.google.com/github/luxonis/depthai-ml-training/blob/master/colab-notebooks/YoloV5_training.ipynb) |
| [mrhive: Rust wrappers for the mrcal camera calibration toolkit](https://github.com/CU-Robotics/mrhive) `EN` | code | Safe Rust wrappers for selected C APIs of mrcal, a camera-modeling toolkit. Covers only part of mrcal. The README is one sentence, with no build or usage steps. Last updated December 2026. | CU Robotics (University of Colorado Boulder) |  |
| [Precompiled OpenCV 4.13.0 binaries for aarch64 and x86](https://github.com/CU-Robotics/opencv-debs) `EN` | tool | Prebuilt OpenCV 4.13.0 in separate aarch64 and x86 folders, which can save a source build. There is no README, so check the build options and target OS before installing. | CU Robotics (University of Colorado Boulder) |  |
| [vpi-rs: Rust bindings for NVIDIA VPI 3.0](https://github.com/CU-Robotics/vpi-rs) `EN` | code | Raw bindgen bindings plus safe Rust wrappers for the C API of NVIDIA's Vision Programming Interface (VPI) 3.0. Includes an examples folder. Last updated October 2026. | CU Robotics (University of Colorado Boulder) |  |

## Team administration

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [CU Robotics 2026-27 sponsorship packet and sponsors page](https://curobotics.net/sponsors.html) `EN` | website | Short 5-page packet with three levels: Backer $500, Supporter $2,000 and Sponsor $5,000 (limit 3). Lists perks such as resumes on request, a career fair at a team meeting and robot logos, plus how to pay and claim the tax deduction. | CU Robotics (University of Colorado Boulder) · 2027 | [Sponsorship packet 2026-27 (PDF)](https://curobotics.net/docs/sponsorship-packet-2026-27.pdf) |
| [CU Robotics 2022 crowdfunding page: team size, sponsors and nonprofit status](https://www.gofundme.com/f/help-cu-robotics-compete) `EN` | website | Example of a small team fundraiser: $2,590 raised against a $2,000 goal from 14 donations, for robot materials before the 2022 North American 3v3 event. Names three corporate sponsors and notes the club is an incorporated nonprofit. | CU Robotics (University of Colorado Boulder) · 2022 |  |
| [CU Robotics remote emergency stop on ESP32](https://github.com/CU-Robotics/panic) `EN` | code | C++ code for a remote emergency stop, split into panic button and kill switch folders. The kill switch is a PlatformIO Arduino project for a NodeMCU-32S (ESP32) using ESP Async WebServer. Last pushed November 2022. No wiring in the readme. | CU Robotics (University of Colorado Boulder) | [Kill switch project](https://github.com/CU-Robotics/panic/tree/main/kill-switch) · [Panic button folder](https://github.com/CU-Robotics/panic/tree/main/panic%20button) |

## Teams

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [CU Robotics team site and sponsorship packet (CU Boulder)](https://curobotics.net/) `EN` | website | Site of the Boulder team, active since 2020: a 3D robot viewer, short hero, sentry and infantry descriptions, first-person video from RoboMaster North America 2025, weekly meeting times, and the 2026-27 sponsorship packet as a PDF. | CU Robotics (University of Colorado Boulder) · 2027 | [2026-27 sponsorship packet PDF](https://curobotics.net/docs/sponsorship-packet-2026-27.pdf) · [Results timeline](https://curobotics.net/achievements.html) · [YouTube channel](https://www.youtube.com/@curoboticsteam) · [RMNA 2025 first-person footage](https://www.youtube.com/watch?v=O2fp67X3vsg) · [2021 infantry walkthrough](https://www.youtube.com/watch?v=4cPAmSQSOs8) · [Project page](https://www.linkedin.com/company/cu-robotics) |

## Events and results

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [CU Robotics timeline: competition placements by season since 2020](https://curobotics.net/achievements.html) `EN` | website | Season-by-season results of the CU Boulder team: top 8 in 3v3 in 2023, 2nd in 1v1 in 2024, 1st in 1v1 and 2nd in 3v3 in 2025, and 4th in ARC 3v3 in 2026. Includes team and robot photos. | CU Robotics (University of Colorado Boulder) · 2026 |  |

## Videos

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [CU Robotics first-person footage from RoboMaster North America 2025](https://www.youtube.com/watch?v=O2fp67X3vsg) `EN` | video | First-person video from the 2025 North American competition, featured on the team's home page. The team's timeline lists 1st place in 1v1 and 2nd in 3v3 that season. | CU Robotics (University of Colorado Boulder) · 2025 |  |
| [CU Robotics 2021 infantry robot showcase](https://forums.arc-robotics.org/t/infantry-showcase-cu-robotics-2021/35) `EN` | video | Team video explaining how CU Robotics' infantry robot for the 2021 North American RMUL works. It was designed during the pandemic and built without prototyping first. The topic text lists no CAD or code. | CU Robotics (University of Colorado Boulder) · 2021 | [Infantry walkthrough video (YouTube)](https://www.youtube.com/watch?v=4cPAmSQSOs8) |
| [CU Robotics (CU Boulder) YouTube channel](https://www.youtube.com/@curoboticsteam) `EN` | website | Ten videos from 2021 to 2025: season recaps for RMNA 2024, which the team hosted, and RMNA 2025, plus teasers, a team intro and the 2021 final robot assessment submission. | CU Robotics (University of Colorado Boulder) | [RMNA 2025 video](https://www.youtube.com/watch?v=O2fp67X3vsg) · [RMNA 2024 recap](https://www.youtube.com/watch?v=r07aeFqmROU) · [2021 final robot assessment](https://www.youtube.com/watch?v=X8-XSy0dIO0) |

## Software tools

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Waggle: live robot telemetry dashboard in the browser](https://github.com/CU-Robotics/waggle) `EN` | tool | Rust server and React page for watching robot data live. Programs POST JSON batches over HTTP; viewers get plots, images and poses over WebSocket at up to 100 Hz. Repo is archived, and the replay and export scripts in the README are missing from it. | CU Robotics (University of Colorado Boulder) · 2026 · MIT | Repository is archived (read-only) |

## Community

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [CU Robotics Discord server (University of Colorado Boulder)](https://discord.gg/Ym2kEbnNzg) `EN` | community | Server of CU Boulder's team, which has built RoboMaster and ARC robots since 2020. The team website points here for meeting schedule changes and for joining. About 785 members in December 2026. | CU Robotics (University of Colorado Boulder) | [Team website](https://curobotics.net/) · Discord account needed |
| [CU Robotics GitHub organization (Colorado Boulder)](https://github.com/CU-Robotics) `EN` | code | 18 repos. The main one is MIT-licensed, robot-agnostic firmware for the Teensy 4.1. Others include Rust bindings for NVIDIA VPI, TensorRT and mrcal, a Rust repo for the unilidar SDK 2, precompiled OpenCV binaries and perception tools. | CU Robotics (University of Colorado Boulder) | [Repo notes: firmware](../../notes/repos/cu-robotics-firmware.md) · [firmware (Teensy 4.1)](https://github.com/CU-Robotics/firmware) · [vpi-rs](https://github.com/CU-Robotics/vpi-rs) · [trt-rs](https://github.com/CU-Robotics/trt-rs) · [mrhive (mrcal bindings)](https://github.com/CU-Robotics/mrhive) · [waggle](https://github.com/CU-Robotics/waggle) · [buff-code-public (older code)](https://github.com/CU-Robotics/buff-code-public) |
