# Simple power rune detection and prediction exercise in C++ with OpenCV (2021)

<!-- source: https://github.com/0x504B0304/RoboMaster-simulation-exercise -->
<!-- section: vision/energy-rune -->
<!-- about: C++ and OpenCV learning exercise that finds the target blade of a simulated power rune and predicts its motion by fitting the speed phase with a Huber loss. -->

Learning exercise by a single GitHub user, team not stated. It finds the unhit blade of a simulated, rotating power rune, then fits the sinusoidal speed curve to predict and track the blade center. The author says it is not developed enough for real use.

[Repository](https://github.com/0x504B0304/RoboMaster-simulation-exercise) · C++ · license: not stated · last change 2021-08-07

## What you need

- OpenCV (version not given)
- Eigen (version not given)
- CMake and make
- C++ compiler

## Build and run

1. Install OpenCV and Eigen first; the README assumes both are present.
2. In the `build` directory run `cmake ..` and then `make`.
3. To use the class in your own code, create a `WindMillDetection` object with start time, omega, a, b and fai (the phase).
4. For each frame call `SetFrame(frame)`, then `Process(nowtime, method)`. Only one fitting method exists: gradient descent with a Huber loss.
5. Call `GetImage(which)` for intermediate or result images, and `GetShowMat(now)` for the processed result at the current time.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/0x504B0304/RoboMaster-simulation-exercise/blob/main/README.md) | Chinese explanation of the detection steps, the fitting math and the approaches that failed |
| [`include/`](https://github.com/0x504B0304/RoboMaster-simulation-exercise/tree/main/include) | Folder name suggests C++ headers; contents not listed |
| [`src/`](https://github.com/0x504B0304/RoboMaster-simulation-exercise/tree/main/src) | Folder name suggests C++ sources; contents not listed |
| [`image/`](https://github.com/0x504B0304/RoboMaster-simulation-exercise/tree/main/image) | Folder name suggests images; contents not listed |
| [`CMakeLists.txt`](https://github.com/0x504B0304/RoboMaster-simulation-exercise/blob/main/CMakeLists.txt) | CMake build file |
| [`build/`](https://github.com/0x504B0304/RoboMaster-simulation-exercise/tree/main/build) | Directory in which to run the build commands |
| PDF file in the top level (Chinese file name) | Tutorial; its title calls it long-winded but simple |

## Good to know

- Rune center: grayscale, threshold, `findContours`, `minAreaRect`, then take the smallest rectangle, which is the R mark. This relies on a black background and red lights.
- Target blade: flood fill the background from the top-left corner to isolate enclosed regions, dilate to close the narrow gap between two same-shaped regions that would be confused, then filter rectangles by area or aspect ratio.
- Fitting the accumulated angle worked in a Python simulation but was dropped: real measurements only give angles from 0 to 2 pi, and the accumulated angle grows without limit.
- The final version fits angular speed from frame differences. Very short time steps amplify noise into outliers, which the Huber loss reduces; longer steps give a cleaner but less exact speed.
- Samples sit in a fixed-size queue, and fitting starts only after a minimum count. Each update runs 10 iterations. The README does not give the queue size, minimum count, Huber delta or learning rate.
- Only the speed phase and the starting angle are estimated. The starting angle is re-estimated continuously, with exponential smoothing, because noise accumulates. Omega, a and b are passed in as known values, so unknown values would need added fitting.
- Angle differences across the 0 / 2 pi boundary are corrected explicitly, both for speed and for the starting angle.
- The README describes no camera input, distance estimate, trajectory compensation or gimbal control, and gives no accuracy or frame-rate figures.
- The README does not name the program to start after the build. No license is stated. Created and last changed on 2021-08-07.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
