# Code tour: energy-rune-yolo: two-keypoint YOLO training project for the power rune (team not known)

<!-- source: https://github.com/BeInBlackHole/energy-rune-yolo -->
<!-- section: vision/energy-rune -->
<!-- about: Python workflow to correct labels, train, evaluate and run a two-keypoint YOLO model that finds lit power rune blades and the rune center on a Windows or Linux PC. -->

Python project that corrects labels, trains, evaluates and runs a YOLO pose model finding lit power rune blades and the rune center. It runs offline on a Windows or Linux PC, with an NVIDIA GPU or CPU. The training workflow looks complete, but the files shown have no camera, aiming or robot link.

[Repository](https://github.com/BeInBlackHole/energy-rune-yolo) · license: MIT · commit `555f769` of 2026-12-09 · [README notes](../repos/beinblackhole-energy-rune-yolo.md)

## How it runs

1. Configuration: `src/project.py` resolves paths in this order: `ENERGY_RUNE_*` environment variable, `project.json`, platform default. `device()` picks GPU 0 or `cpu`. Script outputs go under `runtime/`.
2. Check: `src/check_environment.py` prints Python, Torch, CUDA and OpenCV versions, then tests five inputs: frames, raw videos, label zip, old pose dataset and `yolo26n.pt`. It returns exit code 1 if any is missing.
3. Inference: `src/infer.py` takes a video, image or folder and loads `models/v19_ring_calibrated_best.pt` by default. It predicts at 640 px and confidence 0.25, with video batches of 8. `annotate()` draws boxes and keypoints.
4. Inference output: `src/infer.py` pipes video frames to FFmpeg and writes `<file>_annotated.mp4` plus `detections.csv` in `runtime/infer/<name>/`. The CSV holds per-frame counts, not coordinates. With a folder, each video overwrites the CSV.
5. Label correction: `src/prepare_dataset.py` reads `labels2` boxes and `labels_center` points from the zip. `locate_disk()` matches ring templates near each box and returns the best center with its peak, support and contrast.
6. Dataset build: `src/prepare_dataset.py` compares ring centers with human points. If median error is at most 10 px and p90 at most 20 px, `build()` writes `runtime/dataset/` with keypoint 0 = blade center, keypoint 1 = rune center.
7. Training: `src/train.py` reads a `--config` JSON file from `experiments/`, checks ranges and fine-tunes `models/v19_finetune_best.pt` with AdamW. `--plan` checks inputs and prints settings without training. Results go to `runtime/runs/<name>/`.
8. Evaluation: `src/evaluate_models.py` tests the original, previous and candidate weights on old and corrected labels, plus the points in `data/visual_references.csv`. `src/compare_runs.py` compares two training histories.
9. Video review: `src/render_video.py` renders the original v19 and a candidate side by side, adds a chapter per clip, checks the decoded frame count and saves `runtime/videos/<name>/compare.mp4`.
10. Browser panel: `frontend/server.py` serves `frontend/web/` at 127.0.0.1:8765. `TrainingRuns` checks and copies the dataset, starts `reference/legacy/scripts/train.py` as a subprocess and reports logs and metrics.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/BeInBlackHole/energy-rune-yolo/blob/555f769ad967bfa93acdfa3f9ede759f2aa8841a/README.md) | Chinese guide: Linux install, data layout, environment variables and the numbered VS Code tasks 01 to 13. |
| [`src/project.py`](https://github.com/BeInBlackHole/energy-rune-yolo/blob/555f769ad967bfa93acdfa3f9ede759f2aa8841a/src/project.py) | Shared paths, device choice, the three weight names, validation clips and `write_dataset_yaml()`. Read this first. |
| [`src/infer.py`](https://github.com/BeInBlackHole/energy-rune-yolo/blob/555f769ad967bfa93acdfa3f9ede759f2aa8841a/src/infer.py) | Command-line inference on any video, image or folder. The shortest way to see the model work. |
| [`src/prepare_dataset.py`](https://github.com/BeInBlackHole/energy-rune-yolo/blob/555f769ad967bfa93acdfa3f9ede759f2aa8841a/src/prepare_dataset.py) | Core of the project: zip reader, ring templates, `locate_disk()`, confidence limits and dataset build. |
| [`src/inspect_label.py`](https://github.com/BeInBlackHole/energy-rune-yolo/blob/555f769ad967bfa93acdfa3f9ede759f2aa8841a/src/inspect_label.py) | Draws the original box (orange) and corrected box (green) on one frame. Useful for debugging `locate_disk()`. |
| [`src/train.py`](https://github.com/BeInBlackHole/energy-rune-yolo/blob/555f769ad967bfa93acdfa3f9ede759f2aa8841a/src/train.py) | Fine-tuning entry point: `DEFAULTS`, range checks and augmentation settings. |
| [`experiments/`](https://github.com/BeInBlackHole/energy-rune-yolo/tree/555f769ad967bfa93acdfa3f9ede759f2aa8841a/experiments) | `lesson.json`, `batch8.json` and `batch16.json`: parameter files for `src/train.py --config`. |
| [`src/evaluate_models.py`](https://github.com/BeInBlackHole/energy-rune-yolo/blob/555f769ad967bfa93acdfa3f9ede759f2aa8841a/src/evaluate_models.py) | Compares three weights by mAP and by pixel error on reference points. |
| [`src/compare_runs.py`](https://github.com/BeInBlackHole/energy-rune-yolo/blob/555f769ad967bfa93acdfa3f9ede759f2aa8841a/src/compare_runs.py) | Compares settings, time and box mAP of two finished runs. |
| [`src/render_video.py`](https://github.com/BeInBlackHole/energy-rune-yolo/blob/555f769ad967bfa93acdfa3f9ede759f2aa8841a/src/render_video.py) | Side-by-side comparison video of the original v19 and a candidate. |
| [`frontend/`](https://github.com/BeInBlackHole/energy-rune-yolo/tree/555f769ad967bfa93acdfa3f9ede759f2aa8841a/frontend) | Training panel: `server.py` is the local HTTP server and job runner; `web/` holds the page, script and style. |
| [`data/`](https://github.com/BeInBlackHole/energy-rune-yolo/tree/555f769ad967bfa93acdfa3f9ede759f2aa8841a/data) | `visual_references.csv` and stored results: anchor audit, dataset statistics, training history, validation and visual checks. |
| [`docs/`](https://github.com/BeInBlackHole/energy-rune-yolo/tree/555f769ad967bfa93acdfa3f9ede759f2aa8841a/docs) | Four Chinese guides: Linux test, Linux test handbook, troubleshooting, and project and source tutorial. A Chinese training handbook (.docx) is in the root. |
| install.sh, run.sh, ci/linux-install.yml | Linux installer, direct launcher and a CI workflow. The CI file is inactive until moved to `.github/workflows/`. |
| [`reference/legacy/scripts/`](https://github.com/BeInBlackHole/energy-rune-yolo/tree/555f769ad967bfa93acdfa3f9ede759f2aa8841a/reference/legacy/scripts) | Old experiments. Most useful: `predict.py` (box refinement), `server.py` (box labels), `circle_label_server.py` (center labels), `make_pose2_dataset.py`. |
| [`reference/legacy/`](https://github.com/BeInBlackHole/energy-rune-yolo/tree/555f769ad967bfa93acdfa3f9ede759f2aa8841a/reference/legacy) | Old commands, final report, handover and problem notes. Kept for reading, with fixed Windows paths in the scripts. |

## To run it on your robot

- Robot interface: `src/infer.py` only draws and counts. Take `result.boxes` and `result.keypoints` from `model.predict()` and add your own camera input, pose solving, rotation prediction and gimbal output.
- Image size: `SIZE` in `src/prepare_dataset.py` is 1280 x 720 px, and other frame sizes raise an error. `src/inspect_label.py` has the same check. Change both for another camera.
- Ring size: `RADII` in `src/prepare_dataset.py` covers 25 to 40 px in 3 px steps. Retune it, the 56 px search and border limits, the 55 px minimum blade spacing and the `is_confident()` limits for another lens or distance.
- Label bias: `DEFAULT_SHIFT` = (15.4, 19.3) px in `src/prepare_dataset.py` moves the search start from the old label center. It fits this team's labels; measure your own or set it to zero.
- Own dataset: `main()` in `src/prepare_dataset.py` asserts exactly 1896 labeled frames and 2741 boxes. Change these, the frame name pattern `FRAME_NAME` and the minimum counts in `build()`.
- Rune center: `build()` copies keypoint 1 from the older dataset at `legacy_pose_dataset`. New footage needs those labels first; `make_pose2_dataset.py` in the legacy scripts makes them from one center per clip.
- Validation clips: set `validation_clips` in `project.json` for `src/`. Also change the fixed `VAL_CLIPS` in `frontend/server.py` and `make_pose2_dataset.py`, because `build()` looks up the old labels by train or val split.
- Paths and device: set `ENERGY_RUNE_HOME` or the individual `ENERGY_RUNE_*` variables, and `ENERGY_RUNE_DEVICE` to force a GPU or CPU. Drive-letter paths in `project.json` are ignored outside Windows.

## Worth reusing

- `locate_disk()`, `make_template()` and `ring_profile()` in `src/prepare_dataset.py`: find a lit ring near a rough point. Need OpenCV, NumPy, a grayscale float image and the module constants.
- `src/infer.py` with `src/project.py`: batch video annotation for an Ultralytics detection or pose model. Needs `ultralytics`, OpenCV and `imageio_ffmpeg`.
- `frontend/`: local training panel with start, stop, logs and a mAP chart. Uses the Python standard library plus `src/project.py`; dataset modes and weights are fixed in `MODES` and `WEIGHTS`.
- `reference/legacy/scripts/circle_label_server.py`: browser tool for clicking the rune center and blade centers. Standard library only; set `--frames` and `--out`.
- `find_ring_near()` in `reference/legacy/scripts/predict.py`: color-mask Hough circle search with a ring fill check. Needs OpenCV and NumPy; thresholds suit this footage.
- `src/render_video.py`: side-by-side video of `models/v19_original_best.pt` and any other pose weights. Needs `imageio_ffmpeg`, OpenCV and Pillow; clips must be 30 FPS and named `01_*.mp4` to `16_*.mp4`.

## Watch out

- The dataset is not included. Without the frames, videos, label zip, old pose dataset and `yolo26n.pt`, you can run inference but not rebuild data or train with the supplied workflow.
- The browser panel does not use the corrected data. It runs the legacy `train.py` on `yolo_pose2_aligned` or `yolo3`. To train on `runtime/dataset`, use `src/train.py`.
- Validation is not independent. For validation clips, `src/prepare_dataset.py` takes every blade center from the ring detector and drops frames where any blade is uncertain, so the scores on corrected labels may look too good.
- Classes are only 0 = blue and 1 = red lit blades. The labels do not separate the current target from blades already hit, so your own code must decide which blade to shoot.
- `src/infer.py` appears to have its box colors in the wrong channel order: OpenCV will draw blue-team boxes orange and red-team boxes blue. `src/render_video.py` has them right. Trust the class number.
- The box labeling page in `reference/legacy/scripts/server.py` says boxes snap to the lit ring, but its script never calls `/api/snap`. Boxes stay where you draw them.
- Many legacy scripts use fixed `D:` paths, a personal user folder and GPU 0. `fix_all_labels.py`, `fix_glow_outliers.py` and `fix_labels.py` rewrite labels after a backup unless `--dry-run` is given.
- This tour is based on 56 of 74 text files. Not seen: `install.sh`, `requirements.txt`, `project.json`, the legacy `train.py` and the docs, among others. The repository is MIT; Ultralytics is separate, so check its license too.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
