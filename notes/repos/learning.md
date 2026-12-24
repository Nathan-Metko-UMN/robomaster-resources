<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# Learning paths: notes on repositories

[Home](../../README.md) › [English notes on Chinese repositories](README.md)

## Electronics courses

- [GKD_HardwareLearning: STM32, PCB and embedded study path for new members, GKD team](gkd-rm-lab-gkd-hardwarelearning.md): Seven-stage study outline from GKD for new hardware and embedded members: STM32, PCB design, soldering, PID, then advanced branches; no code or board files.
- [RM2026 Hardware Sprint: 7-day LTspice and Git course, Hehuang Robotics (Qinghai Univ.)](qhu-hehuang-robotics-rm2026-hardware-sprint.md): 7-day hardware onboarding course from Hehuang Robotics with LTspice tasks on RC/LC filters, an LDO and a 12 V to 5 V buck, ending in a Git pull request and oral check.
- [RoboMaster hardware group learning guide: study plan for new electronics members (2024)](donotfreeze-robomaster-hardware-group-learning-guide.md): Study outline for new RoboMaster electronics members covering C, soldering, STM32 with CubeMX/HAL, basic circuits and JLCEDA PCB design, with suggested timing and links to Chinese tutorials.

## Embedded courses

- [awesome-es: embedded systems study roadmap and link list, UESTC software students](uestc404-awesome-es.md): Study roadmap and link list for embedded systems, from C and STM32 to RTOS and Linux drivers, by UESTC software students; general material with no robot code, last changed January 2022.
- [Controlled_data_documentation: embedded control study notes and motor manual index](whisper-wjh-controlled-data-documentation.md): Reading list for new embedded control members with C board, DJI, DAMIAO and LK motor manuals, a wheel-legged paper, and a correction to the LK feedback CAN ID.
- [HerKules embedded training: DM-MC02 USB debugger starter in Rust (University of Hong Kong)](hkuastar-embedded-training-template.md): Rust training template for the DM-MC02 (STM32H723VG): USB probe discovery demo, UART and CAN/control serial ports, and SWD chip ID reading. Not a full debug probe.
- [PnX RM2027 firmware training project for the DJI Type C board (HKUST Guangzhou)](hkustgz-robomaster-pnx-rm27-training-framework-hw.md): RM2027 recruit homework from PnX (HKUST Guangzhou): an STM32F407 Type C board skeleton with TODOs for drivers, PID, IMU, M2006 control and ThreadX threads.
- [stm_regis_hal: 68-lesson STM32F103 course comparing register-level and HAL code](czself-stm-regis-hal.md): A 68-lesson STM32F103C8T6 course in Chinese with paired register-level and HAL PlatformIO projects, from GPIO to FreeRTOS, CAN and a bootloader with UART, CAN and LoRa updates.

## Getting started

- [EC_Group: embedded control study guide and recruiting tasks (team not stated, Sept 2022)](azurespace531-ec-group.md): Study order and four microcontroller practice tasks for new embedded control members, from C and 8051 to STM32; README and PDF only, no robot code.
- [GKD_SoftwareLearning: onboarding path for software recruits, GKD (Southwest University)](gkd-rm-lab-gkd-softwarelearning.md): Onboarding guide from GKD (Southwest University) for software recruits: Linux and C++ setup, CAN, wiring and PID lessons, auto-aim and ROS-free navigation links, and an entry test.
- [RM Academy: offline training website for new RoboMaster members (Chinese, unfinished)](mae-run-rm-academy.md): Unfinished Chinese offline training website for new RoboMaster members, with 10 courses, 1,379 written exercises with answers, and case studies of open-source robot projects.

## ROS and robotics courses

- [24-JLU-AI-Exam: ROS 2 and navigation exam, Jilin University campus contest 2024](gnehsizum-24-jlu-ai-exam.md): Nine exam tasks from Jilin University's 2024 campus contest covering ROS 2 communication, path planning, behavior decision and Nav2, with optional point cloud and simulation tasks.
- [Creating 2D Laser SLAM from Scratch: ROS Noetic port of a six-lesson C++ course](scau-rm-nav-creating-2d-laser-slam-from-scratch.md): Six-lesson C++ course on 2D lidar SLAM, from scan reading to Karto with loop closure, ported to Ubuntu 20.04 and ROS Noetic.
- [NPU RoboCourse: ROS course on drones and ground robots (sample PDFs, setup guides)](cavayangtao-npurobocourse.md): Chinese-language ROS course from Northwestern Polytechnical University with 12 sample PDFs on vision, TF, drones, path planning and mapping, plus ROS 1 setup guides.
- [NUAA ROS exercise for recruits: client registration and dynamic topic subscription](nuaa-rm-ros-learn.md): Known problems and fixes from the issue threads of nuaa-rm/ros_learn.
- [Project 1: EKF Localization, a Python vision training assignment (TsingYun, season 2027)](tsingyun-robomaster-tsingyun-vision-tutorial-2027-1.md): TsingYun 2027 Python training assignment: implement motion models, beam and likelihood field sensor models, and EKF localization, with pytest checks and a pygame demo.
- [Robotics Engineers Study Plan: six-year self-study guide by Shuo Yang (Zhihu article copy)](mengyanggao-robotics-engineers-study-plan.md): Copy of Shuo Yang's 2016 Zhihu article: a year-by-year robotics study plan from freshman year to the second year of graduate school, with book lists and project ideas.
- [ROS2_navigation_littlecar: ESP32-S3 and Nav2 practice car, QDU VRobot, 2025](qdu-vrobot-ros2-navigation-littlecar.md): Practice ROS 2 car from Qingdao University's VRobot: ESP32-S3 motor control over micro-ROS, with a NUC running slam_toolbox and Nav2 with an RPLIDAR.
- [Trident control-navigation assignment: obstacle map exercise in ROS 2 and Gazebo](deanx-max-control-navigation-assignment.md): Trident training assignment: write LiDAR point projection and grid inflation in Python so a simulated robot avoids 120 pillars, using ROS 2 Humble and Gazebo Fortress in Docker.
- [Venom training: C++, ROS 2, wheel-legged balancing and Nav2 exercises (Venom)](venom-algorithm-training.md): Venom algorithm group's four-unit course with starter code: C++ and Git, ROS 2 with wheel-legged LQR/VMC control in MuJoCo, coordinate transforms, and Nav2 simulation.

## Vision courses

- [AlgMaterials: offline HTML programming and vision courses, TUP algorithm group](tup-robomaster-algmaterials.md): Eight offline HTML beginner courses in Chinese from team TUP, covering C++, Python, OpenCV, ROS 2, machine learning and deep learning, with exercises and sample code.
- [auto_aim_homework: armor plate auto-aim training assignment in C++](hjy0814-auto-aim-homework.md): C++ auto-aim training assignment: detector, classifier, camera driver and demo video are supplied, and the trainee writes the PnP solver and main program.
- [TsingYun Vision Aiming Tutorial: auto-aim training homework with a Unity simulator, 2027](tsingyun-robomaster-tsingyun-tutorial-vision-aiming.md): TsingYun's 2027 auto-aim homework: ArUco calibration, target detection with PnP, and a C++ EKF tracker, tested in a prebuilt Unity simulator.
- [Tutorial4New: four-volume vision group training textbook, Chang Kong Yu Feng (NUAA)](nuaa-rm-tutorial4new.md): Chinese LaTeX textbook in four volumes that trains new vision group members, from Linux and C++ to ROS2, auto-aim, radar station and navigation, with runnable examples.
