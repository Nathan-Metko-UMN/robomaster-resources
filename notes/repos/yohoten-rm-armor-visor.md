# RM-Armor-Visor: classical OpenCV armor plate detector with live tuning sliders

<!-- source: https://github.com/yohoten/RM-Armor-Visor -->
<!-- section: vision/armor-detection -->
<!-- about: C++/OpenCV 4 program that detects red and blue armor plates by HSV thresholding and light bar pairing, with live tuning sliders and plate center output. -->

C++/OpenCV 4 desktop program that finds red and blue armor plates in a camera feed by thresholding light bars in HSV and pairing them. It draws each plate's center on the image and prints results to the terminal. By GitHub user yohoten; team and season not stated. It covers detection only, not a full auto-aim.

[Repository](https://github.com/yohoten/RM-Armor-Visor) · C++ · license: not stated · last change 2026-09-26

## What you need

- C++11 or newer compiler (GCC, Clang, MSVC or MinGW-w64)
- OpenCV 4.0 or newer
- CMake 3.10 or newer
- Windows or Linux/Ubuntu (benchmarks were run on Windows 10 64-bit with MSVC 2019)
- USB camera; tuned for a DF100 USB camera at 1280x720, 60 fps

## Build and run

1. Ubuntu: install dependencies with `sudo apt-get install build-essential cmake git libopencv-dev`.
2. Windows: install Visual Studio Build Tools (C++ workload) or MinGW-w64, CMake, and prebuilt OpenCV. Add OpenCV's `bin` folder to PATH.
3. Configure: `mkdir build`, `cd build`, then `cmake -DOpenCV_DIR="path/to/opencv" ..`. `OpenCV_DIR` must be the folder that contains `OpenCVConfig.cmake`.
4. Build: `make` on Linux, or `cmake --build . --config Release` on Windows.
5. Run `./armor_detector` for camera 0 or `./armor_detector 1` for camera 1. On Windows run `.\armor_detector.exe`.
6. Press B to show the binary image. Set exposure first, then the red and blue HSV thresholds, then the shape and pairing limits.
7. Press P to save the settings to `params.xml`, which is loaded at the next start. Keys 1, 2 and 3 select bright, normal and dark shutter presets.
8. Other keys: R starts a round, A allows recognition, F ends recognition, S toggles the UI, Q quits.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/yohoten/RM-Armor-Visor/blob/main/README.md) | Chinese guide: build steps, key bindings, sliders, algorithm excerpts, benchmarks, troubleshooting |
| [`src/`](https://github.com/yohoten/RM-Armor-Visor/tree/main/src) | Source folder; its individual files were not listed for this note |
| [`CMakeLists.txt`](https://github.com/yohoten/RM-Armor-Visor/blob/main/CMakeLists.txt) | CMake build definition |
| [`build.ps1`](https://github.com/yohoten/RM-Armor-Visor/blob/main/build.ps1) | PowerShell script, by its name for building; not described in the README |
| [`run.ps1`](https://github.com/yohoten/RM-Armor-Visor/blob/main/run.ps1) | PowerShell script, by its name for running the program; not described in the README |
| [`dosc/`](https://github.com/yohoten/RM-Armor-Visor/tree/main/dosc) | Probably a misspelled docs folder; contents not described |
| [`index.html`](https://github.com/yohoten/RM-Armor-Visor/blob/main/index.html) | Web page in the root; purpose not described |

## Good to know

- Pipeline: BGR to HSV, red/blue threshold, morphological open and close, contour search, light bar filter, pairing. Red uses two hue ranges because it wraps around 0/180 degrees.
- Default light bar filter: contour area 80 to 8000 pixels and aspect ratio 1.5 to 8. Both are adjustable.
- README pairing code: bar spacing 2 to 8 times the shorter bar's height, angle difference under 15 degrees, and horizontal offset at least equal to vertical offset.
- Author's figures on an i7-8700K with 16 GB RAM at 1280x720: 8 ms per frame on a simple background, 15 ms on a complex one, 25 ms with multiple targets. No detection accuracy is reported.
- The README describes no plate number recognition, distance or pose estimate, tracking, trajectory compensation, or serial link to a gimbal. A team would have to add these for auto-aim.
- Recommended camera-to-plate distance is only 1 to 3 m. Detection relies on low exposure to suppress ambient light, so retune exposure and HSV thresholds for each camera and venue.
- When frame rate drops, the program switches to a simplified mode with looser constraints, which lowers detection precision. Processing still uses one thread; a thread pool is only prepared for.
- One README example sets `OpenCV_DIR` to `C:/opencv/build/x64/vc15/lib`. Change it to match your own OpenCV install.
- No license is stated, so reuse terms are unclear; ask the author before copying code. Repository created 2026-05-29, last changed 2026-09-26.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
