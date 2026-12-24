# RoboVigor Python auto-aim library with armor plate image sets

<!-- source: https://github.com/RoboVigor/RV-AutoAim -->
<!-- section: vision/auto-aim -->
<!-- about: Known problems and fixes from the issue threads of RoboVigor/RV-AutoAim. -->

Python 3.7 library using OpenCV 3.4 and PyTorch to find light bars and armor plates, with weights, tests and Daheng camera support. A companion repo holds armor images, partly labeled, with occlusion and targets at 1.5 to 8 m.

[Repository](https://github.com/RoboVigor/RV-AutoAim) · Jupyter Notebook · RoboVigor · license: MIT (code repo only) · last change 2021-04-15

## Known problems and fixes

- **USART or CAN between the DJI Manifold and an STM32, and how to handle packet loss?** They used serial, as they found only serial ports on the Manifold. Frame: SOF 87 (8 bit), ID (4 bit), LEN n (4 bit), n uint16 values, CRC8, EOF 88 (8 bit). It ran, but issue 5 later reports heavy packet loss. ([issue 2](https://github.com/RoboVigor/RV-AutoAim/issues/2))
- **How did AutoAim v1 perform on the real robot?** Poorly, by the team's own account: heavy packet loss in the serial protocol, recognition accuracy that needed work, and inaccurate physical position calculation. Accuracy was the main target for v2. ([issue 5](https://github.com/RoboVigor/RV-AutoAim/issues/5))
- **What did the team plan to change after AutoAim v1?** Plans, not results: calibrate the camera and use solvePnP for armor position instead of incremental angle updates, use a camera with more exposure latitude so HSL color filtering works, and fix the dataset split seed so training runs can be compared. ([issue 11](https://github.com/RoboVigor/RV-AutoAim/issues/11))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
