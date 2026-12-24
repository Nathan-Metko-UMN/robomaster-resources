# Code tour: armor-ulm: YOLO26 armor plate detector with four corners, Dream Chaser (BIT)

<!-- source: https://github.com/zz17360039377-sys/armor-ulm -->
<!-- section: vision/armor-detection -->
<!-- about: Modified Ultralytics YOLO26 framework that detects armor plates and outputs box, 7 robot classes, red/blue/gray color and 4 corner points in one pass. -->

Python/PyTorch training framework: a modified Ultralytics tree that finds armor plates and returns box, robot class, color and 4 corner points in one pass. Runs from `.pt` or `.onnx`. It is a detector only: the shown source has no industrial camera driver, 3D pose or gimbal code. The custom head's Python was not in the shown files.

[Repository](https://github.com/zz17360039377-sys/armor-ulm) · DreamChaser (Beijing Institute of Technology) · license: AGPL-3.0 · commit `9559111` of 2026-11-09 · [README notes](../repos/zz17360039377-sys-armor-ulm.md)

## How it runs

1. Labels: per README.md, each line is color id, vehicle id, `cx cy w h`, then 4 x `(x, y, v)`, so 18 values. The color id comes first, unlike standard YOLO pose labels. See `docs/dataset-format.md`.
2. Dataset: `build_yolo_dataset()` in `ultralytics-ulm/data/build.py` picks a dataset class from `cfg.task` and turns on augmentation only when `mode == "train"`. `InfiniteDataLoader` reuses its workers between epochs.
3. Network: `ultralytics-ulm/cfg/models/26/yolo26n-armor-dual-pose.yaml` (also `s`, `m`) defines a YOLO26 backbone and neck. Layers 16, 19 and 22 (P3, P4, P5) feed `DualPoseHead` with `nc: 7`, `nc_color: 3`, `kpt_shape: [4, 3]`.
4. Training: comments in the same YAML files name `tools/train/train_dual_pose.py` as the entry, starting from `yolo26x-pose.pt` or `yolo26n-pose.pt`, with `DualPoseLoss` (6 loss terms including `color_loss`) and `DualPoseValidator`.
5. Input at inference: `BasePredictor.pre_transform()` and `preprocess()` in `ultralytics-ulm/engine/predictor.py` letterbox the frame, change BGR to RGB and HWC to CHW, and divide by 255.
6. Forward pass: `BasePredictor.inference()` in `ultralytics-ulm/engine/predictor.py` calls the model, which is wrapped by `AutoBackend` from `ultralytics-ulm/nn/`.
7. Raw output (README.md, `docs/output-decode.md`): `(B, 26, A)`. Channels 0:4 box, 4:11 class, 11:23 corners, 23:26 color. `A` is 8400 at 640 px and 3549 at 416 px. Boxes and corners are already decoded to input pixels.
8. Post-processing: the YAML sets `end2end: False`, the classic NMS path, so candidates still need NMS. `BasePredictor.postprocess()` in `ultralytics-ulm/engine/predictor.py` only returns its input. The dual-pose override was not shown.
9. Optional tracking: `BYTETracker` in `ultralytics-ulm/trackers/byte_tracker.py` or another tracker in that folder links boxes between frames with a Kalman filter in image space. Settings are in `ultralytics-ulm/cfg/trackers/*.yaml`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/zz17360039377-sys/armor-ulm/blob/9559111f36d01702ded3ec411cad31536109b5b3/README.md) | Input and output tensor layout, label line format, credits and license. In Chinese. |
| [`docs/output-decode.md`](https://github.com/zz17360039377-sys/armor-ulm/blob/9559111f36d01702ded3ec411cad31536109b5b3/docs/output-decode.md) | Full output decoding guide linked from the README (contents not shown for this tour). |
| [`docs/dataset-format.md`](https://github.com/zz17360039377-sys/armor-ulm/blob/9559111f36d01702ded3ec411cad31536109b5b3/docs/dataset-format.md) | Full label format guide linked from the README (contents not shown for this tour). |
| [`examples/sample_data/labels/train/`](https://github.com/zz17360039377-sys/armor-ulm/tree/9559111f36d01702ded3ec411cad31536109b5b3/examples/sample_data/labels/train) | Five sample label files to check your own converter against. |
| [`ultralytics-ulm/cfg/models/26/yolo26n-armor-dual-pose.yaml`](https://github.com/zz17360039377-sys/armor-ulm/blob/9559111f36d01702ded3ec411cad31536109b5b3/ultralytics-ulm/cfg/models/26/yolo26n-armor-dual-pose.yaml) | Smallest armor model shown: class count, color count, corner order, layers and `DualPoseHead`. |
| [`ultralytics-ulm/cfg/models/26/`](https://github.com/zz17360039377-sys/armor-ulm/tree/9559111f36d01702ded3ec411cad31536109b5b3/ultralytics-ulm/cfg/models/26) | All YOLO26 model files, including `yolo26s-armor-dual-pose.yaml` and `yolo26m-armor-dual-pose.yaml`. |
| [`ultralytics-ulm/nn/`](https://github.com/zz17360039377-sys/armor-ulm/tree/9559111f36d01702ded3ec411cad31536109b5b3/ultralytics-ulm/nn) | Model building, `AutoBackend` and the `modules/` folder. Start here when searching for `DualPoseHead`, `D3C2f` and `RepDown`. |
| [`ultralytics-ulm/models/yolo/pose/`](https://github.com/zz17360039377-sys/armor-ulm/tree/9559111f36d01702ded3ec411cad31536109b5b3/ultralytics-ulm/models/yolo/pose) | Pose task code (4 files, not shown). Compare with stock Ultralytics when looking for dual-pose changes. |
| [`ultralytics-ulm/data/build.py`](https://github.com/zz17360039377-sys/armor-ulm/blob/9559111f36d01702ded3ec411cad31536109b5b3/ultralytics-ulm/data/build.py) | Dataset selection, data loaders and inference sources (image, video, stream, screen, tensor). |
| [`ultralytics-ulm/engine/predictor.py`](https://github.com/zz17360039377-sys/armor-ulm/blob/9559111f36d01702ded3ec411cad31536109b5b3/ultralytics-ulm/engine/predictor.py) | `BasePredictor`: letterbox, normalization, inference loop, saving and display. |
| [`ultralytics-ulm/cfg/trackers/`](https://github.com/zz17360039377-sys/armor-ulm/tree/9559111f36d01702ded3ec411cad31536109b5b3/ultralytics-ulm/cfg/trackers) | Six tracker configs: `botsort`, `bytetrack`, `deepocsort`, `fasttrack`, `ocsort`, `tracktrack`. |
| [`ultralytics-ulm/trackers/byte_tracker.py`](https://github.com/zz17360039377-sys/armor-ulm/blob/9559111f36d01702ded3ec411cad31536109b5b3/ultralytics-ulm/trackers/byte_tracker.py) | `STrack` and `BYTETracker`, the base that `BOTSORT` and `FASTTracker` extend. |
| [`ultralytics-ulm/trackers/utils/`](https://github.com/zz17360039377-sys/armor-ulm/tree/9559111f36d01702ded3ec411cad31536109b5b3/ultralytics-ulm/trackers/utils) | Kalman filters, matching, camera motion compensation (`gmc.py`) and appearance features (`reid.py`). |
| [`ultralytics-ulm/utils/export/`](https://github.com/zz17360039377-sys/armor-ulm/tree/9559111f36d01702ded3ec411cad31536109b5b3/ultralytics-ulm/utils/export) | Model export code (19 files, not shown). |
| ultralytics-ulm/solutions/, ultralytics-ulm/models/sam/ | General Ultralytics features such as email alarms, image search and SAM. Not needed for armor plates; skip on first read. |

## To run it on your robot

- Package name: the code imports `ultralytics.*`, but the folder is `ultralytics-ulm`. Make it importable as `ultralytics`, and make sure a pip-installed stock copy is not loaded instead.
- Camera: `check_source()` in `ultralytics-ulm/data/build.py` takes a USB camera index, stream URL, file or NumPy image. No industrial camera SDK appears in the shown source; pass its frames as BGR `uint8` arrays.
- Class ids (`*-armor-dual-pose.yaml`): 0 sentry, 1 to 4 robot numbers, 5 outpost, 6 base. Color ids: 0 red, 1 blue, 2 gray (dead). Map these to your own enums, or change `nc` and `nc_color` and retrain.
- Corner order is left-top, left-bottom, right-bottom, right-top (`kpt_shape` comment in the model YAML). Order your 3D armor points the same way before running PnP. No PnP code or camera parameters appear in the shown source.
- Your own `.onnx` decoder: feed fp32 `1x3xHxW` RGB, divided by 255, letterboxed with gray 114 (dynamic H/W, opset 17). Then filter by confidence, run NMS, and undo the letterbox scale and offset to get camera pixels.
- Color channels 23:26 are sigmoid values from `.pt` but raw logits from `.onnx` (README.md). Apply sigmoid in the ONNX path before using a threshold. Class and corner visibility channels already have sigmoid applied.
- Model size: the YAML comments say the file name sets the scale. Width factors are `n` 0.25, `s` 0.50, `m` 1.00, `l` 1.00, `x` 1.50. Only the `n`, `s` and `m` armor files were shown. Choose by the speed of your onboard computer.
- Trackers (`cfg/trackers/*.yaml`): `track_buffer: 30` counts frames and the Kalman step is `dt = 1.0` frame, so retune for your frame rate. Camera motion compensation (`gmc_method`) is on in `botsort` and `tracktrack`, `none` in `deepocsort`.

## Worth reusing

- The 26-channel output layout and ONNX input rules in README.md: enough to write a C++ decoder without this Python tree. Needs an exported `.onnx` file.
- `yolo26n-armor-dual-pose.yaml` as a template for a model with separate class and color branches. Needs this repo's `DualPoseHead` and `DualPoseLoss`.
- The label format with separate color and vehicle ids, plus the sample labels: useful as a common format when merging armor datasets.
- `trackers/utils/kalman_filter.py`: `KalmanFilterXYAH` and `KalmanFilterXYWH` for boxes in image space. Depends only on NumPy.
- `trackers/utils/gmc.py`: `GMC` estimates a 2x3 camera motion warp between frames. Depends on OpenCV, NumPy and the Ultralytics `LOGGER`.

## Watch out

- The YAML comments point to `tools/train/train_dual_pose.py`, but the file listing has no `tools/` folder. Expect to write your own training script unless you find it elsewhere.
- The README credits YOLO-ULM blocks `D3C2f` and `RepDown`, but the three armor YAML files shown (`n`, `s`, `m`) use only standard `C3k2` and `Conv` layers. Check which config the released weights use.
- The README promises weights, but the listing used for this tour shows no weights folder. Confirm the `.pt` and `.onnx` files are in the repo before planning around them.
- Most of the tree is general Ultralytics code. Only 33 of 245 text files were read here, and `DualPoseHead`, `DualPoseLoss` and `DualPoseValidator` were seen only as names in YAML comments and layers.
- The README gives no accuracy or speed figures and says comparisons with other teams' weights are not published. Test on your own footage and hardware.
- `get_dists()` in `byte_tracker.py` matches on box overlap and score only, and `STrack.update()` overwrites `cls`. One track id can move between robot classes, and `STrack` stores no color.
- `trackers/utils/matching.py` calls `check_requirements("lap>=0.5.12")` at import if `lap` is missing. Install `lap` before going offline at a competition.
- License is AGPL-3.0 for code and weights; the README says closed commercial use needs an Ultralytics Enterprise License. Part of the data was labeled with Shenzhen University RobotPilots weights.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
