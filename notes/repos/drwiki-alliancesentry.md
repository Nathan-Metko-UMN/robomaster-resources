# Alliance sentry vision: onboard-computer auto-aim code, NJUST, RM2019

<!-- source: https://github.com/DrWiki/AllianceSentry -->
<!-- section: vision/auto-aim -->
<!-- about: RM2019 sentry vision code from team Alliance (NJUST) with armor detection, number reading, power rune detection, Kalman prediction and trajectory solving; no build instructions. -->

Onboard-computer vision software for the 2019 sentry of team Alliance (Nanjing University of Science and Technology). It finds armor plates, reads their numbers, detects the large power rune, predicts target motion and solves trajectory and aim point. The README does not say how well it works or how finished it is.

[Repository](https://github.com/DrWiki/AllianceSentry) · C · Alliance (Nanjing University of Science and Technology) · 2019 · license: not stated · last change 2019-06-28

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/DrWiki/AllianceSentry/blob/master/README.md) | Chinese feature overview with block diagrams as pictures; names the main classes |
| [`CMakeLists.txt`](https://github.com/DrWiki/AllianceSentry/blob/master/CMakeLists.txt) | CMake build file; check here first for required libraries, since the README lists none |
| [`src/`](https://github.com/DrWiki/AllianceSentry/tree/master/src) | Source folder |
| [`include/`](https://github.com/DrWiki/AllianceSentry/tree/master/include) | Header folder |
| [`Alliance2019Sentry.sh`](https://github.com/DrWiki/AllianceSentry/blob/master/Alliance2019Sentry.sh) | Shell script named after the project; purpose not documented |
| [`sentry.sh`](https://github.com/DrWiki/AllianceSentry/blob/master/sentry.sh) | Second sentry shell script; purpose not documented |
| [`Serial.sh`](https://github.com/DrWiki/AllianceSentry/blob/master/Serial.sh) | Shell script, by its name related to the serial port; read before running |
| [`num/`](https://github.com/DrWiki/AllianceSentry/tree/master/num) | Undocumented; the name suggests armor number data |
| [`readme_src/`](https://github.com/DrWiki/AllianceSentry/tree/master/readme_src) | By its name, holds the README images |
| [`others/`](https://github.com/DrWiki/AllianceSentry/tree/master/others) | Undocumented extra files |
| [`unused/`](https://github.com/DrWiki/AllianceSentry/tree/master/unused) | By its name, code or files no longer in use |

## Good to know

- The README has no build, setup or run steps. It names no camera, computer, operating system, library versions or serial protocol. Expect to work these out from `CMakeLists.txt`, the shell scripts and the source.
- Armor detection uses vector geometry and linear matrix transforms. The README names the classes `ArmorFind`, `Armor` and `LEDbar`.
- Number reading runs after a plate is found: a perspective transform, then SVM and CNN classification. The README does not mention training data or accuracy.
- Large power rune detection combines contour analysis, moment analysis, K-order neighborhoods, and Euclidean and cosine distance.
- Target motion is handled with a state coordinate transform and a Kalman filter. The aim point comes from PnP pose solving plus analytic geometry, and trajectory from coordinate transforms and a planar model.
- Support tools include Zhang camera calibration, a variable plotter, contour analysis, code timing, parameter loading, and protection against serial or camera dropouts caused by vibration. Fourier analysis in the plotter is marked TODO.
- The README lists the same three classes for every feature, including power rune and trajectory, so it is not a reliable guide to where each function lives in the code.
- No measured results are given: no frame rate, detection range, hit rate or latency.
- No license is stated, so reuse terms are unclear; ask the authors before copying code. The last change was 2019-06-28, three days after the repository was created.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
