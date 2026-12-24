<!-- Built by tools/build.py from data/. Edit the data, not this page. -->
# Beijing Forestry University

[Home](../../README.md) › [Teams](../README.md) › [Directory](../directory.md) · 5 links · China

## Mechanical

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [RM2022 all-electric engineer robot overview (Beijing Forestry University)](https://bbs.robomaster.com/article/9168) | video | Engineer robot with no pneumatics, driven by eleven 3508 motors and one servo. Its lift trades reach for extra height, and ore is held by a water-cooled centrifugal suction fan. Photos and a video only, no CAD. | Beijing Forestry University · 2022 | [Bilibili video](https://www.bilibili.com/video/BV1QV4y1u7Y8/?spm_id_from=333.999.0.0&vd_source=887acdef0f32cee9729647ed33eac99f) |

## Vision and auto-aim

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [EX_MiracleVision: Beijing Forestry University 2027 vision system](https://github.com/prototype956/rm_vision_2027) | code | C++20 vision code, mid-redesign. Runs Shenzhen University's 0526 YOLO armor model on OpenVINO or TensorRT, with MindVision camera and calibration tools, rule-based fire control and Foxglove debug output. Weights are not in the repo. | Beijing Forestry University · 2027 · Apache-2.0 | [Repo notes](../../notes/repos/prototype956-rm-vision-2027.md) |
| [EX_MiracleVision: BJFU 2026 vision system](https://github.com/prototype956/EX_MiracleVision) | code | C++ vision code with modules for armor, power rune (buff), angle solving, prediction, filtering, cameras and Foxglove output. README is one line; the docs folder has four notes on a deadlock fix, Foxglove parameters and gimbal yaw. | Beijing Forestry University · 2026 · Apache-2.0 | [Docs folder](https://github.com/prototype956/EX_MiracleVision/tree/main/docs) · [Reprojection quick test guide](https://github.com/prototype956/EX_MiracleVision/blob/main/QUICK_TEST_REPROJECTION.md) |

## Autonomy and simulation

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [RM Vision RL: reinforcement learning for armor plate choice and fire timing](https://github.com/prototype956/rm_vision_rl) | code | Gym environments with static and spinning targets, plus MaskablePPO training that picks the plate and when to fire. Reuses the PnP, prediction, ballistics and TinyMPC code of rm_vision_2027. No model export or real-robot inference yet. | Beijing Forestry University · 2027 | [Repo notes](../../notes/repos/prototype956-rm-vision-rl.md) · [GitHub](https://github.com/prototype956/rm_vision_2027) |

## Videos

| Resource | Type | What you get | Team · season · license | More |
|---|---|---|---|---|
| [Beijing Forestry University 2025 vision training: OpenCV to YOLO deployment](https://www.bilibili.com/video/BV12a6FYpE1w) | course | Eight recorded sessions: C++ review, Ubuntu and OpenCV setup, image processing, OpenCV, neural networks, YOLO architecture and deployment (90 min), hardware notes, and ROS control with TensorFlow setup. The YOLO talk has a gap. | Beijing Forestry University · 2025 | [Introduction to neural networks](https://www.bilibili.com/video/BV1eaBtYuESL) · [Introduction to OpenCV](https://www.bilibili.com/video/BV1JTU6Y3EPx) · [Image processing basics](https://www.bilibili.com/video/BV1gRmzYxEqz) |
