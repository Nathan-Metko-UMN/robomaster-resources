<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# RoboMaster S1 and EP: code tours

[Home](../../README.md) › [Code tours](README.md)

## Projects

- [Cambridge RoboMaster: ROS 2 camera, UI and emergency stop for an S1 fleet (Prorok Lab)](proroklab-cambridge-robomaster.md): ROS 2 camera nodes, OLED status panel, fleet emergency stop, network scripts and assembly guides for RoboMaster S1 bases with a Jetson Orin or Raspberry Pi.
- [Hanppie: open-source control app and Python library for DJI RoboMaster S1/EP robots](elonzh-hanppie.md): Kotlin app and Python library that control DJI RoboMaster S1/EP robots over Wi-Fi without the official app, with video, telemetry and on-robot Python programs.
- [robomaster_can_controller: Fraunhofer's C++/Python CAN driver for DJI RoboMaster chassis](iml130-robomaster-can-controller.md): Linux C++ and Python library that drives DJI's stock RoboMaster chassis, LEDs, servos and PWM over CAN and reads back battery, wheel, IMU and position data.
- [robomaster_sim: DJI RoboMaster S1 and EP emulator with a CoppeliaSim plugin](jeguzzi-robomaster-sim.md): C++ emulator of the DJI RoboMaster S1 and EP that lets the official Python SDK control simulated robots in CoppeliaSim or a dummy-physics program.
- [RoboMatrix: voice-commanded task planning and VLA control for RoboMaster EP](robo-matrix-robomatrix.md): ROS2 code for the RoboMaster EP that records gamepad demonstrations, plans spoken tasks with an LLM and runs each step through an external vision-language-action model.
- [TIL-2023: RoboMaster maze robot with vision and speech AI (10000SGDMRT, 2023)](aliencaocao-til-2023.md): Python code that drives a DJI RoboMaster robot through a maze, matches plushies by camera and recognizes speech and speakers; model weights are not included.

## ROS drivers

- [robomaster_ros: ROS 2 driver and URDF models for the DJI RoboMaster EP and S1](jeguzzi-robomaster-ros.md): ROS 2 Python driver for the DJI RoboMaster EP and S1, with topics, actions and URDF models for chassis, gimbal, arm, gripper, camera and sensors; it has no firing command.

## SDK and official docs

- [DJI RoboMaster Python SDK: remote control of EP robots and Tello drones](dji-sdk-robomaster-sdk.md): DJI's Python library for controlling RoboMaster EP robots and Tello EDU drones from a PC, with motion, telemetry, hit events, video and multi-robot groups.
