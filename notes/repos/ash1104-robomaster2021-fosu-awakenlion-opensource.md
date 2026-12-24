# FOSU Awakenlion infantry auto-aim and power rune code (Foshan University, 2021)

<!-- source: https://github.com/Ash1104/RoboMaster2021-FOSU-AWAKENLION-OpenSource -->
<!-- section: vision/auto-aim -->
<!-- about: 2021 infantry vision code from Foshan University in C++ and OpenCV 3.4.1, with classical armor plate detection, aiming at spinning robots, and small and large power rune shooting. -->

C++ and OpenCV vision program for infantry robots by the Awakenlion team of Foshan University. It detects armor plates, aims at spinning robots and shoots the small and large power rune, all with classical image processing. The README explains the method but not the build.

[Repository](https://github.com/Ash1104/RoboMaster2021-FOSU-AWAKENLION-OpenSource) · C++ · Awakening Lion (Foshan University) · 2021 · license: Technical exchange between teams only; no commercial use (stated in README) · last change 2024-06-02

## What you need

- Intel NUC with i5 processor
- MindVision MV-UBS31GC industrial camera, 752 x 480, up to 108 FPS
- 4 mm fixed-focus lens
- Ubuntu 16.04
- Qt Creator 5.8.0
- OpenCV 3.4.1

## Where things are

| Path | What is there |
|---|---|
| [`main.cpp`](https://github.com/Ash1104/RoboMaster2021-FOSU-AWAKENLION-OpenSource/blob/master/main.cpp) | Program entry point |
| [`ArmorDetector/`](https://github.com/Ash1104/RoboMaster2021-FOSU-AWAKENLION-OpenSource/tree/master/ArmorDetector) | Armor plate detection and target detection |
| [`RuneDetector/`](https://github.com/Ash1104/RoboMaster2021-FOSU-AWAKENLION-OpenSource/tree/master/RuneDetector) | Power rune detection |
| [`AngleSolver/`](https://github.com/Ash1104/RoboMaster2021-FOSU-AWAKENLION-OpenSource/tree/master/AngleSolver) | PnP solver, gravity compensation and Bayesian velocity estimation |
| [`Preprocessing/`](https://github.com/Ash1104/RoboMaster2021-FOSU-AWAKENLION-OpenSource/tree/master/Preprocessing) | Image preprocessing |
| [`Serial/`](https://github.com/Ash1104/RoboMaster2021-FOSU-AWAKENLION-OpenSource/tree/master/Serial) | Communication code: protocol, data packing, infantry and referee information |
| [`Camera/`](https://github.com/Ash1104/RoboMaster2021-FOSU-AWAKENLION-OpenSource/tree/master/Camera) | MindVision camera API header and capture class |
| [`Settings/`](https://github.com/Ash1104/RoboMaster2021-FOSU-AWAKENLION-OpenSource/tree/master/Settings) | Main settings code |
| [`config_file/`](https://github.com/Ash1104/RoboMaster2021-FOSU-AWAKENLION-OpenSource/tree/master/config_file) | Configuration parameters |
| [`calibration/`](https://github.com/Ash1104/RoboMaster2021-FOSU-AWAKENLION-OpenSource/tree/master/calibration) | Camera calibration parameters |
| [`Gui/`](https://github.com/Ash1104/RoboMaster2021-FOSU-AWAKENLION-OpenSource/tree/master/Gui) | Debugging interface |
| [`FOSU_AWAKENLION_2021.pro`](https://github.com/Ash1104/RoboMaster2021-FOSU-AWAKENLION-OpenSource/blob/master/FOSU_AWAKENLION_2021.pro) | Qt project file; Visual Studio project files sit beside it |

## Good to know

- No build, calibration or start instructions are given. The top level has a Qt `.pro` file and Visual Studio `.sln` and `.vcxproj` files.
- Armor detection: weight the B, G, R channels 0.1, 0.2, 0.7, threshold at 0.6 x maximum gray + 0.4 x mean gray, filter contours into light bars, then pair bars by height, angle, spacing and aspect ratio.
- The team reports that armor detection keeps up with the 108 FPS camera when debug mode is off, so no region-of-interest cropping was added.
- Kalman filter prediction did not work well enough before competition. Against spinning robots the code shifts the aim point slightly ahead by a fixed method. It hit level-1 mecanum robots fairly well but does not adapt.
- Large power rune: the code fits the rune's phase in its sinusoidal speed cycle, then integrates speed over the total delay to get the lead angle. The team reports a fit in about 10 to 20 frames.
- When well tuned, the rune logic can try at most 3 shots within 2.5 s on one plate waiting to be activated. It uses initialization, moving, shooting and waiting states.
- Known problems: glowing light bars can look elliptical and fail the filters (shorter exposure helps only partly), and arena lights cause false detections. There is no number recognition on armor plates.
- For another robot, expect to replace the camera calibration, the configuration values and probably the serial protocol. A non-MindVision camera needs new capture code.
- The README allows technical exchange between teams only and forbids commercial use. No standard license is stated. The rune math PDF is in Chinese.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
