# rm_vision (PIONEER, 2024): ROS 2 auto-aim and power rune launch files and Docker image

<!-- source: https://github.com/FaterYU/rm_vision -->
<!-- section: vision/auto-aim -->
<!-- about: Launch files and Docker image for PIONEER's 2024 ROS 2 vision stack: armor plate auto-aim, power rune aiming, serial link and recording, with a Hikvision camera. -->

Top-level bringup package and Docker image for a RoboMaster vision stack covering armor plate auto-aim, power rune aiming, serial link and recording. Zheng Yu extended Chen Jun's original rm_vision. The auto-aim list is mostly checked off; power rune fire control and tracker tuning remain open.

[Repository](https://github.com/FaterYU/rm_vision) · Python · PIONEER (South China Normal University) · 2024 · license: MIT · last change 2024-06-19 · **[Code tour](../code-tours/fateryu-rm-vision.md)**

## What you need

- ROS 2 Humble (per the index entry; the README does not name the version)
- Docker, with privileged container access to `/dev` and host networking
- Hikvision camera, through the separate `ros2_hik_camera` repository
- Embedded controller on a serial link that matches `rm_serial_driver`
- OpenVINO for the YOLOv8-pose power rune module (per the index entry)
- Foxglove for visualization

## Build and run

1. Pull the image: `docker pull ghcr.io/fateryu/rm_vision:latest`
2. Development container: `docker run -it --name rv_devel --privileged --network host -v /dev:/dev -v $HOME/.ros:/root/.ros -v ws:/ros_ws ghcr.io/fateryu/rm_vision:latest ros2 launch foxglove_bridge foxglove_bridge_launch.xml`
3. For the robot, create a second container with the same mounts and image, but use `--name rv_runtime` and add `--restart always`.
4. End the runtime `docker run` command with `ros2 launch rm_vision_bringup vision_bringup.launch.py`, which starts the vision stack.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/FaterYU/rm_vision/blob/main/README.md) | Feature checklist, links to the module repositories, Docker commands |
| [`rm_vision_bringup/`](https://github.com/FaterYU/rm_vision/tree/main/rm_vision_bringup) | ROS 2 bringup package; the runtime container launches `vision_bringup.launch.py` from it |
| [`Dockerfile`](https://github.com/FaterYU/rm_vision/blob/main/Dockerfile) | Image definition; the closest thing here to a build recipe |
| [`docs/`](https://github.com/FaterYU/rm_vision/tree/main/docs) | Holds the project sticker `rm_vision_inside.svg`; other contents not shown |
| [`.github/`](https://github.com/FaterYU/rm_vision/tree/main/.github) | GitHub configuration, including the `ci.yml` workflow |
| [`LICENSE`](https://github.com/FaterYU/rm_vision/blob/main/LICENSE) | MIT license text |

## Good to know

- The algorithms are in separate FaterYU repositories: `rm_auto_aim`, `rm_buff`, `rm_serial_driver`, `rm_auto_record`, `ros2_hik_camera` and `rm_gimbal_description`.
- Source build instructions are marked TBD. Docker is the only documented install route; use the `Dockerfile` as a guide for a native build.
- Detector changes: light bars are fitted by least squares instead of a rotated bounding box, a fill-ratio filter rejects large white light areas, and a task trigger lets it switch with the power rune module.
- Tracker changes: switching between targets in view, and process noise that negatively correlates translation and rotation in the extended Kalman filter. Controller-side armor plate selection and fire control logic are also checked off.
- The serial protocol adds power rune support, target switching and a controller timestamp for measuring delay. Your embedded controller code must match it.
- Still open for auto-aim: constant-acceleration motion model, automatic PnP tuning with a laser rangefinder, light bar edges hidden by the armor plate structure, and a prediction evaluator.
- Still open for the power rune: better keypoint accuracy and frame rate, tracker state logic for the large rune, and fire control on the controller side.
- The MindVision camera driver and the vision simulator are struck through in the module list, so do not count on either.
- The README gives no hit rates, frame rates, computer model or camera calibration steps. License is MIT; last change was 2024-06-19.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
