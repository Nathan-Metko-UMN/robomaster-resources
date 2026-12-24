# DJI RoboMaster 2020 Self-Assembly Robot Type A: Firmware Developer Manual V1.0

<!-- source: https://bbs.robomaster.com/wiki/20204847/811010 -->
<!-- section: embedded/robot-code -->
<!-- about: DJI's 2019 developer manual for its 2020 self-assembly robot firmware: code layout, control modes, and how to add devices and behaviors. -->

DJI RoboMaster's developer manual (V1.0, December 2019) for the STM32F4 and FreeRTOS firmware of its 2020 self-assembly robot. It covers code layout, features and how to add devices and modes. It is old: referee parsing targets the 2019 system, so check it against current protocol.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/7935be207d724e5cb60cf1f3af26135a1758958261376/RoboMaster%20%E7%AB%9E%E8%B5%9B%E6%9C%BA%E5%99%A8%E4%BA%BA%202020%E8%87%AA%E7%BB%84%E8%A3%85%E7%89%88%20A%E5%9E%8B-%E5%BC%80%E5%8F%91%E6%96%87%E6%A1%A3.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811010) · 16 pages · DJI RoboMaster (official) · 2020

## Key points

- Toolchain versions listed: MDK-ARM V5 with STM32F4xx_DFP 2.13.0, STM32CubeMX 5.2.1, STM32Cube FW_F4 V1.21.1, FreeRTOS 10.0.1 and CMSIS-RTOS 1.02.
- Code is split into application (tasks and interrupts), bsp (hardware wrappers) and components (attitude algorithms, PID, device drivers, CRC and FIFO). Porting to the standard peripheral library means rewriting the bsp layer.
- Global variables live in the application layer and are shared through pointer getters instead of extern. For example, a task calls get_remote_control_point() to get a const pointer to the remote control data.
- Gimbal and chassis code each have two layers: a behavior layer that sets targets and a control layer that reaches them. The shared loop is set mode, handle mode change, update feedback, set control, compute, then send over CAN.
- The gimbal has 3 control modes (gyro angle, motor encoder angle, raw CAN) and 6 behaviors: no force, init, calibration, absolute angle, relative angle and motionless. Targets must be reset when switching between gyro and encoder.
- The mecanum chassis has 4 control modes: follow gimbal yaw, follow chassis yaw, rotation speed without angle following, and raw CAN current. Chassis power control is included. Positive vx is forward and positive vy is left.
- To add a gimbal or chassis behavior: add an enum name, write its control function, add the selection logic and map it to a control mode, then call the function in the behavior's control_set function.
- Offline detection compares each device's last data timestamp with system time. A new device needs an errorList entry, offline time, online time and priority values, and a detect_hook call whenever its data arrives.
- Calibration covers gyro zero drift, gimbal center and quick chassis motor ID setup. A new calibration struct is stored in flash and its size must be a multiple of 4 bytes.
- Other features: attitude fusion with BMI088 and IST8310 drivers, battery voltage sampling with a rough charge estimate, 4 spare PWM servo outputs, bottom ammo feed shooting control, and an SSD1306 OLED that refreshes at 10 Hz and shows errors.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | Software block diagram and folder layout |
| 4 | Toolchain versions and coding conventions |
| 5-6 | Feature list |
| 6 | How global variables are shared |
| 6-8 | Calibration and offline detection; adding a device to offline detection |
| 8-9 | Adding a device to calibration |
| 9-11 | Two-layer framework for gimbal, chassis and shooter |
| 11-12 | Adding a gimbal behavior |
| 12-14 | Adding a chassis behavior |
| 14 | OLED task |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
