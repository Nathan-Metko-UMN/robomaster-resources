<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# UT IEEE RAS (University of Texas at Austin)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 6 links · USA

## Electrical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [UT RAS KiCad symbol and footprint library with RoboMaster parts](https://github.com/ut-ras/KiCad_Library) `EN` | electronics | KiCad symbols, footprints and 3D models for the team's PCBs, with separate RoboMaster symbol files for ICs, connectors and vision. Added to board projects as a git submodule; the readme covers setup and contribution rules. | UT IEEE RAS (University of Texas at Austin) |  |
| [UT RAS RoboMaster chassis power and CAN board (KiCad)](https://github.com/ut-ras/rm_electrical-chassis) `EN` | electronics | KiCad schematics, PCB, gerbers, BOM folder and STEP model. Routes power and CAN to the wheel motors, and has a buck converter making 19 V for the vision computer, sent up through the slip ring. Includes a watchdog sheet. | UT IEEE RAS (University of Texas at Austin) |  |
| [UT Austin supercapacitor manager: KiCad boards and SPICE simulations](https://github.com/ut-ras/rm_electrical-supercap) `EN` | electronics | KiCad schematics for input buck, two boost stages, ideal diode, current sense and discharge, with Rev 1 and modular Rev 1B board folders. Adds LTspice sims and LTC7804, TPS4306x and MC34063 design files. README has only a title. | UT IEEE RAS (University of Texas at Austin) | [Rev 1B boards](https://github.com/ut-ras/rm_electrical-supercap/tree/main/Rev%201B%20Boards) · [Rev 1 boards](https://github.com/ut-ras/rm_electrical-supercap/tree/main/Rev%201%20Boards) · [Converter design calculations](https://github.com/ut-ras/rm_electrical-supercap/tree/main/Design) · [SPICE simulations](https://github.com/ut-ras/rm_electrical-supercap/tree/main/SPICE_sims) · [Top-level schematic](https://github.com/ut-ras/rm_electrical-supercap/blob/main/SupercapManager.kicad_sch) |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Classical OpenCV armor light-bar matching script from UT Austin RAS](https://github.com/ut-ras/robomaster_cv_py) `EN` | code | Python script, with a C++ file beside it, that masks red or blue in HSV, fits rotated boxes and pairs bars by size, height and angle to mark the center between them. Its test video is not in the repo. No classifier, pose or tracking. | UT IEEE RAS (University of Texas at Austin) |  |

## Autonomy and simulation

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [UT Austin RAS rover: ROS 2 mapping with RealSense D435IF and RTAB-Map](https://github.com/ut-ras/rosbot) `EN` | code | Not a RoboMaster robot. ROS 2 Humble RTAB-Map launch files for RGB-D or infrared stereo, with IMU filtering. Includes a long guide to running the camera on Windows through WSL 2. LiDAR and wheel odometry are still on the roadmap. | UT IEEE RAS (University of Texas at Austin) · GPL-3.0 | [D435IF on ROS 2 Humble and WSL 2 guide](https://github.com/ut-ras/rosbot/blob/main/docs/d435if_wsl_ros2_setup.md) · [ROS 2 packages](https://github.com/ut-ras/rosbot/tree/main/src) |

## Team administration

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Robotathon ESP32 starter code and build guide for a student robot contest (UT Austin)](https://github.com/ut-ras/RobotathonESP32) `EN` | template | ESP32 template with Arduino core and BluePad32 for a student robot contest. The docs site has rules, staged checkpoints, and guides to Git, line and color sensors, actuators, drive systems, Onshape and SolidWorks. Not RoboMaster. | UT IEEE RAS (University of Texas at Austin) | [Documentation site](https://ut-ras.github.io/RobotathonESP32/) |
