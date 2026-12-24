# Three-week OpenCV starter handbook for RoboMaster vision recruits (HFUT)

<!-- source: https://github.com/0X5A0X480X52/hfut_rm_vision_training_materials -->
<!-- section: vision/tutorials -->
<!-- about: A 21-day OpenCV course for new vision members, with Python samples from image basics to calibration, PnP and markers. -->

A 58-page, 21-day self-study plan for new vision group members who already know basic Python and C++. Version 1.2.0, dated January 2026, from a repository named for HFUT RoboMaster vision training. It teaches general OpenCV, not armor plate or power rune detection.

[Chinese PDF](https://raw.githubusercontent.com/0X5A0X480X52/hfut_rm_vision_training_materials/main/OpenCV%20%E4%B8%89%E5%91%A8%E5%85%A5%E9%97%A8%E6%89%8B%E5%86%8C.pdf) · [Repo](https://github.com/0X5A0X480X52/hfut_rm_vision_training_materials) · 58 pages · HFUT RoboMaster vision group (Hefei University of Technology), inferred from the repository name · 2026

## Key points

- Each day has key concepts, links (mostly Chinese OpenCV docs and tutorials), a skills checklist and usually sample code. The code is mainly Python with Chinese comments, so most of it can be followed without reading Chinese.
- Working method: prove an algorithm in Python, then move key modules to C++. Python comes first for learning, but the group's final assessment requires C++. The handbook says C++ is usually 3 to 10 times faster on many frames.
- Week 1 covers image I/O, color spaces, geometric transforms, thresholding, morphology, filtering and video. It ends with a video-to-ASCII-art program, redone in C++ with more gray-level characters (the example uses 10).
- Week 2 covers edges, contours, HOG plus SVM digit classification and HSV color tracking. For C++ projects it recommends OpenCV's own SVM, because scikit-learn does not fit well with C++.
- Week 3 covers corners, descriptors, matching with RANSAC, calibration, PnP, stereo depth and ArUco/AprilTag markers.
- The Day 17 script compares brute-force and FLANN matching on ORB features. Defaults are 1500 features, a 0.75 ratio test and a 3-pixel RANSAC threshold, with an optional parameter grid search.
- The Day 19 PnP demo needs no camera: it projects a 0.2 m cube placed 1.5 m away, adds 1-pixel noise, then recovers pose and distance. It is a good first exercise before auto-aim ranging.
- The stereo script skips rectification and careful tuning, and the authors warn that its depth output can be very noisy. Treat it as a demonstration only.
- Final project: a live system that finds and tracks a printed or on-screen target, estimates its 3D pose, and reads its color and digits. It must work two ways: with ArUco/AprilTag markers, and with ORB/SIFT matching plus PnP.
- Code cautions: long lines are cut off at the page edge, so several scripts cannot be copied whole. The Day 15 script never imports os, and its bare output filename makes the folder-creation call fail. The Day 17 RANSAC helper can return two values where callers expect three, so sparse matches can crash it.

## Where to look

| Pages | Topic |
|---|---|
| 2-4 | Goals, Python-then-C++ approach, resources, three-week schedule |
| 4-7 | Folder layout, Git use and environment setup |
| 7-16 | Week 1: image basics, thresholding, morphology, filtering, video |
| 16-19 | Edge detection, contours and shape recognition |
| 19-22 | HOG and SVM digit classifier in scikit-learn and OpenCV |
| 22-25 | Color tracking, week 2 exercise and printable test target |
| 24-34 | Corner detectors and feature descriptors compared |
| 34-44 | Feature matching, ratio test, RANSAC and grid search script |
| 44-45 | Chessboard camera calibration |
| 45-49 | PnP pose estimation demo |
| 49-54 | Stereo disparity script and its limits |
| 54-55 | ArUco marker detection and pose |
| 55-57 | Final project requirements and suggested structure |
| 57-58 | Performance tips, troubleshooting and next steps |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
