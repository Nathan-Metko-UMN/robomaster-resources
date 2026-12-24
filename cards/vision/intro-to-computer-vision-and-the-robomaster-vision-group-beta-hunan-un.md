# Intro to Computer Vision and the RoboMaster Vision Group (beta), Hunan University YueLu, 2022

<!-- source: https://github.com/pym96/MA_training -->
<!-- section: vision/tutorials -->
<!-- about: Broad 2022 vision handbook from Hunan University's YueLu team: cameras, OpenCV, neural detection, filtering, PnP and armor plate detection for new members. -->

A 327-page beginner handbook by the 2022 vision group of Hunan University's YueLu team, covering vision tasks per robot, tools, hardware, algorithms and auto-aim. It uses 2022 rules (rail sentry, old rune and ore exchange), so check rule values against the current manual.

[Chinese PDF](https://raw.githubusercontent.com/pym96/MA_training/main/%E4%BA%86%E8%A7%A3CV%E5%92%8CRoboMaster%E8%A7%86%E8%A7%89%E7%BB%84%20%EF%BC%88beta%EF%BC%89.pdf) · [Repo](https://github.com/pym96/MA_training) · 327 pages · YueLu, Hunan University · 2022

## Key points

- Why prediction is needed: image processing, communication, motor motion, feeding and projectile flight add up to as much as 0.5-0.7 s. Infantry average 2-3 m/s and can reach 6 m/s, so aiming at the detected position misses.
- Lens choice: wide-angle or 6 mm for infantry in close fights, 8 mm or 12 mm for infantry shooting the power rune from 7 m. A sentry can pair a wide lens for search with a short-to-medium one for precise aiming.
- Camera setup: industrial cameras are preferred because the vendor SDK exposes many settings. Classic light-bar detection needs low exposure, since overexposed bars turn white and lose their color.
- Camera wiring: use a USB plug that screws to the camera, and stop streaming before unplugging. The author's Hikvision camera often showed a red error light after unstable connections.
- Compute: the team ran classic detection on a NUC11 with an i5-1135G7 at 250-350 fps on full frames, and faster with a region of interest. The author advises at least an i5 if buying a NUC11.
- Classic armor plate pipeline: subtract color channels, threshold, dilate, fit contours, then pair light bars. HSV generally separates color better than RGB. A contour simplified to more than about 10 points is probably not a light bar.
- Bar pairing alone gives false plates on slopes, with adjacent robots, or with a spinning robot at 45 degrees. The fix is to warp the area between the bars to a front view and classify the number by hand-made rules, SVM or a LeNet-style CNN.
- Neural detection: the team used NanoDet-m the season before and trained it on an old PC with a GTX 1080 Ti. The author warns that the official 2019 dataset comes from bright, mostly overhead broadcast views, and names other teams' datasets.
- Prediction options are compared from simple velocity differencing to EKF, UKF, particle filters, IMM and RNNs. SolvePnP jitter makes frame differences noisy, and second differences for acceleration are worse.
- Dart guidance: darts reach 18 m/s and the outpost is only about 16.3 m from the launcher, so onboard vision must be small and fast. Most teams then flew open loop. OpenMV is suggested for darts, and the very small K210 is also described.
- Limits: the author lists gaps, including KCF tracking, dual-spectrum cameras and the control view of adaptive filters. This note is based on text up to about page 264; later topics come from the table of contents only.
- Reuse: page 2 says the text is under a CC attribution license and its repository under MIT, while third-party images remain with their owners. The source repository is HNUYueLuRM/vision_tutorial on GitHub.

## Where to look

| Pages | Topic |
|---|---|
| 5-9 | Table of contents |
| 13-23 | What vision does for each robot, 2022 rules |
| 24-29 | Ubuntu, IDEs, Git, Docker and other tools |
| 30-40 | Cameras, lenses, exposure, sensors, pixel formats, cabling |
| 40-44 | Onboard computers and small AI boards |
| 45-55 | IMU, LiDAR, depth cameras, serial and CAN |
| 56-67 | Image basics and OpenCV modules |
| 68-90 | Neural network training and CNN basics |
| 91-149 | Object detection: R-CNN, YOLO, losses, attention, anchor-free, DETR |
| 150-164 | Filters, Kalman family and motion prediction |
| 165-177 | Image filtering and target tracking |
| 178-237 | Adaptive thresholds and feature points: HOG, SIFT, SURF, ORB |
| 238-249 | Coordinate transforms, camera model, calibration, PnP, point clouds |
| 250-260 | Classic armor plate detection and number classification |
| 261-264 | Neural armor plate detection: models, datasets, training setup |
| 265-327 | Per contents list: auto-aim framework, radar station, dart guidance, skills to learn |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
