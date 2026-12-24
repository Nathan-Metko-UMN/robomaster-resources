# rm-vision-assess: unofficial guide to RoboMaster vision and navigation simulation on WSL2

<!-- source: https://github.com/aiko-sudo/rm-vision-assess -->
<!-- section: autonomy/simulation -->
<!-- about: Text-only Chinese guide to RoboMaster navigation and vision simulation with ROS 2 Humble on WSL2, stating what each test can and cannot prove; no code included. -->

A text-only, unofficial Chinese guide to simulating RoboMaster navigation and vision with ROS 2 Humble on Windows WSL2, from setup through rehearsal, demo and review. The README says its install commands are copied from official documentation. It names no robot type or author team. It contains no code, models or scripts.

[Repository](https://github.com/aiko-sudo/rm-vision-assess) · license: MIT · last change 2026-10-28

## What you need

- Windows with WSL2
- Ubuntu 22.04
- ROS 2 Humble
- Nav2 for the navigation route
- OpenVINO (used in the author's past experiment)
- Bevy-based simulator for rendered tests, obtained separately
- Upstream projects, models and configuration files, obtained or prepared by the user

## Build and run

1. Open `GUIDE.md`; the README names it as the starting point. There is nothing to build or flash in this repository.
2. Follow its workflow in order: environment setup, asset check, debugging each chain separately, rehearsal, formal demo, then review.
3. Get the upstream projects from their own repositories and prepare configuration, scripts and models for your own environment.

## Where things are

| Path | What is there |
|---|---|
| [`GUIDE.md`](https://github.com/aiko-sudo/rm-vision-assess/blob/main/GUIDE.md) | The full guide: WSL2 and ROS 2 Humble installation, simulation routes, rehearsal, acceptance and review |
| [`README.md`](https://github.com/aiko-sudo/rm-vision-assess/blob/main/README.md) | Scope, what each test route can and cannot prove, upstream projects and license notes |
| [`LICENSE`](https://github.com/aiko-sudo/rm-vision-assess/blob/main/LICENSE) | MIT License for the original documentation |

## Good to know

- This note is based on the README and file list. The text of `GUIDE.md` was not available, so its exact commands and level of detail are unchecked.
- Navigation route: takes a map and goal and tests the Nav2 motion loop. It says nothing about visual detection or shooting.
- Offline vision route: runs detection and later processing on recorded video. It does not show real-time perception from a simulator.
- Algorithm route: feeds ideal corner points to compare changes in pose solving, tracking and prediction. It does not measure detection recall or real hits.
- Rendered route: uses live images to test the chain from detection to control. A picture on screen or connected ROS topics alone do not prove a complete closed loop.
- In the author's Bevy experiment, image and control interfaces were connected, but stable lock, recovery after occlusion and collision scoring had not passed acceptance.
- The past results cannot be fully reproduced from this repository: the bridge and scoring programs used then are not included.
- Upstream references: `qza36/COD_loopback_sim` (navigation), `TongjiSuperPower/sp_vision_25` (vision) and `HNUYueLuRM/bevy_robomaster_simulator` (rendered simulation).
- MIT covers only the original text. The README lists the Bevy simulator as AGPL-3.0 and says to check the licenses of the other two projects, including models and videos.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
