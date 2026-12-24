<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# Artemis (University of Alberta)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 15 links · Canada

## Electrical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Handheld armor plate firmware for auto-aim testing](https://github.com/uarm-artemis-official/RMArmor_Plate_Handheld) `EN` | code | STM32CubeIDE project for an STM32F103C8T6 minimum system board that drives two RGB LED outputs by PWM, with a switch input, to make a handheld target plate for tuning auto-aim. | Artemis (University of Alberta) · 2023 |  |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [Proteus: shared Type C board firmware for UARM Artemis robots](https://github.com/uarm-artemis-official/Proteus) `EN` | code | STM32F407 code base with FreeRTOS tasks for chassis, gimbal, shooter, IMU and board-to-board CAN. Has base, lib, robots and tests folders plus CMake and Docker files. README covers 2023-2024 and lists heat control and referee UI as unfinished. | Artemis (University of Alberta) · 2024 | [Code tour](../../notes/code-tours/uarm-artemis-official-proteus.md) · [System design](https://github.com/uarm-artemis-official/Proteus/blob/HEAD/docs/SYSTEM_DESIGN.md) · [Testing strategy](https://github.com/uarm-artemis-official/Proteus/blob/HEAD/docs/TESTING_STRATEGY.md) · [Telemetry board firmware](https://github.com/uarm-artemis-official/Onboard-Telemetry) |
| [University of Alberta onboard telemetry firmware for STM32F427](https://github.com/uarm-artemis-official/Onboard-Telemetry) `EN` | code | C firmware project for a data collector carried on the team's robots, with a CubeMX .ioc file and CMake build for the STM32F427. The README is one line, with no setup steps or data format. Last pushed July 2025. | Artemis (University of Alberta) |  |
| [University of Alberta rail sentry firmware (STM32F427, FreeRTOS)](https://github.com/Adan-Wang/UARM-Sentry) `EN` | code | Test-version C code for a rail-running sentry. FreeRTOS tasks drive M2006 rail motors, a gimbal that takes pitch/yaw and fire commands from a mini PC over UART6, and the shooter. No vision code; README says the robot is unfinished. | Artemis (University of Alberta) |  |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [University of Alberta 2017 power rune digit recognition](https://github.com/UofA-Robomasters/rm_vision_buff_activation_light) `EN` | code | Python code for the 2017 number-based rune. Finds digit panels by contours and reads digits with a CNN, with folders for handwritten digits, LED displays and prompt lights. The rune has since changed, so mainly of historical use. | Artemis (University of Alberta) · 2017 · Apache-2.0 | [Earlier version (Jupyter notebooks)](https://github.com/UofA-Robomasters/rm_vision_buff_activation) |

## Strategy and gameplay

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Damage simulation for fire rate and projectile speed (2017)](https://github.com/UofA-Robomasters/scripts) `EN` | code | Python script that simulates damage dealt over 100 seconds for different fire rates and projectile speeds. Set HEAT_LIMIT and COOL_SPEED for your robot, then run it. Written in 2017, so check it against current rules. | Artemis (University of Alberta) | [Simulation script](https://github.com/UofA-Robomasters/scripts/blob/master/best_combination/best_combination.py) |

## Team administration

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [Artemis embedded onboarding projects for new members](https://github.com/uarm-artemis-official/Embedded-Onboarding) `EN` | course | Two self-paced STM32 projects for new members. Project 1 covers CubeMX, CAN, GPIO, HAL and flashing; project 2 covers FreeRTOS tasks, queues and SDIO. Adds C++ study questions and GM6020 and dev board manuals. README marks both write-ups as unfinished. | Artemis (University of Alberta) · 2026 | [Software onboarding](https://github.com/uarm-artemis-official/Software-Onboarding) · [Embedded project 2](https://github.com/uarm-artemis-official/Embedded-Onboarding/blob/HEAD/EMBEDDED_ONBOARDING_2.md) |
| [University of Alberta software onboarding: YOLO, OpenCV in C++, ROS2](https://github.com/uarm-artemis-official/Software-Onboarding) `EN` | course | Three small projects for new members: YOLO object detection with a supplied dataset, thresholding and contours with OpenCV in C++, and ROS2 and navigation basics. Assumes some programming but little C++. Only project 1 has its own folder in the repo. | Artemis (University of Alberta) | [Project 1: YOLO detection](https://github.com/uarm-artemis-official/Software-Onboarding/tree/main/Software-Onboarding-1) · [Project 2: OpenCV in C++](https://github.com/uarm-artemis-official/Software-Onboarding/tree/main/Software-Onboarding-2) · [Project 3: ROS2 and navigation](https://github.com/uarm-artemis-official/Software-Onboarding/tree/main/Software-Onboarding-3) |
| [University of Alberta packing list for onboard computers and cameras, 2017](https://github.com/UofA-Robomasters/check_lists/blob/master/hardware_check_list_before_departure.md) `EN` | template | Short pre-departure list with quantities: three DJI Manifold computers with power supplies, cables, screws and stands, four Intel 7260 Wi-Fi cards, antennas and five USB cameras. Covers only the computing kit. Dated July 2017. | Artemis (University of Alberta) · Apache-2.0 |  |

## Learning paths

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [University of Alberta starter tutorials: computer vision and PID](https://github.com/UofA-Robomasters/Starter-Code) `EN` | course | New-member tutorials from 2017, mostly Jupyter notebooks: computer vision for the software team and PID control for the electrical team. Code is adapted from Udacity courses. | Artemis (University of Alberta) | [Starter-Kit environment package](https://github.com/UofA-Robomasters/Starter-Kit.git) |

## Teams

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Alberta Advanced Robotics Club (University of Alberta, founded as RoboMaster)](https://www.uofaarc.ca/) `EN` | website | Site of the University of Alberta club in Edmonton, founded as RoboMaster in 2017 and renamed in 2026 over political tensions and to broaden its mission. Short text on history, mission and goals, with contact details; it competes yearly at ARC. | Artemis (University of Alberta) · 2026 | [Robots](https://www.uofaarc.ca/robots-1) · [GitHub](https://github.com/uarm-artemis-official) · [YouTube channel](https://www.youtube.com/@-robomstr6753) · [Project page](https://www.instagram.com/uofa_robomaster/) · [Project page 2](https://www.linkedin.com/company/uofaarc) |
| [University of Alberta news: RoboMaster team is tenth at the 2019 AI Challenge in Montreal](https://ualberta.ca/en/engineering/about/news/2019/august/driven-to-perform-engineering-team-hits-top-10-in-robotics-competition.html) `EN` | article | August 2019 profile of a team then three years old that designs, machines and programs seven robots a year. Reports a tenth place at the AI competition in Montreal and an earlier trip to the finals in Shenzhen. | Artemis (University of Alberta) · 2019 |  |
| [University of Alberta RoboMaster 2017-2018 code archive](https://github.com/UofA-Robomasters) `EN` | code | Early code from the Alberta team: 2017 power rune digit recognition with a CNN, a Kalman filter, gimbal control, a Python starter kit, and a hardware packing list for traveling to the competition. Mostly of historical use. | Artemis (University of Alberta) · 2018 | [2017 power rune vision](https://github.com/UofA-Robomasters/rm_vision_buff_activation) · [Pre-departure hardware checklist](https://github.com/UofA-Robomasters/check_lists) · [Starter kit](https://github.com/UofA-Robomasters/Starter-Kit) |
| [University of Alberta RoboMaster website source (2022)](https://github.com/FrankQixin/UARM) `EN` | code | JavaScript source for a University of Alberta RoboMaster website, last updated in August 2022. No README, license or link to a live site. | Artemis (University of Alberta) |  |

## Community

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Alberta Advanced Robotics Club (UARM Artemis) GitHub organization](https://github.com/uarm-artemis-official) `EN` | code | Proteus is the shared C firmware frame for type C boards, started for the 2023-24 season. Also has embedded and software onboarding projects, onboard telemetry code and a handheld armor plate project. | Artemis (University of Alberta) | [Code tour: Proteus](../../notes/code-tours/uarm-artemis-official-proteus.md) · [Proteus firmware frame](https://github.com/uarm-artemis-official/Proteus) · [Embedded-Onboarding](https://github.com/uarm-artemis-official/Embedded-Onboarding) · [Software-Onboarding](https://github.com/uarm-artemis-official/Software-Onboarding) · [Onboard-Telemetry](https://github.com/uarm-artemis-official/Onboard-Telemetry) · [Handheld armor plate](https://github.com/uarm-artemis-official/RMArmor_Plate_Handheld) · [Earlier 2017-2019 organization](https://github.com/UofA-Robomasters) |
