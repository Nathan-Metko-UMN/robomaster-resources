# RM2022 engineer robot code and design write-up, Storm team (season 2022)

<!-- source: https://github.com/zh-LuoXuan/RM2022-EngineerRobot -->
<!-- section: embedded/engineer-control -->
<!-- about: STM32F405 two-board code and design notes for Storm's 2022 engineer robot with swerve chassis, 240 to 1000 mm lift and pneumatic ore gripper; no CAD files listed. -->

STM32F405 code for the main and secondary boards of a RoboMaster 2022 engineer with a swerve chassis and pneumatic ore gripper, by team Storm of North China Institute of Science and Technology. The README also covers design, version history and ten solved bugs. Both boards reached a version marked final in June 2022.

[Repository](https://github.com/zh-LuoXuan/RM2022-EngineerRobot) · C · Storm (University of Emergency Management) · 2022 · license: not stated · last change 2025-03-02

## What you need

- Main controller board with STM32F405, plus a secondary control board
- MPU9250 IMU for gimbal feedback
- Four 6020 motors for swerve steering
- 3508 motor(s) without absolute position feedback, used on the secondary board's mechanisms
- Air cylinders and valves for second lift stage, gripper reach, gripping and ore push-out; the ore storage bin is also pneumatic
- Diffuse-reflection infrared sensors for mid-air ore catching
- Microswitches for homing the lift and gripper flip motors
- Video link module on the gimbal

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/zh-LuoXuan/RM2022-EngineerRobot/blob/main/README.md) | Chinese write-up: mechanics, boards, sensors, version history of both boards, table of ten bugs with causes and fixes |
| [`Code/`](https://github.com/zh-LuoXuan/RM2022-EngineerRobot/tree/main/Code) | Robot source code, mainly C; the README links here for the implementation |
| [`README/`](https://github.com/zh-LuoXuan/RM2022-EngineerRobot/tree/main/README) | Folder next to the write-up; contents not listed, probably the README pictures |

## Good to know

- No build, flash or wiring instructions in the README text, and no toolchain or library versions. The contents of Code/ were not listed, so check there for a project file first.
- No CAD files are listed. The mechanical design is described only in text and pictures, and the board function tables and wiring topology are pictures too.
- The lift moves the gripper between 240 mm and 1000 mm. Stage one is chain driven for steady motion; stage two uses air cylinders for speed, which lets it catch ore in mid-air with sensor triggering.
- The team chose swerve over mecanum wheels for a lower center of gravity, more agile steering and better heading control in collisions. The cost is one extra 6020 motor per wheel and more tuning time.
- Gimbal control is a position and speed double-loop PID using MPU9250 and motor encoder feedback. The chassis uses inverse kinematics, then single- or double-loop PID.
- Lift and gripper flip motors lose their zero at power-off, so they home on microswitches. A startup homing failure was traced to the two boards powering up in varying order and fixed in secondary board V1.5.
- Badly set software delays let air cylinder and motor motions overlap, which damaged the robot. Recheck this timing before running the code on different mechanics.
- Undersized valve fittings and hoses made the frame rise too slowly and drop too fast; larger ones fixed it. Valve states at power-up were fixed by rewiring to pull the default signal low.
- No license is stated, so ask the authors about reuse. Final versions are main board V2.1 (2022-06-20) and secondary board V1.8 (2022-06-24), the latter with stable mid-air catching.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
