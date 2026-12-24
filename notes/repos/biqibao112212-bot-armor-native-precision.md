# Armor Native Precision v0.4.1: number 3 armor plate corner localization and predictor

<!-- source: https://github.com/biqibao112212-bot/armor-native-precision -->
<!-- section: vision/armor-detection -->
<!-- about: Simulator-tested corner localization and pose for the number 3 armor plate, with training code, weights, a TensorRT FP16 runtime and a C++ EKF predictor. -->

Auto-aim vision code that locates the number 3 armor plate in a 1440x1080 image, solves its pose, and predicts its motion with an 11-state EKF. Includes training code and weights. Tested only in a simulator. The README names no team or season.

[Repository](https://github.com/biqibao112212-bot/armor-native-precision) · Python · license: AGPL-3.0 · last change 2026-10-24

## What you need

- Images at native 1440x1080; the code crops or pads and never rescales
- Camera intrinsics, plus the camera attitude from the same exposure as each image
- NVIDIA GPU with TensorRT and CUDA for the FP16 runtime; timings were measured on a T4
- Python; tested packages are in `requirements-tested.txt` and `requirements-tested-glyph.txt`
- C++ toolchain for the prediction module (version not stated in the README)

## Build and run

1. Get the full package from the v0.4.1 GitHub release, or clone the repository. The v0.3 weights are ordinary files in `weights/number3-glyph-v3/`, not LFS pointers.
2. For v0.3 reference inference, use `scripts/infer_glyph.py` with camera intrinsics and same-exposure camera attitude. The exact command is in `TRAINING_GLYPH.md`.
3. Compare your output with the sample images, camera parameters and inference results in `examples/glyph-v3/`.
4. For the faster TensorRT/FP16 runtime, follow `docs/runtime-fp16.md`. The v0.4.0-rc1 release holds the models, ONNX files and T4 engines.
5. Build the C++ predictor separately by following `prediction/README.md`. It also has a Python streaming interface and a 2112-frame example input with outputs to check against.

## Where things are

| Path | What is there |
|---|---|
| `prediction/README.md` | How to build and use the C++ predictor |
| `docs/runtime-fp16.md` | TensorRT/FP16 runtime: deployment and limits |
| `docs/dense-temporal.md` | New high-frame-rate data and baseline comparison |
| `scripts/infer_glyph.py` | Inference script for the v0.3 16-point model |
| [`TRAINING_GLYPH.md`](https://github.com/biqibao112212-bot/armor-native-precision/blob/main/TRAINING_GLYPH.md) | Training and inference commands |
| [`MODEL_CARD_GLYPH.md`](https://github.com/biqibao112212-bot/armor-native-precision/blob/main/MODEL_CARD_GLYPH.md) | Description of the 16-point model |
| [`EVALUATION_GLYPH.md`](https://github.com/biqibao112212-bot/armor-native-precision/blob/main/EVALUATION_GLYPH.md) | Full v0.3 recognition results |
| [`TEMPORAL_GLYPH.md`](https://github.com/biqibao112212-bot/armor-native-precision/blob/main/TEMPORAL_GLYPH.md) | Continuous motion and prediction results |
| [`METHODS.md`](https://github.com/biqibao112212-bot/armor-native-precision/blob/main/METHODS.md) | Method and references |
| `weights/number3-glyph-v3/` | Coarse detector, fine localizer, large-target fallback and training checkpoints |
| `examples/glyph-v3/` | Sample images, camera parameters and inference output |
| [`THIRD_PARTY_NOTICES.md`](https://github.com/biqibao112212-bot/armor-native-precision/blob/main/THIRD_PARTY_NOTICES.md) | Sources of third-party material |

## Good to know

- Pipeline: YOLO-feature coarse detection, native-pixel crop, 4 light-bar ends plus 12 digit outline points, then a joint pose solve that assumes a level chassis and a fixed 15 degree plate angle.
- v0.3 at 3-5 m, simulator: 422 of 423 targets valid; 95% of errors under 0.148 px (corner), 3.57 cm (depth) and 0.835 cm (lateral). The Shenzhen University baseline model had 1.502 px, 31.03 cm and 7.268 cm.
- The 0.148 px figure is for corners reprojected from the solved pose, not for the raw network output.
- v0.4.1 on newer 3-5 m data: 9685 of 9739 valid; P95 0.1317 px, 3.072 cm depth, 0.150 cm lateral. Recognition on a T4 averages 7.391 ms (P95 8.971 ms); the predictor averages 0.857 ms on CPU. The two were not timed together.
- Prediction 100 ms ahead, on six development sequences: lateral P95 is 6.91 cm for translation, 0.24 cm for spinning and 8.47 cm for both. Direction changes and longer horizons still give large errors.
- Not validated: real cameras, real motion blur, Orin NX, INT8, or any plate number other than 3.
- v0.3 test limits: level chassis, no camera roll, plate-center height difference within 40 cm. Coverage drops within 1 m (213 of 228), and depth P95 reaches 11.26 cm at 7-8 m.
- The unoptimized v0.3 code is slow: median 252 ms per full image on a T4. The v0.4.0-rc1 FP16 runtime had a 7.20 ms median, but 23 of 1536 frames took over 10 ms. Older v2 weights are in `weights/number3-roll0-v2/`.
- License is AGPL-3.0. The original images are not in the repository; the README says they stay on the training server. Check `DATASET.md` before planning to retrain.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
