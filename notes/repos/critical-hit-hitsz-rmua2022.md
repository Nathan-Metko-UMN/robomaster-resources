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

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
