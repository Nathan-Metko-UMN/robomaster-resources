# Penn State RoboX 2022 auto-aim in Python

<!-- source: https://github.com/PennState-RoboX/Robomaster2022-CV -->
<!-- section: vision/auto-aim -->
<!-- about: Known problems and fixes from the issue threads of PennState-RoboX/Robomaster2022-CV. -->

OpenCV armor plate detection, tracking and motion prediction that sends gimbal commands to an STM32 board over UART. Uses a Hikvision camera on Arm64 Ubuntu 20.04. Has debug, recording and video replay modes. Repo is archived.

[Repository](https://github.com/PennState-RoboX/Robomaster2022-CV) · Python · MechNittany (Pennsylvania State University) · 2022 · license: MIT · last change 2024-09-29

## Known problems and fixes

- **Auto-aim points the camera at the target, not the barrel; camera also falls back to 1280x720** An offset was added. A follow-up says the camera should run at maximum resolution (1080x1440 as written), but each CV restart puts it back to 1280x720 and it must be set by hand. The thread shows no fix for that part. ([issue 13](https://github.com/PennState-RoboX/Robomaster2022-CV/issues/13))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
