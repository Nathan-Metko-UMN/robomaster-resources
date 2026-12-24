# SJTU-RM-CV-2019: infantry auto-aim and power rune vision, Shanghai Jiao Tong Univ., 2019

<!-- source: https://github.com/xinyang-go/SJTU-RM-CV-2019 -->
<!-- section: vision/auto-aim -->
<!-- about: Shanghai Jiao Tong University's 2019 C++ and OpenCV vision code for infantry auto-aim and the power rune, with a CNN digit classifier, training code and a documented serial protocol. -->

Vision program for the 2019 infantry robot of Shanghai Jiao Tong University. It finds armor plates and the power rune in 640x480 camera images and sends yaw and pitch angles to the gimbal controller over serial. It ran on the team's infantry and sentry robots.

[Repository](https://github.com/xinyang-go/SJTU-RM-CV-2019) · C · Jiaoloong (Shanghai Jiao Tong University) · 2019 · license: MIT · last change 2021-03-16

## What you need

- Intel NUC onboard computer
- 1 MindVision industrial camera, listed as model MV-UBS31GC, with its driver
- 5 mm lens (used for the stated range)
- 1 USB-to-TTL serial adapter
- Ubuntu 18.04 (used on the robots), Ubuntu 16.04 or Windows 10
- OpenCV 3.4.5 and OpenCV_contrib 3.4.5
- Eigen3
- Ubuntu: CMake 3, gcc 7, g++ 7
- Windows: CMake 3, Visual Studio 2019

## Build and run

1. Install the MindVision camera driver, OpenCV 3.4.5 and OpenCV_contrib 3.4.5.
2. Install Eigen on Ubuntu: `sudo apt install libeigen3-dev`
3. Set the robot-specific parameters in `others/include/config/setconfig.h`.
4. Build on Ubuntu from the project folder: `mkdir build`, `cd build`, `cmake ..`, `make -j8`
5. Or on Windows 10: generate a Visual Studio project with cmake-gui, then compile it in Visual Studio.
6. List the debug options with `./run --help`. Without arguments the program shows no images.
7. Start it from the build folder: `sudo ./run`
8. Adjust camera exposure or gain until the armor plate digits are clearly readable, and check that the lens is clean and in focus.

## Where things are

| Path | What is there |
|---|---|
| [`main.cpp`](https://github.com/xinyang-go/SJTU-RM-CV-2019/blob/master/main.cpp) | Main function; edit this to build a version without the power rune module |
| [`armor/`](https://github.com/xinyang-go/SJTU-RM-CV-2019/tree/master/armor) | Auto-aim headers and sources; main class ArmorFinder, entry point run(cv::Mat &src) |
| [`energy/`](https://github.com/xinyang-go/SJTU-RM-CV-2019/tree/master/energy) | Power rune headers and sources; main class Energy, entry point run(cv::Mat &src) |
| `others/include/config/setconfig.h` | Parameters to tune for each robot |
| [`others/`](https://github.com/xinyang-go/SJTU-RM-CV-2019/tree/master/others) | Camera and serial code, camera configuration file, MindVision libraries for Linux, macOS and Windows |
| `tools/TrainCNN` | Training source code for the digit classifier |
| `tools/para` | Classifier parameters |
| `tools/create-startup.sh` | Creates the autostart file on Linux |
| `tools/monitor.sh` | Linux script that watches the process; monitor.bat is the Windows version |
| [`CMakeLists.txt`](https://github.com/xinyang-go/SJTU-RM-CV-2019/blob/master/CMakeLists.txt) | Build configuration |

## Good to know

- Stated auto-aim performance: 120 fps, which is the camera's maximum, and a range of about 8 m with a 5 mm lens, depending on the surroundings.
- Auto-aim pairs light bars found by thresholding, then a CNN rejects false candidates and reads the digit. A priority order picks the target.
- The power rune code finds the hammer-shaped blade to hit, its armor plate and the center R mark. It rotates the aim point for the large rune, then applies a PID loop to the yaw and pitch offsets.
- Known limits: bright reflections or glare near a light bar can hide it, and background is sometimes classified as an armor plate. Several thresholds are combined, which only partly helps.
- The mode for spinning robots only handles targets that spin in place, and the operator must aim at the spin center by hand. The authors say it had little value in matches.
- Serial output: byte 's', int16 yaw, int16 pitch, uint16 shoot delay, byte 'e'. Angles are degrees / 100 * 32767. The code fills a byte array, not the documented struct.
- Your embedded controller must send gimbal yaw and pitch, mode, an angle mark, an anti-spinning flag, enemy color and rune x/y offsets, with a newline ending each frame. The README gives no baud rate.
- For a sentry, the authors say to remove the power rune module and edit the main function. On Windows, extras such as autostart script generation are not supported.
- MIT license. The last change was in March 2021 and the code targets the 2019 season, so check the armor plate and power rune logic against current rules.

## Known problems and fixes

- **Is there a sample video to test the code without a robot?** Yes, the author added a download link to README.md. main.cpp can load a video file through VideoWrapper, for example PROJECT_DIR"/video/blue_big.avi". ([issue 3](https://github.com/xinyang-go/SJTU-RM-CV-2019/issues/3))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
