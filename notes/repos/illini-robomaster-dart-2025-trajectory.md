# Dart 2025 Trajectory Detection: Raspberry Pi dart tracker, Illini RoboMaster (UIUC)

<!-- source: https://github.com/illini-robomaster/dart_2025_trajectory -->
<!-- section: vision/dart-drone-vision -->
<!-- about: Python and OpenCV tool from Illini RoboMaster that tracks a glowing red dart head in 2D on a Raspberry Pi 3B+ at about 40 FPS and records MP4 video. -->

Python and OpenCV program by Illini RoboMaster that finds a glowing red dart head in an industrial camera image, draws its flight path and records video. It works in 2D pixel coordinates; the README describes no 3D position, landing prediction or link to a dart launcher.

[Repository](https://github.com/illini-robomaster/dart_2025_trajectory) · Python · Illini RoboMaster (University of Illinois Urbana-Champaign) · license: not stated · last change 2026-01-23

## What you need

- Raspberry Pi 3B+ or a faster Raspberry Pi
- MindVision MV-SUA133GC color industrial camera, USB 3.0, 1280x1024
- 5 V supply rated 3 A or more
- Linux (Raspbian / Raspberry Pi OS)
- Python 3 with pip
- opencv-python 4.6.0
- numpy
- MindVision Linux camera SDK (mvsdk), installed separately
- Dart with a red light-emitting head

## Build and run

1. Install Python: `sudo apt-get install python3 python3-pip`
2. Install libraries: `pip3 install opencv-python==4.6.0` and `pip3 install numpy`
3. Download the Linux SDK from the MindVision website (mindvision.com.cn) and install it.
4. Connect the camera, then check the Pi supply with `vcgencmd get_throttled`. `0x0` means no undervoltage; `0x50005` means the supply is too weak now and should be replaced.
5. From the repository folder run `sudo python3 dart_detector.py`. Root rights are used to reach the USB camera.
6. A yellow start circle appears at 85% of image width and height (lower right). Tracking starts, and the circle turns green, when the dart comes within 50 pixels of its center.
7. Keys: `r` starts or stops recording, `s` saves a screenshot, `c` clears the path and start point, `q` quits.
8. Collect videos from `output/videos/` (MP4) and screenshots from the current directory (JPG).

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/illini-robomaster/dart_2025_trajectory/blob/main/README.md) | Setup, controls, detection thresholds, performance notes and version history (Chinese) |
| [`dart_detector.py`](https://github.com/illini-robomaster/dart_2025_trajectory/blob/main/dart_detector.py) | Main program with display window: camera setup, red detection, tracking, recording |
| [`dart_detector_headless.py`](https://github.com/illini-robomaster/dart_2025_trajectory/blob/main/dart_detector_headless.py) | Version without a window, for performance tests; prints in English |
| [`dart_detector_config.json`](https://github.com/illini-robomaster/dart_2025_trajectory/blob/main/dart_detector_config.json) | Saved start point in pixels; README example is [272, 218] |
| [`green_led_tuner.py`](https://github.com/illini-robomaster/dart_2025_trajectory/blob/main/green_led_tuner.py) | Green LED tuner, judging by its name; not covered in the README |
| [`green_led_config.json`](https://github.com/illini-robomaster/dart_2025_trajectory/blob/main/green_led_config.json) | Settings file for the green LED work, by name |
| [`green_led_test.md`](https://github.com/illini-robomaster/dart_2025_trajectory/blob/main/green_led_test.md) | Notes on the green LED test, by name |
| [`python_demo/`](https://github.com/illini-robomaster/dart_2025_trajectory/tree/main/python_demo) | Camera SDK samples, including the `mvsdk.py` interface and the `cv_grab.py` OpenCV capture example |
| [`Camera/`](https://github.com/illini-robomaster/dart_2025_trajectory/tree/main/Camera) | Camera configuration; calibration data in `Data/` |
| [`output/`](https://github.com/illini-robomaster/dart_2025_trajectory/tree/main/output) | Output folder; recordings go in `videos/` |
| [`archive/`](https://github.com/illini-robomaster/dart_2025_trajectory/tree/main/archive) | Old code |

## Good to know

- Detection: two HSV red ranges (hue 0-10 and 170-180, saturation and value 100-255), noise cleanup, then contour filters of 300 to 10000 square pixels and aspect ratio under 15. Retune these for your lighting and distance.
- README speed figures on the Pi 3B+ at 640x480: about 40 FPS with detection, about 80 FPS capture only, detection delay under 50 ms.
- Version 2.1 (2026-01-21) rose from 13 FPS to over 40 FPS. The key fix was turning off auto exposure, which had limited frame rate, and using a fixed 20 ms exposure. Detection also runs at half resolution.
- Recordings are fixed at 10 FPS, so they hold far fewer frames than the live tracker processes. This limits their use for studying a fast dart.
- The path keeps at most 100 points and the image is mirrored left to right. Account for the mirroring before using pixel coordinates for aiming or measurement.
- Only red targets are documented. Files for green LED tuning exist, but the README does not say how to use them or whether the main program supports green.
- The README gives no detection accuracy, tested range or results from real dart launches.
- The README example uses a developer's own home path, so use your clone location instead. It also lists a `docs/` folder that is absent from the top-level file list.
- The README states the MIT License, but no license file appears in the top-level list and GitHub shows none. Ask the team to confirm before reusing code.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
