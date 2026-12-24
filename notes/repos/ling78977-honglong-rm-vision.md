# HongLong_rm_vision: armor plate auto-aim on ROS 2 with OpenVINO (2024, team not stated)

<!-- source: https://github.com/ling78977/HongLong_rm_vision -->
<!-- section: vision/auto-aim -->
<!-- about: ROS 2 armor plate auto-aim based on rm_vision, using an OpenVINO network at a reported 6-9 ms per frame, with fixes for serial framing and image queue lag. -->

Armor plate auto-aim workspace based on rm_vision, with the detector replaced by a neural network run through OpenVINO. The README is only a changelog from March and April 2024 covering serial, detection, camera, calibration and tracker changes. Robot type and match use are not stated.

[Repository](https://github.com/ling78977/HongLong_rm_vision) · C · 2024 · license: not stated · last change 2024-04-13

## What you need

- ROS 2 (distribution not stated)
- OpenVINO (version not stated)
- MindVision camera, according to the library index
- Serial link to the embedded controller

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/ling78977/HongLong_rm_vision/blob/master/README.md) | Changelog in Chinese with three dated entries: 2024-03-16, 2024-03-21 and 2024-04-13 |
| [`src/`](https://github.com/ling78977/HongLong_rm_vision/tree/master/src) | Source folder of the ROS 2 workspace; its contents were not listed for this note |
| [`.vscode/`](https://github.com/ling78977/HongLong_rm_vision/tree/master/.vscode) | Visual Studio Code editor settings |

## Good to know

- The README has no build, launch or configuration steps, and does not name the onboard computer, so the timing results cannot be tied to specific hardware.
- The current network (2024-04-13) comes from Shenyang Aerospace University. It has 8 classes: blue, red, gray and purple, each split into small and big armor plates. It replaced a four-point model from Sichuan University.
- Reported inference time is 6-9 ms per frame. With only the detection node running and debug mode off, throughput is about 150 frames per second. The earlier model was logged at 15-20 ms per frame.
- The camera publishes at about 120 Hz. With a queue of 10, state estimates lagged by 100 ms or more, so publisher and subscriber queues were cut to 1. A delay of 1-4 ms remains because the two rates are not synchronized.
- Serial receive was unstable, so an end-of-frame marker was added and the code searches a buffer two frames long for one valid frame. The author reports up to 200 Hz. The embedded controller must send a matching frame format.
- The tracker limits the estimated robot radius r to 0.2-0.3 m, which the author says fits most infantry. Check this limit for robots with a different armor plate radius.
- Mean filtering of the corner points before the PnP pose solve was added on 2024-03-21, but the author had not tested its effect at that time.
- Camera calibration uses the ROS calibration tool instead of the MATLAB toolbox, to match rm_vision.
- No license is stated. The last change was on 2024-04-13, and no newer version is mentioned.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
