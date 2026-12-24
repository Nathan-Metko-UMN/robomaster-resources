# Code tour: tech_core_estimate_demo: engineer exchange target pose, PnX (HKUST Guangzhou), 2026

<!-- source: https://github.com/PnX-HKUSTGZ/tech_core_estimate_demo -->
<!-- section: vision/engineer-vision -->
<!-- about: Python tools to render, train and run a 12-keypoint detector that gives the engineer separate poses for the exchange housing and its moving pillar. -->

Python 3.10 toolkit for a PC or onboard computer that finds the exchange target (tech core) in an image and solves separate poses for its housing and moving pillar. It covers Blender rendering, dataset building, training and OpenVINO inference. The shown code has no camera, ROS or robot link.

[Repository](https://github.com/PnX-HKUSTGZ/tech_core_estimate_demo) · PnX (Hong Kong University of Science and Technology, Guangzhou) · 2026 · license: not stated · commit `342084f` of 2026-10-10

## How it runs

1. Setup: `setup_env.sh` builds the root `.venv` from `uv.lock`. `src/nn/__main__.py` provides the `rm-nn` command and maps subcommands such as `yolo train` and `hrnet export` to modules.
2. Render: `src/blender/pipeline/ops.py` fixes the camera, sets lights, then randomizes target rotation, distance, offset and pillar slide per frame. Settings: `src/blender/configs/example.yaml`. The main script, `render_dataset.py`, is not shown.
3. Compose: `src/blender/pipeline/compose_dataset.py` pastes 1 to 2 rendered targets on backgrounds of similar brightness, lowers visibility of covered keypoints, and writes YOLO Pose labels and `dataset.yaml`.
4. Augment (optional): `src/dataset_augment/engine.py` checks all inputs, writes changed copies in worker processes, verifies hashes, then renames the finished folder into place.
5. Convert labels: `src/nn/yolo/pose2detect.py` strips keypoints for the box detector. `src/nn/hrnet/data/convert_yolo_to_coco.py` (not shown) makes COCO files for LiteHRNet.
6. Train and export: `src/nn/yolo/train/train.py` and `src/nn/hrnet/tools/train.py` read the configs. The two `export_openvino.py` scripts produce the models. These four scripts are not shown.
7. Detect: `OpenVINORecognizer.predict` in `src/perception/recognition.py` letterboxes a BGR image, runs YOLO, and keeps only class 1 (`exchange`) boxes scoring at least 0.30.
8. Keypoints: `_predict_keypoints` in the same file warps each box to 256x256, runs LiteHRNet, and `_decode` turns 12 heatmap peaks into original-image pixels and raw scores.
9. Pose: `PoseEstimator.estimate` in `src/perception/pose.py` fits 7 station (housing) points and 5 pillar points separately, using RANSAC and then `SOLVEPNP_SQPNP`. It rejects fits over 5 px mean inlier error.
10. Output: `PoseResult` in `src/perception/types.py` holds two `BodyPose` objects: a 4x4 camera-from-body transform in metres, or `None` with a `failure_reason`.

## Read in this order

| File | What is there |
|---|---|
| [`Readme.md`](https://github.com/PnX-HKUSTGZ/tech_core_estimate_demo/blob/342084fe6d9ca6ec8d497a5329411d30bc6b7f68/Readme.md) | Module list and environment setup commands (Chinese) |
| [`src/perception/types.py`](https://github.com/PnX-HKUSTGZ/tech_core_estimate_demo/blob/342084fe6d9ca6ec8d497a5329411d30bc6b7f68/src/perception/types.py) | The 12 keypoint names in order, plus `KeypointDetection`, `BodyPose` and `PoseResult` |
| [`src/perception/recognition.py`](https://github.com/PnX-HKUSTGZ/tech_core_estimate_demo/blob/342084fe6d9ca6ec8d497a5329411d30bc6b7f68/src/perception/recognition.py) | `OpenVINORecognizer`: YOLO box, crop, LiteHRNet heatmaps, decoding |
| [`src/perception/pose.py`](https://github.com/PnX-HKUSTGZ/tech_core_estimate_demo/blob/342084fe6d9ca6ec8d497a5329411d30bc6b7f68/src/perception/pose.py) | 3D point tables in metres and `PoseEstimator` with all thresholds |
| [`examples/estimate_image.py`](https://github.com/PnX-HKUSTGZ/tech_core_estimate_demo/blob/342084fe6d9ca6ec8d497a5329411d30bc6b7f68/examples/estimate_image.py) | Example script for image pose estimation, judging by its name (source not shown) |
| [`scripts/download_perception_models.py`](https://github.com/PnX-HKUSTGZ/tech_core_estimate_demo/blob/342084fe6d9ca6ec8d497a5329411d30bc6b7f68/scripts/download_perception_models.py) | Weights download script (source not shown); see also `plan/perception_port/model_manifest.json` |
| [`src/nn/__main__.py`](https://github.com/PnX-HKUSTGZ/tech_core_estimate_demo/blob/342084fe6d9ca6ec8d497a5329411d30bc6b7f68/src/nn/__main__.py) | Table of every `rm-nn` subcommand and the module it runs |
| [`src/nn/yolo/configs/`](https://github.com/PnX-HKUSTGZ/tech_core_estimate_demo/tree/342084fe6d9ca6ec8d497a5329411d30bc6b7f68/src/nn/yolo/configs) | `train_detect.yaml`, `train_pose.yaml` and the two dataset templates |
| [`src/nn/hrnet/configs/`](https://github.com/PnX-HKUSTGZ/tech_core_estimate_demo/tree/342084fe6d9ca6ec8d497a5329411d30bc6b7f68/src/nn/hrnet/configs) | LiteHRNet-18 and LiteHRNet-30 training configs for the 12 keypoints |
| [`src/nn/hrnet/custom/`](https://github.com/PnX-HKUSTGZ/tech_core_estimate_demo/tree/342084fe6d9ca6ec8d497a5329411d30bc6b7f68/src/nn/hrnet/custom) | Custom visibility head and Albumentations wrapper used by both configs (source not shown) |
| [`src/blender/configs/example.yaml`](https://github.com/PnX-HKUSTGZ/tech_core_estimate_demo/blob/342084fe6d9ca6ec8d497a5329411d30bc6b7f68/src/blender/configs/example.yaml) | Render settings: camera, motion ranges, lights, keypoint positions, object names |
| [`src/blender/pipeline/ops.py`](https://github.com/PnX-HKUSTGZ/tech_core_estimate_demo/blob/342084fe6d9ca6ec8d497a5329411d30bc6b7f68/src/blender/pipeline/ops.py) | Per-frame scene operations; `build_ops` sets their order |
| [`src/blender/pipeline/compose_dataset.py`](https://github.com/PnX-HKUSTGZ/tech_core_estimate_demo/blob/342084fe6d9ca6ec8d497a5329411d30bc6b7f68/src/blender/pipeline/compose_dataset.py) | Rendered RGBA images to a YOLO Pose dataset |
| [`src/dataset_augment/`](https://github.com/PnX-HKUSTGZ/tech_core_estimate_demo/tree/342084fe6d9ca6ec8d497a5329411d30bc6b7f68/src/dataset_augment) | Standalone offline augmentation: `config.py`, `dataset.py`, `engine.py`, `cli.py` |
| [`src/nn/hrnet/experimental/`](https://github.com/PnX-HKUSTGZ/tech_core_estimate_demo/tree/342084fe6d9ca6ec8d497a5329411d30bc6b7f68/src/nn/hrnet/experimental) | Experimental RTMO, RTMPose, CSPNeXt and HRNet-W48 configs; most shown ones use server-specific paths |
| [`tests/`](https://github.com/PnX-HKUSTGZ/tech_core_estimate_demo/tree/342084fe6d9ca6ec8d497a5329411d30bc6b7f68/tests) | Tests for pose, recognition, augmentation and video resources (source not shown) |

## To run it on your robot

- Camera: pass your own 3x3 `camera_matrix` and distortion (4, 5, 8, 12 or 14 values) to `PoseEstimator.estimate` in `src/perception/pose.py`. With no distortion given, it assumes zero.
- Robot frame: results are camera-from-body, with OpenCV axes (right, down, forward). Add your own camera-to-arm transform; none is in the shown source.
- Target geometry: if the field part changes, pass `station_points` and `pillar_points` in metres to `PoseEstimator`, and update `targets` in `src/blender/configs/example.yaml` and `exchange.blend`.
- Axes differ: the pose point tables equal the Blender points with (x, y, z) = (Blender z - 0.112 m, Blender x, Blender y). Keep this mapping when editing either set.
- Compute device: `yolo_device` and `hrnet_device` in `OpenVINORecognizer` default to `CPU`. Use names that OpenVINO lists; CUDA aliases are rejected.
- Models: YOLO must be fixed-size float32 NCHW with Nx6 output (box, score, class). LiteHRNet must output 1x12xHxW. For an input other than 256x256, set `hrnet_input_size` too.
- Training data: set `HRNET_DATA_ROOT`, `HRNET_ANN_ROOT` and optionally `HRNET_LOAD_FROM` for LiteHRNet. Replace `<path-to-your-dataset>` in the YOLO dataset YAML files.
- Viewpoints: `example.yaml` renders 0.5 to 1.5 m, 60 degree horizontal FOV, 1280x720. Change `camera`, `render` and `object_transform` to match your lens and arm range.

## Worth reusing

- `src/perception`: image to two poses in three main files. Needs NumPy, OpenCV, OpenVINO and the two exported models.
- `PoseEstimator` in `src/perception/pose.py`: PnP with RANSAC, depth and error checks. Needs only NumPy, OpenCV and `types.py`. It expects the 12 fixed keypoint names.
- `src/dataset_augment`: repeatable YOLO detect or pose augmentation with audit files. Needs OpenCV, NumPy, PyYAML and the installed `tech-core-estimate-demo` package for a version lookup.
- `src/nn/yolo/pose2detect.py`: single-file YOLO Pose to detection label converter. Needs only PyYAML.
- `src/blender/pipeline/compose_dataset.py`: pastes RGBA renders on backgrounds with occlusion labels. Needs `schema.py`, OpenCV, NumPy and tqdm. Labels assume pillar and exchange classes.
- `src/blender/exchange.blend` with `example.yaml`: target model and light setup for synthetic images. Needs Blender 4.5.0.

## Watch out

- No license is stated for the repository. Read `THIRD_PARTY_NOTICES.md` (not shown) and ask the team before reusing code or weights.
- The 7 station points lie in one plane, and so do the 4 pillar corners without `ring`, so a pose can be ambiguous. `pose_uniqueness_verified` stays `False` in the shown code. Check poses before moving an arm.
- Each image is solved alone. The perception code has no tracking, smoothing or outlier check over time, so add these before closed-loop use.
- `predict` raises `ValueError` on bad model output, including one selected box with no area inside the image. Catch it in a live loop.
- Keypoint scores are raw heatmap peaks, not visibility probabilities. The 0.60 cut-off in `PoseEstimator` may need retuning after you retrain.
- Several `experimental/configs` files import `pillar_models`, which is not in the file tree, and most use fixed `/data/datasets/zguobd/...` paths. They will not run as they are.
- In `example.yaml`, the unquoted `off` key under `arc_lights` was saved as `false` in `plan/perception_port/render_config.yaml`. Setting `off: true` may do nothing; quote the key.
- `example.yaml` defaults to CPU Cycles with 512 samples per frame, which is heavy. GPU use needs `--gpu_uuid` and `CUDA_VISIBLE_DEVICES`. A comment says 50% slide skip, but `skip_prob` is 0.80.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
