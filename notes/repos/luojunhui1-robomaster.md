# Helios 2020 auto-aim and power rune vision code (Southwest Jiaotong University)

<!-- source: https://github.com/luojunhui1/robomaster -->
<!-- section: vision/auto-aim -->
<!-- about: Helios 2020 C++ vision code for sentry, hero and infantry: light-bar armor detection, PnP pose, Kalman prediction, power rune aiming and one interface for several cameras. -->

C++ multithreaded vision program for the sentry, hero and infantry of team Helios, season 2020. It finds armor plates by light bars, solves pose with PnP, predicts with a Kalman filter and computes aim points for the power rune. The neural network part is only a rough trial.

[Repository](https://github.com/luojunhui1/robomaster) · C++ · Helios (Southwest Jiaotong University) · 2020 · license: not stated · last change 2021-09-01

## What you need

- NVIDIA Xavier NX, NVIDIA Jetson Nano or DJI Manifold 1
- Dahua industrial camera (README gives both A5121CU210 and A5131CU210)
- Intel RealSense D435
- UVC USB cameras: KS2A543, KS1A522
- OpenCV, installed separately (README links the 4.4.0 docs but states no required version)
- C++11 or later (uses the standard thread header)

## Build and run

1. Install OpenCV. The README says all other required libraries and headers are inside the project folder.
2. If you use the Dahua or D435 camera, replace the bundled link libraries with versions that match your platform.
3. Build from the top-level `CMakeLists.txt`. The README gives no build commands.
4. Start the executable with a robot type: `-hero`, `-melee`, `-track`, `-sentry`, `-UAV`, or `-video` to run on recorded video.
5. Add the target color, `-blue` or `-red`, and debug options such as `-origin`, `-box` or `-l`.
6. Set the camera with `-cameraIndex = ` or the video file with `-path= `. Run with `-help` to see all options.

## Where things are

| Path | What is there |
|---|---|
| [`main.cpp`](https://github.com/luojunhui1/robomaster/blob/master/main.cpp) | Program entry point |
| [`Armor/`](https://github.com/luojunhui1/robomaster/tree/master/Armor) | Armor plate detection: include, src and resource folders |
| [`Energy/`](https://github.com/luojunhui1/robomaster/tree/master/Energy) | Power rune code; the README names `EnergyTask(Mat& src)` as the entry function |
| [`Pose/`](https://github.com/luojunhui1/robomaster/tree/master/Pose) | Pose calculation with PnP (SolveAngle module) and `camera.xml` |
| [`Drivers/`](https://github.com/luojunhui1/robomaster/tree/master/Drivers) | Common camera interface `Driver.h`, with folders DAHUA, RealSense, V4L2KAS and VideoDriver |
| [`Filter/`](https://github.com/luojunhui1/robomaster/tree/master/Filter) | Filter code, include and src |
| [`Thread/`](https://github.com/luojunhui1/robomaster/tree/master/Thread) | Thread code, include and src |
| [`Serials/`](https://github.com/luojunhui1/robomaster/tree/master/Serials) | Serial communication code, include and src |
| [`Other/`](https://github.com/luojunhui1/robomaster/tree/master/Other) | Other code, include and src; not explained in the README |
| [`Log/`](https://github.com/luojunhui1/robomaster/tree/master/Log) | `log.txt` and `video_count_file.txt` |
| [`RMSelfStart.sh`](https://github.com/luojunhui1/robomaster/blob/master/RMSelfStart.sh) | Self-start script, not explained in the README |
| [`CMakeLists.txt`](https://github.com/luojunhui1/robomaster/blob/master/CMakeLists.txt) | Build file |

## Good to know

- Light bars are extracted by grayscale threshold first, then colored by the mean red minus blue value: about +/-60 for red and blue bars, near 0 for white objects. This keeps the bar shape accurate and does not depend on distance.
- Armor candidates are ranked by a priority formula. Because false matches often share one real light bar, candidates using the top candidate's bars are moved forward, then the best K go to digit recognition or the neural network.
- Matching limits are listed in the README, e.g. max armor tilt 45 deg, max angle difference between bars 6 deg, bar area 100 to 2500 px. They were tuned by testing, so expect to retune for another camera or resolution.
- The search region follows the last detected plate and returns to the full image within 2 to 3 detection cycles after a loss. The team says skipping this greatly slows CPU-only code or large images such as 1920x1240.
- Large power rune: speed follows the official sine curve (1.305 offset, 0.785 amplitude). Measured speeds outside 0.52 to 2.09 are replaced by the predicted speed. Small rune: constant speed times shot time. Check values against current rules.
- Five threads: image capture, armor detection, power rune, neural network and feedback receiving. Motion control adds anti-jitter smoothing and pitch compensation to the Kalman prediction.
- YOLOv4 and YOLOv4-Tiny were tried, but the team reports poor results, citing rough use and a lack of suitable training data. CUDA gave the classical detection almost no speedup.
- The README has no build steps, camera calibration guide, serial protocol description, frame rates or hit rates. The team also notes that its thread diagram does not fully match the code.
- No license is stated, so reuse terms are unclear. Last change was 2021-09-01.

## Known problems and fixes

- **Vision program exits abnormally when using a region of interest (ROI)** Width and height were swapped when building the Rect object, so the region went outside the image. Check the argument order. The authors also saw about 60 frames missed with ROI on, so use it only where it fits. ([issue 9](https://github.com/luojunhui1/robomaster/issues/9))
- **False armor detections make the gun barrel shake strongly up and down** Ideas from the authors, not confirmed: keep several best light bar pairs, run digit recognition on each and pick the one with a number, else the best match; make pitch motion more conservative than yaw. One test showed far fewer false detections, but no specific fix was named. ([issue 8](https://github.com/luojunhui1/robomaster/issues/8))
- **Crashes from image out-of-bounds access, and jitter from false armor detections** Authors added a newImg.empty() check, which they say possibly solved the out-of-bounds case, and reduced the armor aspect ratio limit maxRatio to 30. ([issue 6](https://github.com/luojunhui1/robomaster/issues/6))
- **OpenCV CUDA has no equivalent of findContours(); can the GPU still help?** Yes. Run Canny or Sobel edge detection on the GPU and pass the result to the CPU findContours(). The authors report a clear speed gain in their GPU test. ([issue 1](https://github.com/luojunhui1/robomaster/issues/1))
- **Intel D435 camera code in a child thread gives many errors, including a segfault in librealsense2.so.2.42.0** The authors blame object lifetime: different errors appear depending on the scope the camera objects live in. They concluded the driver code needs a custom version for threaded use. No finished fix is given in the thread. ([issue 13](https://github.com/luojunhui1/robomaster/issues/13))
- **Does setting the exposure time through the Dahua camera API work in this code?** No. The authors say the exposure time call is not actually used, because it had no effect and had bugs. They also warn that the low exposure on the sentry may be too dark for digit recognition. ([issue 7](https://github.com/luojunhui1/robomaster/issues/7))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
