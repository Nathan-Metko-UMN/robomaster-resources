<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# Keio Robotics Association (Keio University)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 13 links · Japan

## Electrical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [KiCad plugin that places stitching vias automatically](https://github.com/KeioRoboticsAssociation/Via_Ute_Ojisan) | tool | Python plugin for the KiCad PCB editor that fills areas with vias at a set spacing. Install by cloning into the plugin folder. Skips overlapping zones unless an option is ticked, and tight spots still need manual vias. README in Japanese. | Keio Robotics Association (Keio University) |  |
| [ROS 2 to STM32 bridge using MAVLink over UDP](https://github.com/KeioRoboticsAssociation/mavlink_udp_ros2) `EN` | code | ROS 2 Jazzy package that talks to STM32 boards over WiFi or Ethernet with MAVLink, in server or client mode. Has messages and services for RoboMaster motors, DC motors, servos and encoders. | Keio Robotics Association (Keio University) |  |
| [rogilinkFlex: typed UART and CAN messaging library for STM32F446 (mbed)](https://github.com/KeioRoboticsAssociation/rogilinkFlex-f446) | code | C++ publisher/subscriber templates that send typed data over UART or CAN, between MCUs or between an MCU and ROS 2. PlatformIO and mbed OS project, marked as in development. Japanese README with examples. Not RoboMaster-specific. | Keio Robotics Association (Keio University) | [ESP32 version (untested per README)](https://github.com/KeioRoboticsAssociation/rogilinkFlex-esp32) |
| [STM32H753 Ethernet UDP project with lwIP HardFault fix](https://github.com/KeioRoboticsAssociation/H753_UDP_checked) | code | STM32CubeMX and CMake project for UDP over Ethernet on the STM32H753. Includes a HardFault fix in lwIP ip4.c that copies IP addresses byte by byte; the Japanese README says it is already applied. Not RoboMaster-specific. | Keio Robotics Association (Keio University) |  |
| [USB gamepad to CAN bridge on a Nucleo F446RE](https://github.com/KeioRoboticsAssociation/gamepad-receiver-f446) | code | STM32 firmware that reads a USB HID gamepad and sends sticks and buttons over CAN at 500 kbps, ID 0x334. Lists pins, frame layout and tested gamepads, with an mbed example. General robotics, not RoboMaster-specific. README in Japanese. | Keio Robotics Association (Keio University) | [Firmware releases](https://github.com/KeioRoboticsAssociation/gamepad-receiver-f446/releases) · [mbed receiver example](https://github.com/KeioRoboticsAssociation/gamepad-receiver-f446/tree/master/example) |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [STM32F446 multi-motor controller over MAVLink](https://github.com/KeioRoboticsAssociation/MAVLink_f446re) `EN` | code | STM32F446RE firmware that runs servos, DC motors and RoboMaster motors from MAVLink messages over USART2 at 115200 baud. Accepts RC_CHANNELS_OVERRIDE, MANUAL_CONTROL and parameter messages, stores parameters in flash and reports motor status. | Keio Robotics Association (Keio University) | [MAVLink GUI tester (ROS 2 Jazzy, Qt5)](https://github.com/KeioRoboticsAssociation/MAVLink_gui_ros2) |
| [isid: ROS 2 Python package for independently steered and driven wheels](https://github.com/KeioRoboticsAssociation/isid) | code | Small Python package for a chassis whose wheels steer and drive independently (swerve type), with launch and parameter files. The README only links an IEEE paper, so expect to read the code. Not RoboMaster-specific. | Keio Robotics Association (Keio University) · Apache-2.0 | [Source folder](https://github.com/KeioRoboticsAssociation/isid/tree/master/isid) · [IEEE paper cited in README](https://ieeexplore.ieee.org/document/9632085) |
| [Mbed template for omni-wheel robots with odometry and position control](https://github.com/KeioRoboticsAssociation/RogiStandard-mbed) | code | PlatformIO and Mbed C++ template: wheel inverse kinematics, anti-windup PID, encoder and IMU odometry, position control. Drives DC motors by PWM. Action-sequence code is untested; readme notes were written by Gemini. Not for RoboMaster. | Keio Robotics Association (Keio University) | [Earlier drive library (encoders, DC motors, BNO055...](https://github.com/KeioRoboticsAssociation/RogiStandard-Driving) · [F3RC 2025 automatic robot code it is based on](https://github.com/KeioRoboticsAssociation/F3RC-2025-GroupA-R2) |
| [ROS 2 node for Dynamixel servos on TTL and RS485 buses](https://github.com/KeioRoboticsAssociation/dynamixel_controller) | code | C++ node for ROS 2 Humble built on DynamixelSDK. Sends ping, read, write, sync read and sync write commands over ROS topics. A YAML file assigns motor IDs to TTL or RS485. Sample Python client in the readme. Not written for RoboMaster. | Keio Robotics Association (Keio University) · Apache-2.0 |  |
| [ROS 2 wheel kinematics for omni and steered chassis from Keio Robotics](https://github.com/KeioRoboticsAssociation/wheelctrl_ros) | code | C++ ROS 2 package that converts /cmd_vel to wheel commands and publishes /odom for 3- and 4-wheel omni and independently steered bases set in YAML. No mecanum yet. Needs the club's RogiLink. Japanese README. Not a RoboMaster project. | Keio Robotics Association (Keio University) · GPL-3.0 |  |
| [SICK DT35 laser distance sensor driver for STM32 Nucleo F446RE](https://github.com/KeioRoboticsAssociation/DT35) | code | Mbed C++ class and PlatformIO project that read the 0-10 V output of a DT35-B15851 (50 mm to 12 m) through the ADC. Japanese README gives wiring, voltage divider values and troubleshooting. General robotics code, not RoboMaster-specific. | Keio Robotics Association (Keio University) |  |

## Autonomy and simulation

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Rogi Nav: ROS 2 navigation stack documentation from Keio's robotics club](https://keioroboticsassociation.github.io/rogi_nav_documentation/) | wiki | Japanese docs for a ROS 2 Jazzy navigation stack built for robot contests, not RoboMaster. Covers SICK LiDAR scan merging, emcl2 and RANSAC line localization, wheel odometry, pure pursuit, behavior trees and Gazebo simulation. | Keio Robotics Association (Keio University) | [Documentation source](https://github.com/KeioRoboticsAssociation/rogi_nav_documentation) |

## Learning paths

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Keio Robotics Association mechanical design lectures (Japanese)](https://github.com/KeioRoboticsAssociation/mech_intro) | course | Student club lecture notes from the 2022 school year on SolidWorks, actuators, drive mechanisms and machining. Design exercises include a rack-and-pinion lift and a simple link arm. Lecture 2 is marked unfinished and the lecture 7 file is missing. | Keio Robotics Association (Keio University) |  |
