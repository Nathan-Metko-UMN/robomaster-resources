# Neural network optimization and motion prediction slides, HIT Weihai HERO, RMUL 2022

<!-- source: https://github.com/QHaoooLG/Robomaster_QIQI -->
<!-- section: vision/auto-aim -->
<!-- about: HERO team slides on a four-corner YOLOX armor plate detector, OpenVINO deployment, and an adaptive Singer-model tracker for hero auto-aim. -->

Slides from a February 2022 sharing session by team HERO of Harbin Institute of Technology, Weihai. Part one covers a four-corner armor plate detector based on YOLOX; part two covers Singer-model target tracking for hero auto-aim. The talk is from 2022, so check newer tools before copying the deployment steps.

[Chinese PDF](https://raw.githubusercontent.com/QHaoooLG/Robomaster_QIQI/resource/%E7%A5%9E%E7%BB%8F%E7%BD%91%E7%BB%9C%E4%BC%98%E5%8C%96%E4%B8%8E%E8%BF%90%E5%8A%A8%E9%A2%84%E6%B5%8B%E7%AE%97%E6%B3%95PPT.pdf) · [Repo](https://github.com/QHaoooLG/Robomaster_QIQI) · 33 pages · HERO, Harbin Institute of Technology, Weihai · 2022

## Key points

- The detector modifies YOLOX to predict the four corners of an armor plate instead of an x, y, w, h box. Corners capture rotation and distortion, but training is harder and special labels are needed.
- Claimed gains over classical vision: no on-site tuning, fewer false and missed detections, and it still finds plates with one light bar hidden, plates partly out of frame, and gray plates.
- On speed, the team says small detectors can be as little as 980K (NanoDet, INT8) and pass 100 FPS on the integrated GPU of a NUC11.
- Corner loss is the summed distance between predicted and labeled corners, not IoU, because quadrilateral IoU is hard to compute and does not track prediction quality well.
- IoU is still used to match predictions to labels during training. The steps: check for a concave shape, fix corner order if the diagonals do not cross properly, then compute IoU.
- Quadrilateral area comes from vector cross products, batched with PyTorch's .det(). Overlap uses Sutherland-Hodgman polygon clipping, for which the team points to an open-source PyTorch version.
- The number of positive samples per target is dynamic: take the 10 closest predictions and sum their IoU with the label. Changing 10 to anything from 5 to 15 made almost no difference.
- Deployment path: PyTorch to ONNX, Model Optimizer to IR files, optional INT8 quantization with POT, then C++ inference in OpenVINO. Channel swap and normalization can be built into the model with Model Optimizer flags.
- Last season's curve-fitting predictor responded fast but was noisy and shook the robot; adding a filter caused lag. Shaking on large bumpy road areas pushed the team to a maneuvering-target tracker.
- The new filter is a Singer model with an adaptive, non-zero mean acceleration (the "current" model). Acceleration is assumed to follow a modified Rayleigh distribution, so its variance is set by the current mean. Transition, input and noise matrices are given.
- Fire logic: the tracker continues only if timestamps, several consecutive frames and position thresholds agree, otherwise it resets. Firing also needs a real-time check on embedded control and a plausible result.
- The slides give no measured hit rates, tracking errors or tuned filter values, and the ballistics part only says that horizontal air drag is considered when computing flight time.

## Where to look

| Pages | Topic |
|---|---|
| 6-7 | Detector structure and advantages over classical vision |
| 9-11 | YOLOX base, four-corner model and its loss |
| 12-13 | Label assignment and dynamic sample count |
| 14-16 | Computing IoU for arbitrary quadrilaterals |
| 18 | OpenVINO, NCNN and TensorRT compared |
| 19-22 | OpenVINO export, quantization and inference steps |
| 24-27 | Hero auto-aim problems and choice of tracker |
| 28-29 | Singer model equations and noise matrix |
| 30 | Adaptive current-model equations |
| 31-32 | Ballistics and fire decision flowchart |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
