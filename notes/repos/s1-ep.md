<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# RoboMaster S1 and EP: notes on repositories

[Home](../../README.md) › [English notes on Chinese repositories](README.md)

## Mods and teardown

- [DankDroneDownloader: DJI firmware archive covering RoboMaster S1 and EP](cs2000-dankdronedownloader.md): Known problems and fixes from the issue threads of cs2000/DankDroneDownloader.
- [MicroPython CAN bus controller for the RoboMaster S1 on STM32](johniebraaf-robomaster-micropython.md): Known problems and fixes from the issue threads of JohnieBraaf/Robomaster-Micropython.
- [RoboMaster S1 control over CAN with STM32 and ROS 1: code and protocol articles](robomasters1challenge-robomaster-s1-can-hack.md): Known problems and fixes from the issue threads of RoboMasterS1Challenge/robomaster_s1_can_hack.
- [RoboMaster S1 root guide and unofficial EP SDK patch](collabnix-robomaster.md): Known problems and fixes from the issue threads of collabnix/robomaster.

## Projects

- [BrickPick: autonomous brick picking with a RoboMaster EP arm (ROS 2 Humble)](kunliangchen-brickpick.md): ROS 2 Humble package that lets a RoboMaster EP with arm and YDLidar navigate a mapped room, detect bricks with YOLO and pick them up under behavior tree control.
- [CodeForRMYC: one author's RoboMaster youth competition programs, 2020 to 2024](ddog-offical-codeforrmyc.md): One author's 2020 to 2024 archive of RoboMaster youth competition and drone maze programs, for the RoboMaster app and Mind+.
- [dgzx-robomaster Pi-robot: Raspberry Pi to RoboMaster robot serial link, Team EOR (DGZX)](aunnno-dgzx-robomaster-converstion-pi-robot.md): Two Python scripts from Team EOR (DGZX) for a 115200 baud serial link between a RoboMaster robot and a Raspberry Pi, with handshake, heartbeat, skill triggers and status codes.
- [dspy-tool: convert RoboMaster .dsp program files to and from Python (RMYC-Lab)](rmyc-lab-dspy-tool.md): Python command-line tool that converts DJI RoboMaster .dsp program files to Python or XML and back, with a terminal file manager for browsing them.
- [EasyS1: Sublime Text plugin for writing RoboMaster S1 Python code (2019)](kairo-pi-robomaster-easy-s1.md): Sublime Text 3 plugin from 2019 that completes RoboMaster S1 Python functions, parameters and enum values; finished code must be pasted into the RoboMaster app.
- [ep_pick_place: ROS 2 fixed-point pick-and-place for RoboMaster EP, simulated and real](lbwnb66696-lab-ep-pick-place.md): ROS 2 Humble package that makes a RoboMaster EP pick up a bottle at a preset point, turn 45 degrees and place it, in CoppeliaSim or on the real robot, without vision.
- [EPCare: home floor inspection and tidying robot built on the RoboMaster EP](as1m0v124-epcare.md): Graduation project that makes a RoboMaster EP patrol a home, detect trip hazards and grasp small items; sorting items into zones was not yet proven on the robot in December 2026.
- [Experiment 3: RoboMaster EP desktop object sorting in CoppeliaSim (team not known)](hbyhby123-experiment3-desktop-object-auto-sorting.md): CoppeliaSim simulation in Python where a RoboMaster EP sorts blue prisms and red cylinders into two bins using color and shape detection, with demo scripts, logs and videos.
- [Green ball tracker for RoboMaster robots in Go](brunoga-robomaster-tracker.md): Known problems and fixes from the issue threads of brunoga/robomaster-tracker.
- [Hogwarts: web dashboard for remote-controlled robot studies with children](frovaaa-hogwarts.md): Known problems and fixes from the issue threads of frovaaa/hogwarts.
- [LLM-Assisted Mobile Robot Task Planning: language-driven RoboMaster simulation in Webots](jianqu0817-llm-assisted-mobile-robot-task-planning.md): LLM task planner for a simulated RoboMaster in Webots and ROS 2 Humble, with three validated skills, optional A* navigation and limited retries.
- [MAS S1 System: closed-loop multi-robot lab framework for RoboMaster S1 with OptiTrack](qiubinquan-mas-public.md): Python 3.11 lab framework that controls several RoboMaster S1 robots in closed loop from OptiTrack poses, with three controllers, safety stops, CSV logging and mock tests.
- [NMPC_IN_RMTT: nonlinear MPC waypoint flight for the RoboMaster TT drone](jasonzzhu0514-nmpc-in-rmtt.md): Python workspace that flies a RoboMaster TT drone through XYZ waypoints with nonlinear MPC and VRPN positioning, including identification flights and model fitting.
- [NUS web remote control for RoboMaster robots over WebRTC](nusrobomaster-nus-robomaster-interactive-showcase.md): Known problems and fixes from the issue threads of nusrobomaster/NUS_RoboMaster_Interactive_Showcase.
- [OpenWiFi-Robomaster: Tkinter GUI controller for RoboMaster EP/S1 (plaintext SDK, TCP)](zrmmin-openwifi-robomaster.md): Python Tkinter app to drive a RoboMaster EP/S1 over the plaintext SDK (TCP), with live video, chassis, gimbal and arm panels, and gamepad control.
- [PingpongPickRobot: ping-pong ball pickup and color sorting on a RoboMaster EP](ryankreys-pingpongpickrobot.md): RoboMaster EP robot that maps a closed field, patrols it, and picks up and sorts yellow and white ping-pong balls using ROS 2 Humble and YOLO; grasping is not yet calibrated.
- [RM-Hunter: armor plate auto-aim for RoboMaster EP on a Huawei Atlas 200I DK A2](bluedarkup-airs-rm-2025.md): Python armor plate auto-aim for RoboMaster EP on a Huawei Atlas 200I DK A2, with YOLO detection, Kalman tracking and PID plus feedforward gimbal control, but no projectile drop compensation.
- [rmep_arm_grasp: RoboMaster EP arm pick-and-place and sorting, simulation and real robot](zl-ouc-rmep-arm-grasp.md): ROS 2 Humble pick-and-place for the RoboMaster EP arm in Gazebo and on hardware (5/5 each), plus camera-based tabletop sorting with 6/6 placed in simulation.
- [rmtt_base: Python flight control and data logging for the RoboMaster TT drone](nathanielneil-rmtt-base.md): Python command-line control of the RoboMaster TT (Tello) drone over Wi-Fi, with video and photo capture, 50 Hz sensor logging to CSV, and a height control experiment.
- [RMYC Raspi Framework: Raspberry Pi control of RoboMaster S1 and EP robots in Python](n1ghts4kura-rmyc-raspi-framework.md): Python framework from a youth competition (RMYC) team for controlling a RoboMaster S1 or EP from a Raspberry Pi, with a match program and a web data collection tool.
- [robo_ex3: RoboMaster EP tennis ball and bottle sorting, course experiment 3, group 21](lyc-0428-robo-ex3.md): Course project that uses YOLO to find, grasp and sort tennis balls and bottles with a RoboMaster EP, in Gazebo simulation and on the real robot.
- [RoboMaster Development Collection: S1 and EP notes, project survey and demo scripts](lgp2013-robomaster-dev-collection.md): Notes and Python demo scripts for the DJI RoboMaster S1, EP and EP Core: a survey of 10 open-source projects, custom audio options and PC SDK connection tests.
- [RoboMaster EP course project: line following, target shooting and parking](ogusukunitoki989-svg-robomaster-ep-autonomous-driving.md): Python, OpenCV and YOLOv8 code that drives a RoboMaster EP around a yellow-bordered course track, aims infrared at 3 of 5 targets and parks, with trained weights and an SDK patch.
- [RoboMaster EP position estimation and torque control simulator (2020 summer camp task)](shockley6668-robomaster-summer-camp-2020.md): Python 3.8 simulator of a mecanum-wheel RoboMaster EP for practicing position estimation from noisy sensors and wheel torque control.
- [RoboMaster EP summer course scripts: line following, marker photos, red-light stop (2026)](hanlinji4002-summer-semester-project-for-robomaster-s1.md): Summer course Python scripts for the DJI RoboMaster EP: PID line following, ArUco marker photos, red-light stopping and lap timing.
- [RoboMaster EP Task 3: three-class tabletop sorting with YOLO11 and ROS 2](natiisilva438-byte-robomaster-ep-task3-yolo.md): RoboMaster EP course project that sorts yogurt, chips and blocks with YOLO11s, the arm and gripper, with weights, offline tests and ROS 2 nodes; no full YOLO robot run is documented.
- [RoboMaster EP Vision Patrol: line following with marker and red light detection](ryankreys-robomaster-ep-vision-patrol-target-recognition.md): Python program for the DJI RoboMaster EP that follows a blue line, aims the gimbal at numbered red markers, and stops at round red lights.
- [RoboMaster right-angle gap recovery: Python line-following course project](archesiegfried-robomaster-right-angle-gap-recovery.md): Python course project for low-speed line following on a RoboMaster robot, with a long-gap line recovery routine tested only offline.
- [RoboMaster S1 and EP simulator for CoppeliaSim](jeguzzi-robomaster-sim.md): Known problems and fixes from the issue threads of jeguzzi/robomaster_sim.
- [RoboMaster S1 YOLO11 + local llama.cpp demo: person follow, gestures, LLM action choice](lgp2013-robomaster-s1-yolo11-llama.md): Python demo for the DJI RoboMaster S1 that follows people with YOLO11, reads hand gestures and lets a local LLM suggest actions from a safe fixed list.
- [robomaster-car-dev: RoboMaster EP desktop control console for Windows](epiphany-ss-robomaster-car-dev.md): Windows Python console, Wi-Fi pairing scripts and offline demo for the RoboMaster EP education robot; the full console is not yet tested on a real robot.
- [robomaster-final-project: low-speed line following for a DJI RoboMaster SDK robot (course)](archesiegfried-robomaster-final-project.md): Python course project for low-speed camera line following on a DJI RoboMaster SDK robot, with lost-line recovery and offline tests; recovery is untested on hardware.
- [robomaster-pick-place-sim: RoboMaster EP arm pick and place in ROS 2 and Gazebo](x-u-e-b-a-o-robomaster-pick-place-sim.md): ROS 2 Humble and Gazebo Fortress course project for fixed-point pick and place with a RoboMaster EP arm, with a real-robot branch but no verified trial results.
- [robomaster-tt-control: RoboMaster TT (Tello) drone control app with video and gestures](davidxuautel-robomaster-tt-control.md): Python app to fly a RoboMaster TT (Tello) drone with live video, keyboard, hand gestures and swappable inference, plus a MuJoCo twin.
- [robot-vln: ROS 2 vision-language navigation on a RoboMaster S1 (InternVLA-N1)](nextbg-robot-vln.md): ROS 2 Humble setup for vision-language navigation on a RoboMaster S1 with Livox Mid-360, GNSS and camera. InternVLA-N1 runs on a GPU server; driving by the model is not yet tested.
- [Robot_Lab3: RoboMaster EP tabletop object sorting with ROS 2 (simulation and real robot)](yuriocean-robot-lab3.md): ROS 2 Humble packages that sort tabletop objects from a 2 x 3 grid with a RoboMaster EP, in CoppeliaSim or on the real robot with YOLO.
- [Robotic-Arm-Precision-Gripping: RoboMaster EP pick-and-place, ROS 2 sim and SDK script](jay-shao-robotic-arm-precision-gripping.md): ROS 2 Humble and Gazebo pick-and-place demo for the RoboMaster EP arm, plus a separate Python SDK script for the real robot; the simulated block is moved by script, not gripped.
- [S1 Line Guard: line-following sentry program for the DJI RoboMaster S1](dead-lee-s1-line-guard.md): Single-file Python program for the DJI RoboMaster S1 that patrols a blue line, scans for people, then warns and fires gel beads in 3 s bursts.
- [S1framework: Python driving and auto-aim framework for the RoboMaster S1 (SRM, 2021)](chaostheory-jin-robomaster-s1framework.md): Python framework from SRM's 2021 campus contest for driving a RoboMaster S1 by keyboard and plugging in your own auto-aim code, with a debug mode that runs on recorded video.
- [sounda: voice and vision-language control for a RoboMaster S1 on Jetson Orin Nano](shawnwf-sounda.md): ROS 2 package for a RoboMaster S1 on Jetson Orin Nano with offline speech, online Qwen-VL, YOLOv8-nano obstacle avoidance and a behavior tree.
- [Team 06 RoboMaster EP: modular Python course code for line following and S1 markers, 2026](nisconder-team06-robomaster-ep.md): Python 3.8 course code for a stock RoboMaster EP: blue line following, S1 marker photos and red-light stops, with 359 offline tests but no proven full run on the robot.
- [TTCDist: distance from a moving single camera using time-to-contact](prgumd-ttcdist.md): Known problems and fixes from the issue threads of prgumd/TTCDist.

## ROS drivers

- [EP_navigation v1.1: ROS 2 Humble mapping and navigation for RoboMaster EP](uem-embodied-ai-lab-ep-navigation-ros2.md): ROS 2 Humble workspace for mapping and navigation on a RoboMaster EP with a 2D lidar, slam_toolbox, Nav2 and an optional HI12 IMU; map quality is not yet accepted.
- [EP_navigation_Ros1: RoboMaster EP mapping and navigation on ROS Noetic (UEM Lab)](uem-embodied-ai-lab-ep-navigation-ros1.md): ROS Noetic workspace for 2D mapping and autonomous navigation on the DJI RoboMaster EP, using an RPLIDAR A2, a HiPNUC HI12 IMU and an optional D435i.
- [robomaster_gui: strategy-game style control screen for UWB-tracked robots (MohismLab)](mohismlab-robomaster-gui.md): Godot 4.5 and ROS 2 Humble control screen that shows UWB-tracked S1 robots, quadrupeds and drones in 3D and moves selected robots in formation.
- [robomaster_ros (tatsuyai713 fork): ROS 2 driver for DJI RoboMaster S1 and EP](tatsuyai713-robomaster-ros.md): ROS 2 Humble/Jazzy driver for DJI RoboMaster S1 and EP, with two S1 Wi-Fi backends, PS5 and keyboard teleop, video, audio and URDF models; Japanese README.
- [ROS 2 driver, messages and URDF models for the RoboMaster EP and S1](jeguzzi-robomaster-ros.md): Known problems and fixes from the issue threads of jeguzzi/robomaster_ros.
- [ROS1 Noetic driver for RoboMaster S1 and EP](jukindle-robomaster-ros.md): Known problems and fixes from the issue threads of jukindle/robomaster_ros.

## SDK and official docs

- [Arduino library for the RoboMaster TT (Tello Talent) drone's ESP32 module](robomaster-rmtt-libs.md): Known problems and fixes from the issue threads of RoboMaster/RMTT_Libs.
- [C++ library to control RoboMaster robots over the internal CAN bus](proroklab-robomaster-sdk-can.md): Known problems and fixes from the issue threads of proroklab/robomaster_sdk_can.
- [DJI RoboMaster Python SDK for the EP robot and Tello EDU drones](dji-sdk-robomaster-sdk.md): Known problems and fixes from the issue threads of dji-sdk/RoboMaster-SDK.
- [Go SDK for RoboMaster S1 and EP, built on DJI's Unity Bridge library](brunoga-robomaster.md): Known problems and fixes from the issue threads of brunoga/robomaster.
- [RoboMaster S1 Wi-Fi SDK: unofficial Python control of the S1 from a PC](tatsuyai713-robomaster-s1-wifi-sdk.md): Unofficial Python SDK and GUI apps to control a DJI RoboMaster S1 from a PC over Wi-Fi, directly or through a bridge program on the robot; the bridge is not fully verified on hardware.
- [RoboMasterPy: community Python client and app framework for the EP](nanmu42-robomasterpy.md): Known problems and fixes from the issue threads of nanmu42/robomasterpy.
- [robowrap: simplified Python wrapper for the RoboMaster EP SDK, for students](mrdavieskellett-robomasterwrapper.md): Known problems and fixes from the issue threads of MrDaviesKellett/robomasterWrapper.
- [Short 2019 link list for the RoboMaster S1](open-ai-robot-awesome-dji-robomaster.md): Known problems and fixes from the issue threads of open-ai-robot/awesome-dji-robomaster.
- [tello-asyncio: async Python library for Tello EDU and RoboMaster TT drones](robagar-tello-asyncio.md): Known problems and fixes from the issue threads of robagar/tello-asyncio.
- [Unofficial Python library for Tello EDU and RoboMaster TT drones](erngusmik-python-tello.md): Known problems and fixes from the issue threads of ErnGusMik/python-tello.

## Teaching material

- [SRM_S1_NEW: Python campus contest framework for the RoboMaster S1 (SRM, 2021)](srm-vision-srm-s1-new.md): Python 3.8 template for a 2021 campus contest with RoboMaster S1 robots: control, UI, recording and timing tools, with vision code left for students to write.
