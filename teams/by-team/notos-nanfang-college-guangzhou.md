<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# NOTOS (Nanfang College Guangzhou)

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 7 links · China

## Rules and official documents

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Nanfeng RMUL 2026 full-robot review: lap times and hit rates](https://bbs.robomaster.com/wiki/29706809) | wiki | Filled-in review with reported lap times and hit rates on spinning small armor at 3 m: infantry 15.84 s and 68%, hero 13.48 s and 65%, sentry 13.92 s and 22%. Infantry, hero and engineer carry no onboard computer. | NOTOS (Nanfang College Guangzhou) · 2026 · CC BY-NC-ND 4.0 | [Infantry results](https://bbs.robomaster.com/wiki/29706809/1338703) · [Hero results](https://bbs.robomaster.com/wiki/29706809/1338702) · [Sentry results](https://bbs.robomaster.com/wiki/29706809/1338701) · [Engineer function page](https://bbs.robomaster.com/wiki/29706809/1338714) |

## Embedded and control

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Engineer arm firmware and bug notes from the 2026 Engineer Challenge](https://bbs.robomaster.com/article/1882732) | code | Code from the robot that took a level-2 ore in 1:20 at the South China stop. Explains six problems, such as Damiao motors that fail to enable or lose turn count at power-off, and CAN overload with six or more motors (cut 1 kHz to 500 Hz). | NOTOS (Nanfang College Guangzhou) · 2026 | [Robot code (rar, 74 MB)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/1e53102ea93c472fb1a3dc93b6042c371774024336544/2026%E5%B7%A5%E7%A8%8B%E6%8C%91%E6%88%98%E8%B5%9B.rar) · [RAR (Chinese)](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/1e53102ea93c472fb1a3dc93b6042c371774024336544/2026工程挑战赛.rar) |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [NOTOS 2024 auto-aim code with light-bar armor detection](https://github.com/notos-robomaster/NOTOS_RM_AutoAim) `EN` | code | C++ and OpenCV auto-aim: light-bar matching, SVM number classifier, angle solver, Kalman filter and camera calibration. Has MindVision and Hikvision camera folders, a documented STM32 serial protocol and a self-start script. | NOTOS (Nanfang College Guangzhou) · 2024 · MIT | [Simplified Chinese README](https://github.com/notos-robomaster/NOTOS_RM_AutoAim/blob/main/README/README.zh-cn.md) · [GitHub](https://github.com/lizuju/notos-rm-autoaim) |
| [Notos 2026 auto-aim code with YOLO detection, tracking and aim planning](https://github.com/notos-robomaster/2026_notos_vision_auto_aimer) | code | C++ auto-aim project with source files for YOLO detection, armor classification, pose solving, target tracking, aim planning and firing. Ships two ONNX models. The README is one line, with no setup or hardware notes. | NOTOS (Nanfang College Guangzhou) · 2026 | [Auto-aim source folder](https://github.com/notos-robomaster/2026_notos_vision_auto_aimer/tree/main/tasks/auto_aim) · [ONNX models folder](https://github.com/notos-robomaster/2026_notos_vision_auto_aimer/tree/main/assets) |

## Teams

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [NOTOS team GitHub organization: auto-aim code and tech blog](https://github.com/notos-robomaster) | website | Team hub linking its 2026 auto-aim code, its full 2024 vision code (armor detection, angle solving, calibration, filtering, serial link, watchdog) and a blog with setup and troubleshooting notes. | NOTOS (Nanfang College Guangzhou) | [2026 auto-aim code](https://github.com/notos-robomaster/2026_notos_vision_auto_aimer) · [2024 auto-aim code](https://github.com/notos-robomaster/NOTOS_RM_AutoAim) · [Team blog](https://notos-robomaster.github.io) · [Bilibili channel](https://space.bilibili.com/1129036891) · [Organization profile repo](https://github.com/notos-robomaster/.github) |

## Software tools

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| ⭐ [ros2-web-desktop: use remote RViz2 and rqt in a browser](https://bbs.robomaster.com/article/1884006) | tool | Shows native RViz2, rqt and rqt_graph from a remote Ubuntu ROS 2 machine through noVNC over an SSH tunnel. The laptop (Mac, Windows or Linux) needs only a browser and SSH: no X11 forwarding, local ROS install or VNC client. | NOTOS (Nanfang College Guangzhou) · 2026 | [GitHub: ros2-web-desktop](https://github.com/lizuju/ros2-web-desktop) |

## Community

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [NOTOS team blog: match-day checklist, fault finding and PID tuning](https://notos-robomaster.github.io/) | website | Two practical posts from 2024. One traces dead motors, lost power and CAN faults by symptom, with a spares list and gimbal PID steps. The other covers pre-match vision checks and tuning auto-aim offsets, bullet speed and the Kalman filter. | NOTOS (Nanfang College Guangzhou) · 2024 | [Fault finding, spares list and PID tuning (Chinese)](https://notos-robomaster.github.io/jekyll/update/2024/04/14/competition-matters.html) · [Auto-aim tuning and pre-match checks (Chinese)](https://notos-robomaster.github.io/jekyll/update/2024/03/26/joint-parameter-tuning-guide.html) · [Blog source on GitHub](https://github.com/notos-robomaster/notos-robomaster.github.io) |
