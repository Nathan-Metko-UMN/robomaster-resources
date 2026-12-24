# Southeast University 2018 auto-aim and digit-rune code for Jetson TX2

<!-- source: https://github.com/SEU-SuperNova-CVRA/Robomaster2018-SEU-OpenSource -->
<!-- section: vision/auto-aim -->
<!-- about: Known problems and fixes from the issue threads of SEU-SuperNova-CVRA/Robomaster2018-SEU-OpenSource. -->

Infantry and sentry vision in C++: light-bar armor matching within 3 m, PnP angle solver, and the 2018 nine-digit rune. SVM armor check and LeNet digit reader are switched off in the code; the LeNet config and singleton.hpp are missing.

[Repository](https://github.com/SEU-SuperNova-CVRA/Robomaster2018-SEU-OpenSource) · C · 3SE (Southeast University) · 2018 · license: MIT · last change 2019-04-04

## Known problems and fixes

- **qmake on Robomaster2018.pro fails because Pose/Predictor.cpp cannot be found** The file was never finished and is only a placeholder for later work. Comment out the Predictor.cpp line in the .pro file. The README in the Pose folder (in Chinese) says the same. ([issue 2](https://github.com/SEU-SuperNova-CVRA/Robomaster2018-SEU-OpenSource/issues/2))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
