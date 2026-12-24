# NPU RoboCourse: ROS course on drones and ground robots (sample PDFs, setup guides)

<!-- source: https://github.com/cavayangtao/npurobocourse -->
<!-- section: learning/robotics-courses -->
<!-- about: Chinese-language ROS course from Northwestern Polytechnical University with 12 sample PDFs on vision, TF, drones, path planning and mapping, plus ROS 1 setup guides. -->

Teaching material for the basic stage of an intelligent unmanned systems course at Northwestern Polytechnical University, using ROS with drones and ground vehicles. It holds 12 sample lecture and lab PDFs, a syllabus and ROS setup guides. It is not code for a RoboMaster competition robot.

[Repository](https://github.com/cavayangtao/npurobocourse) · Shell · license: No commercial use of course content without permission · last change 2026-09-11

## What you need

- ROS 1 (one guide covers installing it on Ubuntu 24.04; its file name refers to Noetic)
- Ubuntu, or Windows with WSL (a separate guide covers ROS development in WSL)
- A drone and a ground vehicle for the hands-on labs; models are not named in the main README
- Optional: the course simulation environment, kept in the separate repository `npu-ius-lab/npurobocourse_sim`; since June 2025 it also supports combined simulated and real testing

## Build and run

1. Set up ROS first. For Ubuntu 24.04, follow `ubuntu24noetic.md` in the reference materials folder. For Windows, use the WSL guide in the same folder.
2. Read `install.sh` in the reference materials folder before running it. The main README does not explain what it installs.
3. Work through the sample PDFs in number order: 1.x covers ROS, 2.x image processing, TF and drones, 3.x path planning and ground vehicles.
4. To practice without hardware, get the simulation environment from `https://github.com/npu-ius-lab/npurobocourse_sim`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/cavayangtao/npurobocourse/blob/main/README.md) | Course overview, dated update log, links to the simulator and the Open32Drone project |
| Course samples folder (Chinese name, 13 files) | 12 PDFs plus a README: ROS, image processing, TF, drone face tracking, AprilTag tracking, path planning, mapping and navigation |
| Reference materials folder (Chinese name, 48 files) | Setup guides, scripts and, according to the main README, code examples |
| ubuntu24noetic.md (in reference materials) | Guide to installing ROS 1 on Ubuntu 24.04 |
| UbuntuROS.md (in reference materials) | By its name, notes on Ubuntu and ROS |
| UROS.md (in reference materials) | Topic not stated in the main README; content not checked |
| install.sh and clean.sh (in reference materials) | Shell scripts for installation and cleanup, judging by their names |
| Syllabus folder (Chinese name) | README with the schedule for the basic course |
| Teaching assistant list folder (Chinese name) | README crediting past teaching assistants |
| [`fig/`](https://github.com/cavayangtao/npurobocourse/tree/main/fig) | Images and a README |

## Good to know

- The PDFs have Chinese titles and the README is Chinese, so expect to need translation for the lab manuals.
- The labs cover general robotics skills. The README and file list show nothing on auto-aim, armor plates, the referee system or RoboMaster robot control.
- The most relevant PDFs for a RoboMaster team are likely the TF, computer vision, AprilTag, path planning and mapping/navigation ones, for example as sentry or vision group training.
- The PDFs are described as samples, so the full set of course slides may not be here.
- Only the basic course is on this branch. The README says the advanced course schedule is on other branches of the repository.
- The setup guide for Ubuntu 24.04 installs ROS 1, not ROS 2. Code written for ROS 2 will not carry over directly.
- The README says course content may not be used commercially without permission. No license file is stated. Contact: yangtao@nwpu.edu.cn.
- The course was a DJI and Ministry of Education cooperative education project from 2021 to 2023. The log is still updated: its latest entry, 2026-09-12, announces the open-source drone Open32Drone (`npu-ius-lab/open32drone`).
- The README gives no hardware list, drone or vehicle model, or build steps for the example code. Check the lab PDFs for these.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
