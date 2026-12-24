# Illini RoboMaster 2020 vision code: neural network training and detection demo

<!-- source: https://github.com/illini-robomaster/iRM_Autonomy_2020 -->
<!-- section: vision/deployment -->
<!-- about: Known problems and fixes from the issue threads of illini-robomaster/iRM_Autonomy_2020. -->

Python and Jupyter code with a CMake build. The dnn folder has a training script, detection demo, mAP calculation and a synthetic segmentation test. README covers build and tests only and does not say what is detected.

[Repository](https://github.com/illini-robomaster/iRM_Autonomy_2020) · Jupyter Notebook · Illini RoboMaster (University of Illinois Urbana-Champaign) · 2020 · license: not stated · last change 2021-12-31

## Known problems and fixes

- **CMake on WSL1, Ubuntu 20.04: "Could NOT find Python3 (missing: Python3_INCLUDE_DIRS Development)", found 3.8.5** The Python development headers were missing. Fixed with: sudo apt-get install python3-dev ([issue 46](https://github.com/illini-robomaster/iRM_Autonomy_2020/issues/46))
- **Converted DJI ROCO dataset looks wrong in the visualizer** The converter seems fine; some source labels are wrong, e.g. AllianceVsArtisans_BO2_2_0.xml in the Central China set. Watcher and base classes also have too few samples, so a model would classify them as Car. Issue still open: check labels and class balance before training. ([issue 44](https://github.com/illini-robomaster/iRM_Autonomy_2020/issues/44))
- **LCM logger test hangs in WSL and fails in the macOS CI build** The team put it down to the GitHub CI server blocking the socket connection. Addressed in commit cef5cbe; related PR #27 was merged. The thread does not separately explain or confirm a fix for the WSL hang. ([issue 26](https://github.com/illini-robomaster/iRM_Autonomy_2020/issues/26))
- **How to keep very ambiguous, occluded samples in DJI ROCO from hurting training?** ROCO boxes have an optional "difficulty" field that indicates occlusion level. The team proposed using it to build an invalid mask so the network does not learn from very ambiguous samples. Closed by #43. ([issue 34](https://github.com/illini-robomaster/iRM_Autonomy_2020/issues/34))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
