# video_data_pipeline: video to YOLO dataset auto-labeling, PnX (HKUST Guangzhou), RM2026

<!-- source: https://github.com/PnX-HKUSTGZ/video_data_pipeline -->
<!-- section: vision/datasets -->
<!-- about: Python tool from PnX that turns match videos into pseudo-labeled YOLO detection or keypoint datasets, with example configs for the RM2026 engineer exchange station. -->

Python command-line tool by PnX that runs a pretrained YOLO or YOLO plus LiteHRNet model over match videos and writes pseudo-labeled detection or keypoint datasets. Example configs target the RM2026 engineer exchange station. It does not train models. Dataset generation, validation and tests are documented as working.

[Repository](https://github.com/PnX-HKUSTGZ/video_data_pipeline) · Python · PnX (Hong Kong University of Science and Technology, Guangzhou) · license: not stated · last change 2026-10-10

## What you need

- Linux
- Python 3.12
- uv (manages all Python dependencies)
- C/C++ compiler
- ffprobe
- curl (optional, for the model download command)
- NVIDIA driver with CUDA 12.8 support for GPU use; CPU also works
- PyTorch cu128 build and Ultralytics (installed by uv, several GB)
- Pretrained weights plus a YAML file listing class names

## Build and run

1. First install: `bash scripts/setup_env.sh`, then `uv sync --locked`. On a slow network prefix the sync with `UV_HTTP_TIMEOUT=180 UV_CONCURRENT_DOWNLOADS=4`.
2. Get the example weights: `uv run --locked video-dataset download-model`. You can also supply your own model.
3. Edit `configs/rm26_exchange.yaml`: input video, `model`, `model_yaml` and `device`. The default is GPU 4, so change it or pass `--device 0` or `--device cpu`.
4. Smoke test on 20 frames: `uv run --locked video-dataset run --config configs/rm26_exchange.yaml --smoke-frames 20 --output datasets/generated/rm26_exchange/smoke`
5. Full run: `uv run --locked video-dataset run --config configs/rm26_exchange.yaml`. The output folder must be empty.
6. Optional: limit the range with `--sample-fps 5 --start 100 --end 400` (seconds), or add `--save-video` to infer every frame and save an annotated MP4.
7. Many videos on several GPUs: `uv run --locked video-dataset run --config configs/rm26_national_red_pose.yaml --devices 0 2 3 7`
8. Check a dataset with `uv run --locked video-dataset validate <output>`, then review `previews/index.html` in the output folder.

## Where things are

| Path | What is there |
|---|---|
| `configs/rm26_exchange.yaml` | Detection mode example config; start here |
| `configs/rm26_exchange_pose.yaml` | YOLO pose keypoint mode config |
| `configs/rm26_two_stage.yaml` | Two-stage config: YOLO region crop, then LiteHRNet keypoints |
| `configs/rm26_exchange_multi.yaml` | Example that merges several videos or folders into one dataset |
| `docs/pose.md` | Pose mode use and validation |
| `docs/two-stage.md` | Two-stage mode use and validation |
| `docs/multi-video.md` | Multiple video input and validation |
| `docs/batch-inference.md` | Batch inference settings and measurements |
| `docs/national-red-20261007.md` | Record of a four-GPU run over 129 national finals red-side videos |
| `src/video_dataset_pipeline` | Core package, including `records.py` and `metadata.py` |
| `src/yolo_dataset_viewer` | Dataset browser for detection, segmentation, OBB and pose; edits detection and pose labels |
| `scripts/setup_env.sh` | First-time setup; builds native dependencies to match Torch and NumPy |

## Good to know

- Labels are model predictions, not ground truth. The README warns of false and missed detections and says the validation set cannot be used to claim real model accuracy.
- The example detector is YOLO26s with two classes, `pillar` and `exchange`. For another target, supply your own weights and a class YAML; class order must match the weights or the run stops.
- Defaults: 2 FPS sampling, confidence 0.5, IoU 0.7, inference size 640, FP32, batch size 1, original-resolution JPEG at quality 95.
- Each video is split by time: first 80% of accepted frames for training, last 20% for validation, with frames within 5 s of the boundary dropped. Both values are configurable.
- Frames with no valid detection are left out by default. They may contain missed targets, so do not treat them as negative samples.
- Documented run on one full video: 1320 sampled frames, 450 above threshold, 19 dropped at the split, giving 351 training and 80 validation images with 676 boxes.
- Interrupted runs cannot be resumed; every run starts from the beginning. `COMPLETE.json` is written only after the full dataset passes validation.
- `--save-video` ignores `sample_fps`, processes every source frame and cannot be combined with smoke frames, so inference work and image count rise.
- No license is stated. Input videos, models and generated datasets are excluded from Git, so you must provide your own footage. The README gives no labeling accuracy figures.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
