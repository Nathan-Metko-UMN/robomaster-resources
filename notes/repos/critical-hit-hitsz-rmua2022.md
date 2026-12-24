# Critical HIT RMUA 2022: perception and decision code for the AI Challenge

<!-- source: https://github.com/Critical-HIT-hitsz/RMUA2022 -->
<!-- section: autonomy/ai-challenge -->
<!-- about: Sentry-post detection plus ROS-based armor plate detection, all-around perception and decision modules by Critical HIT (HIT Shenzhen) for the RMUA 2022 AI Challenge. -->

Code from team Critical HIT (Harbin Institute of Technology, Shenzhen) for the 2022 RoboMaster University AI Challenge (RMUA). It has four modules: arena sentry-post detection, armor plate detection, all-around onboard perception and decision making, plus shared ROS messages. The top README does not state how complete it is.

[Repository](https://github.com/Critical-HIT-hitsz/RMUA2022) · C++ · Critical HIT (Harbin Institute of Technology, Shenzhen) · 2022 · license: MIT; README limits use to technical exchange between RoboMaster teams, no commercial use · last change 2023-02-08 · **[Code tour](../code-tours/critical-hit-hitsz-rmua2022.md)**

## What you need

- ROS for the decision, armor plate detection and all-around perception modules (version not stated in the top README)
- C++ toolchain (main repository language is C++)

## Build and run

1. Read the `README.md` inside the module you want first. The top README leaves all exact build commands to the module READMEs.
2. Build `robot_sentry` on its own. It is self-contained and is not compiled together with the other modules.
3. For `robot_decision`, `robot_detection` or `robot_omni`, include `robot_msgs` in the same build, because all three depend on it.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Critical-HIT-hitsz/RMUA2022/blob/main/README.md) | Overview: module table, build dependencies and usage terms (Chinese) |
| [`robot_sentry/`](https://github.com/Critical-HIT-hitsz/RMUA2022/tree/main/robot_sentry) | Sentry-post detection module, built separately |
| [`robot_detection/`](https://github.com/Critical-HIT-hitsz/RMUA2022/tree/main/robot_detection) | Armor plate detection module |
| [`robot_omni/`](https://github.com/Critical-HIT-hitsz/RMUA2022/tree/main/robot_omni) | All-around perception module that runs on the robot |
| [`robot_decision/`](https://github.com/Critical-HIT-hitsz/RMUA2022/tree/main/robot_decision) | Decision-making module |
| [`robot_msgs/`](https://github.com/Critical-HIT-hitsz/RMUA2022/tree/main/robot_msgs) | Custom ROS message types needed by the decision, detection and omni modules |
| [`assets/`](https://github.com/Critical-HIT-hitsz/RMUA2022/tree/main/assets) | Not described in the top README |
| [`LICENSE`](https://github.com/Critical-HIT-hitsz/RMUA2022/blob/main/LICENSE) | MIT license text |

## Good to know

- The top README gives no build commands, ROS version, operating system, camera, computer or library list. Check each module's README before planning around this code.
- No accuracy, frame rate or match results are given in the top README.
- The code targets the AI Challenge (RMUA), not RMUC or RMUL. The README does not say what must change for other robots.
- License terms conflict: GitHub lists MIT, but the README limits use to technical exchange between RoboMaster teams and forbids commercial use. Ask the team before any other use.
- The README links a Bilibili video of the technical defense by the top-eight teams of the 2021 AI Challenge. It covers the season before this code: https://www.bilibili.com/video/BV1so4y1k7Qz
- The repository was created 2022-08-03 and last changed 2023-02-08. The README does not mention a newer version.

## Known problems and fixes

- **Building robot_detection alone fails with two errors, plus missing action/srv folders and OpenCV 4 macro mismatches.** The two errors came from robot_msgs/ArmorDetection.msg missing yaw_angle and gimbal_angle; adding both let it compile (user confirmed; PR not yet merged). Also comment out add_action_files/add_service_files and update OpenCV3 macros like CV_BGR2GRAY for OpenCV4. Serial uses rosserial. ([issue 8](https://github.com/Critical-HIT-hitsz/RMUA2022/issues/8))
- **Ballistic model initial k value looks wrong: code uses 0.036 but it may need about 0.019 (missing a divide by 2).** The reporter says initial k should be about 0.019, not the code's 0.036, likely a missing divide by 2. Value k = 0.01903 for 25C and 1atm small projectile is computable from official data. Authors had just tuned k as a parameter. Air drag compensation matters little at short range. ([issue 10](https://github.com/Critical-HIT-hitsz/RMUA2022/issues/10))
- **What hardware and environment does the perception/decision stack need (AGX, ROS version, sentry)?** ROS1. Both the main computer and the sentry computer are Phantom Canyon NUCs. AGX was untested; any problem would likely be the camera driver. A rosbag is provided to reproduce functionality. ([issue 4](https://github.com/Critical-HIT-hitsz/RMUA2022/issues/4))
- **Can the omnidirectional perception dataset be shared? The ONNX file would not deploy via OpenVINO and retraining needs data.** No dataset shared. Auto-generate labels with yolov5 detect.py and train on images from your own camera for better results. OpenVINO is not recommended: the NUC CPU is too weak to run the many simultaneous detections this needs. ([issue 1](https://github.com/Critical-HIT-hitsz/RMUA2022/issues/1))
- **How were the x, y, yaw vehicle-position labels obtained, and how to get localization without that hardware?** Positions came from a 2D lidar localization algorithm; robots send their position to the sentry over wireless. Without that hardware they suggest putting a tag on each robot and solving pose by vision, such as AprilTag. ([issue 7](https://github.com/Critical-HIT-hitsz/RMUA2022/issues/7))
- **Why must the sentry communicate with vehicles to identify friendly robots, and does the HP light bar position affect detection?** Vehicle comms are needed because clustered robots cause occlusion and misidentification. Yes: ZJU's nonstandard HP light bar position was confirmed in testing to skew orientation detection. ([issue 2](https://github.com/Critical-HIT-hitsz/RMUA2022/issues/2))
- **Is the 2060 GPU connected via an external Thunderbolt eGPU dock, and which model?** No external dock. The discrete GPU is built into the NUC itself, model NUC11PHKi7C. ([issue 5](https://github.com/Critical-HIT-hitsz/RMUA2022/issues/5))
- **Will the robot_planning path planning module be open sourced, and how does it reach 1ms planning?** Possibly open sourced after the 2023 season, not certain (still maintained). The 1ms planning speed relies on A* plus optimization; confirmed. ([issue 6](https://github.com/Critical-HIT-hitsz/RMUA2022/issues/6))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
