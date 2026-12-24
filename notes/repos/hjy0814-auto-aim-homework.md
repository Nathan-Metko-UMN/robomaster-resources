# auto_aim_homework: armor plate auto-aim training assignment in C++

<!-- source: https://github.com/HJY0814/auto_aim_homework -->
<!-- section: learning/vision-courses -->
<!-- about: C++ auto-aim training assignment: detector, classifier, camera driver and demo video are supplied, and the trainee writes the PnP solver and main program. -->

A vision training exercise for infantry auto-aim. The armor detector, number classifier, HikRobot camera driver and demo video are supplied; the trainee writes the PnP solver and the main program. It is incomplete by design. Author is GitHub user HJY0814; team not stated.

[Repository](https://github.com/HJY0814/auto_aim_homework) · C · license: not stated · last change 2026-12-23

## What you need

- OpenCV
- Eigen3
- fmt
- spdlog
- yaml-cpp
- nlohmann-json
- CMake and make
- HikRobot USB camera with its SDK (optional; the demo video can replace the camera)

## Build and run

1. Install the listed libraries, then build with `cmake -B build` and ``make -C build -j`nproc` ``.
2. Write the solver in `tasks/auto_aim/` and the main program in `src/main.cpp`; the main program builds as `standard`.
3. To work without a camera, set `source_type: "video"` in `configs/auto_aim.yaml`.
4. Run `./build/smoke_test` to count frames with detections and frames solved by PnP. The PnP count means nothing until the solver is written.
5. Run `./build/standard configs/auto_aim.yaml` for the video, or `./build/standard` for the HikRobot camera, which is the default source. Press `Esc` or `q` to quit.
6. For a real camera, set `vid_pid`, `exposure_ms` and `gain` in the yaml file and restart `standard`. Given values are "2bdf:0001", 2 ms and 16.
7. If the camera does not open, check that HikRobot's MVS program lists it, then close MVS. Check `vid_pid` and the USB cable. For permission errors, run `sudo usermod -aG video $USER` and log in again.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/HJY0814/auto_aim_homework/blob/main/README.md) | Build, run, tuning and troubleshooting guide, in Chinese |
| `configs/auto_aim.yaml` | All tunable settings: enemy color, video source, detector thresholds, camera calibration |
| `tasks/auto_aim/` | Supplied armor, classifier and detector code; the solver is the assignment |
| `src/main.cpp` | Main program, to be written by the trainee |
| `tests/smoke_test.cpp` | Offline test that counts detected and solved frames in the demo video |
| [`io/`](https://github.com/HJY0814/auto_aim_homework/tree/main/io) | HikRobot camera driver; the SDK calls are in io/hikrobot/hikrobot.cpp |
| [`tools/`](https://github.com/HJY0814/auto_aim_homework/tree/main/tools) | Helpers: exiter, img_tools, logger, plotter, thread_safe_queue, yaml |
| `assets/tiny_resnet.onnx` | Number recognition model |
| `assets/demo/demo.avi` | Demo video, 687 frames, about 23 seconds |

## Good to know

- Reported result on the demo video with `enemy_color: "blue"` and `threshold: 150`: about 300 of 687 frames give a blue armor plate detection, and PnP solves all of them. That needs a finished solver, which is not supplied.
- The README contradicts itself on `enemy_color`. The settings list says it is the enemy's color, and the demo test uses "blue" for blue plates, but the troubleshooting section says to set "red" against a blue enemy. Check the detector code.
- The README also disagrees on the smoke test length: one section says it processes every frame, another says the first 100 by default.
- Expected output is four armor plate rectangles in a window: the recognized plate in green, the other three in yellow. The README describes no gimbal control, firing or serial link.
- Plate size (133 mm wide, 57 mm high) and the 210 mm distance from robot center to plate are meant to be fixed in code, not set in the yaml file. Other plate sizes or robots need code changes.
- The camera matrix and distortion values come from the HikRobot camera of an earlier project that the README does not name. Recalibrate for any other camera.
- If nothing is detected, check `enemy_color`, then `threshold` (raise it for overexposed light bars, lower it for dark images), then reduce `min_lightbar_length` from 8 to about 4 to 6 for distant plates.
- The main program is specified as single-threaded, and video plays at its original frame rate unless `video_playback_fps` is changed.
- No license is stated. The README gives no operating system, library versions or camera SDK installation steps.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
