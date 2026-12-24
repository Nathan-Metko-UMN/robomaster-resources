<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# RoboVigor

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 8 links · China

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [CornerStone firmware docs: motors, remote, gyro, PID and referee serial setup](https://github.com/RoboVigor/RV-CornerStone-Docs) | manual | Manual for RoboVigor's CornerStone STM32 firmware. The interface guide shows how to add CAN motors, Snail motors, servos, DBUS remote, gyro, relays, distance sensors, PID and serial protocols. | RoboVigor · 2021 · MIT | [Online docs](https://robovigor.github.io/RV-CornerStone-Docs/) · [Interface guide](https://github.com/RoboVigor/RV-CornerStone-Docs/blob/main/page/guide.md) · [Best practice](https://github.com/RoboVigor/RV-CornerStone-Docs/blob/main/page/best_practice.md) · [Development standard](https://github.com/RoboVigor/RV-CornerStone-Docs/blob/main/page/development_specification.md) |
| [RV-CornerStone 2019: shared firmware for all RoboVigor robots](https://github.com/RoboVigor/RV-CornerStone-2019) | code | C firmware on FreeRTOS used across the team's 2019 robots. One code base with config files for parameters and a separate user folder to adapt it to each robot type. Includes driver, library, document and MDK project folders. | RoboVigor · 2019 · MIT |  |
| [RoboVigor omni-wheel infantry debug firmware (2026)](https://github.com/RoboVigor/Infantry_26) | code | C firmware (Keil MDK project) the team calls a temporary library for debugging omni wheels. Split into core, device, driver, library and user folders. README is one line. An earlier repo (November 2024) is linked. | RoboVigor · 2026 | [Earlier version (RV-CornerStone-Infantry)](https://github.com/RoboVigor/RV-CornerStone-Infantry) |
| [RM2021 engineer robot packages for ROS and MoveIt](https://github.com/RoboVigor/gold-miner-robot) `EN` | code | Three packages for a 2021 engineer robot: robot description, driver and MoveIt configuration. Mostly Python. The README is one line, so there are no setup steps. | RoboVigor · 2021 · MIT |  |
| [RoboVigor CornerStone infantry firmware, probably for a swerve chassis](https://github.com/RoboVigor/RV-CornerStone-Steering-Wheel) | code | C firmware with a Keil MDK project. Robot code is in user/infantry, on top of core, device, driver and library folders. The repo name (Steering-Wheel) suggests a swerve chassis. No README; last push April 2025. | RoboVigor |  |
| [RV-Node-Bridge: STM32 to ROS communication library](https://github.com/RoboVigor/RV-Node-Bridge) `EN` | code | Protocol library linking an STM32 to a ROS computer. The ROS package has Python scripts, message and service definitions, launch files and tests. Last updated in May 2021, with almost no README. | RoboVigor · MIT |  |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [RoboVigor Python auto-aim library (RV-AutoAim)](https://github.com/RoboVigor/RV-AutoAim) | code | Python 3.7 library on OpenCV 3.4.2 and PyTorch with a predictor and contour drawing helpers. Includes weights, lamp and pair train/test CSVs, tests and a dataset download script. Daheng cameras work through gxipy. Last push 2021. | RoboVigor · MIT | [Repo notes](../../notes/repos/robovigor-rv-autoaim.md) · [Image dataset repo](https://github.com/RoboVigor/RV-AutoAim-Data) · [Dataset releases](https://github.com/RoboVigor/RV-AutoAim-Data/releases) |

## Autonomy and simulation

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [RoboVigor 2027 RMUL 3V3 autonomous sentry main repo](https://github.com/no-more-human/robovigor-2027-sentry) | code | ROS 2 Humble stack on two Jetson Orin Nanos: auto-aim on one; Point-LIO, Theta* + MPPI and py_trees decisions on the other. Uses Mid-360S and Odin1 Lite sensors. Has Docker, a Gazebo field and a mock referee panel. | RoboVigor · 2027 | [Repo notes](../../notes/repos/no-more-human-robovigor-2027-sentry.md) · [rm_aim_sim (external 3D auto-aim simulator it...](https://github.com/ForgetWW520/rm_aim_sim) |
