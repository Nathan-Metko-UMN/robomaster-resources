<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# PRIME (Wuhan University of Technology)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 8 links · China

## Mechanical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [PRIME custom controller for the 2027 heavy robot, with six joint motors](https://www.bilibili.com/video/BV1YWsr6NEaf/) | video | November 2026 video of a custom controller for the team's heavy robot, built with six small Daran joint motors. The uploader says gravity compensation works well and motion is smooth. Showcase only: the page links no CAD or code. | PRIME (Wuhan University of Technology) · 2027 |  |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [RM2026 engineer robot code: STM32H723 firmware and ROS 2 arm control](https://github.com/PP-Algernon/RM_PRIME_Engine_ROS2) `EN` | code | Two repos. ROS 2: MoveIt planning or direct drive with inverse kinematics, plus PD and impedance scripts; simulation is a placeholder. STM32H723: 8-motor arm on HighTorque motors, DJI chassis and gimbal, custom controller input. | PRIME (Wuhan University of Technology) · 2026 | [Repo notes](../../notes/repos/pp-algernon-rm-prime-engine-ros2.md) · [STM32 firmware](https://github.com/PP-Algernon/RM_PRIME_Engine_STM32) |
| [RM2026 infantry firmware in C++ on STM32F407 and FreeRTOS](https://github.com/PP-Algernon/RM_PRIME_f407_Template) | code | CubeMX C base with a C++ layer split into BSP, Component, Device and Tasks. Covers DJI and DM4310 motors, BMI088 IMU, referee data, client UI and supercap link. A fork of the team code with light changes by its author. | PRIME (Wuhan University of Technology) · 2026 | [Repo notes](../../notes/repos/pp-algernon-rm-prime-f407-template.md) · [Original repo](https://github.com/zhouzhoouu/RM_PRIME_f407_Template_HAL) |
| [STM32H723 firmware template for the Damiao MC02 controller board](https://github.com/PP-Algernon/RM_Miao_h723_Template) | template | FreeRTOS and HAL starter project taken from a 2026 engineer robot. Includes DJI, Damiao and HighTorque motor drivers, VT03 and DT7 input, and notes on DMA, MPU and cache setup. Builds with CMake and Ninja. | PRIME (Wuhan University of Technology) · 2026 | [Repo notes](../../notes/repos/pp-algernon-rm-miao-h723-template.md) · [COD H7 template it draws on](https://github.com/GrassFanWang/COD-H7-Template) · [2025 engineer code it draws on](https://gitee.com/omg22212/rtos-engineering-code-edition) |
| [PRIME engineer robot code: arm, chassis and custom controller](https://gitee.com/omg22212/rtos-engineering-code-edition) | code | Arm, chassis and controller code. The arm code builds on a University of Science and Technology Liaoning framework and drives Unitree motors over RS485. Lessons: add a slip ring, drop mecanum wheels, double joint load margin, get a referee system early. | PRIME (Wuhan University of Technology) · 2025 |  |

## Autonomy and simulation

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [PRIME 2026 sentry decision code using behavior trees](https://github.com/Bourne-z04/RM-Decision) | code | Sentry decision making built on BehaviorTree.CPP for ROS 2 Humble and Ubuntu 22.04. Contains a behavior tree package and custom ROS interfaces. Depends on Nav2. The README covers installation only, not the tree logic. | PRIME (Wuhan University of Technology) · 2026 |  |

## Team administration

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [WUT PRIME team training plans for control, mechanical and vision members](https://github.com/nuitar/robomaster-prime-site) | website | MkDocs source with training plans by intake year. The control plan covers C, STM32, PID and Kalman filters, with video links. The vision plan covers Linux, C++, OpenCV, industrial cameras, armor detection and PnP. | PRIME (Wuhan University of Technology) | [Vision group summer course outline (2023 intake)](https://github.com/nuitar/robomaster-prime-site/blob/main/docs/tutorial/23%E7%BA%A7/%E7%AE%97%E6%B3%95/%E5%A4%A7%E7%BA%B2.md) · [Control group training plan (2022 and 2021 intakes)](https://github.com/nuitar/robomaster-prime-site/blob/main/docs/tutorial/22%E7%BA%A7/%E7%94%B5%E6%8E%A7%E7%BB%84.md) |

## Teams

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [PRIME team channel with group leader interviews (Wuhan University of Technology)](https://space.bilibili.com/3546776657201887) | website | Official channel with about 40 videos. A ten-part 2025 series interviews the control, mechanical and algorithm group leaders and veteran members. | PRIME (Wuhan University of Technology) · 2025 | [2025 interview playlist](https://space.bilibili.com/3546776657201887/lists/5490194?type=season) |
