# Robomaster_Project_Vision: C++ outpost armor plate detection exercise (team not known)

<!-- source: https://github.com/NanFang-Mu/Robomaster -->
<!-- section: vision/armor-detection -->
<!-- about: C++ training project that detects outpost armor plates in video or images, solves pose, and offers reprojection and distance analysis modes with per-frame CSV output for video. -->

A vision group training task that detects outpost armor plates in a video or a single image, solves their pose and draws the results. The author calls the second stage basically finished, with more documentation and refactoring planned. Team and season are not stated.

[Repository](https://github.com/NanFang-Mu/Robomaster) · C++ · license: not stated · last change 2026-12-02

## What you need

- C++ toolchain with CMake (a `CMakeLists.txt` is included; versions not given in the README)
- `Releases_Pack` archive from the GitHub Releases page, which holds the input clips and image

## Build and run

1. Download the `Robomaster_Project_Vision/` folder and the separate `Releases_Pack` archive from Releases.
2. For video, copy the supplied default clip into `Robomaster_Project_Vision/videos/` and rename it `outpost_video.avi`.
3. For a still image, put `outpost_frame.png` into `Robomaster_Project_Vision/images/`.
4. Build and start the program as described in `docs/Run_instructions.txt`; the README itself gives no commands.
5. Choose a mode by command-line argument: 0 default detection, 1 reprojection analysis, 2 distance analysis. The input path can also be set by argument.
6. Read the results in `output/`: `video_result.avi` or `image_result.png`, plus `frame_data.csv` for video.

## Where things are

| Path | What is there |
|---|---|
| `Robomaster_Project_Vision/docs/Run_instructions.txt` | Build and run instructions, command-line argument format |
| `Robomaster_Project_Vision/docs/Data_analysis.txt` | Recorded data, conclusions and reasons for some threshold values |
| `Robomaster_Project_Vision/docs/Development_record.txt` | Problems met during development, lessons and a short task summary |
| `Robomaster_Project_Vision/config.h` | Fixed parameters and thresholds, with notes on the data |
| `Robomaster_Project_Vision/function.cpp` | Single-frame processing, pose solving, suspicious-plate check and drawing |
| `Robomaster_Project_Vision/function.h` | Declarations, structs and global variables for frame processing |
| `Robomaster_Project_Vision/tool.cpp` | Helper functions |
| `Robomaster_Project_Vision/videoMode.cpp` | Main flow for video input |
| `Robomaster_Project_Vision/imageMode.cpp` | Main flow for single-image input |
| `Robomaster_Project_Vision/CMakeLists.txt` | CMake build file |

## Good to know

- Described only for recorded video and still images. The README mentions no live camera, serial link, gimbal control or target prediction, so it is not presented as a complete auto-aim system.
- Mode 1 overlays the reprojected plate on the detection and saves cropped images of suspicious plates to `output/armor_suspicious/`.
- Mode 2 adds a `Z_rough` column to the per-frame CSV. It holds a value only when the plate directly faces the camera; other plates are written as -1 so they can be filtered out.
- The supplied task video and image are already rotation-corrected. Footage from another camera may need the same correction first.
- The release archive also has a self-made multi-target clip, sample video outputs for all three modes, and CSV files and screenshots from the data analysis.
- The README gives no accuracy, frame rate or distance error figures, and does not name the libraries, compiler or operating system. Check `CMakeLists.txt` and the `docs/` files.
- For another camera or target, start by reviewing the thresholds and fixed parameters in `config.h`; the README says some thresholds were recently changed.
- No license is stated, so terms for reuse are not given. Last change listed: 2026-12-02.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
