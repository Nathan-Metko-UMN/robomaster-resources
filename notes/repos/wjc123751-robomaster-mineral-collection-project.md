# Mineral Collection Project: ore exchange vision for engineer robots (team unknown, 2024)

<!-- source: https://github.com/wjc123751/RoboMaster-Mineral-Collection-Project -->
<!-- section: vision/engineer-vision -->
<!-- about: 6D pose dataset tools and a ROS Astra camera package for engineer robot ore exchange (RM2024); no build steps, and no arm control folder is visible. -->

Course project for automatic ore exchange and pickup with an engineer robot (RM2024). It holds Python tools for building 6D pose datasets from an RGB-D camera (ArUco markers, ICP, mask and label scripts) and a ROS Astra camera package. The README also describes a pose network and 7-axis arm control, but no top-level folder shows either.

[Repository](https://github.com/wjc123751/RoboMaster-Mineral-Collection-Project) · Python · 2024 · license: not stated · last change 2026-04-19

## What you need

- RGB-D camera (the repository includes a ROS Astra camera package)
- ROS (version not stated)
- TensorRT 8.6 or newer
- OpenCV 4.8 with CUDA
- Eigen 3.4
- ARM Cortex-M board with FreeRTOS for the control side (exact board not stated)
- IMU, listed as an input to sensor fusion (model not stated)

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/wjc123751/RoboMaster-Mineral-Collection-Project/blob/main/README.md) | Goals, claimed results, software list and a short description of the two-stage positioning method |
| [`Linemod-Real/`](https://github.com/wjc123751/RoboMaster-Mineral-Collection-Project/tree/main/Linemod-Real) | By its name, dataset tools in the LINEMOD 6D pose format for real camera images |
| [`Linemod-Render/`](https://github.com/wjc123751/RoboMaster-Mineral-Collection-Project/tree/main/Linemod-Render) | By its name, dataset tools in the LINEMOD format for rendered images |
| [`ros_astra_camera/`](https://github.com/wjc123751/RoboMaster-Mineral-Collection-Project/tree/main/ros_astra_camera) | ROS package for the Astra RGB-D camera |
| [`video/`](https://github.com/wjc123751/RoboMaster-Mineral-Collection-Project/tree/main/video) | Video folder; contents not described in the README |

## Good to know

- The README gives no build, install or run steps, no wiring and no camera calibration procedure. Expect to work out the usage from the scripts.
- No top-level folder is named for arm control, firmware, network training or TensorRT deployment, although the README describes these functions. Check the subfolders before relying on them.
- Positioning has two stages: a lightweight YOLO-Edge detector (2.3 MB, 100 FPS) finds the target, then ICP point cloud registration refines the pose to a claimed error under 0.1 cm.
- The README also names a PPO-Lite 6D pose network combined with a modified PnP algorithm. It does not explain how this fits with the YOLO and ICP stages.
- Claimed exchange results: 3.5 s or less on average, against more than 8 s by hand, and 95% success over 50 consecutive exchanges at a 2024 regional. No logs or test method are given in the README.
- Other claims: at least 98.6% recognition accuracy on the test dataset, 42% better energy use, 2.3 m/s peak arm tip speed and 28 W average power.
- The described arm control uses DH-parameter inverse kinematics for 7 axes, B-spline trajectories and obstacle avoidance with a response under 50 ms. Communication is RS485 or CAN at 500 Hz.
- No license is stated, so ask the author before reusing the code. The team is not named in the README.
- The README targets the 2024 exchange task. Another ore shape or exchange station would probably need a new object model and dataset.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
