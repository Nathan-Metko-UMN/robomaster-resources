# rm-armor-detector: armor plate detector in Python with OpenCV and YOLOv8 (team not stated)

<!-- source: https://github.com/T-tj/rm-armor-detector -->
<!-- section: vision/armor-detection -->
<!-- about: Python armor plate detector with classical OpenCV, YOLOv8 and hybrid pipelines, plus notes on why fixed HSV thresholds failed; weights are a separate download. -->

Finds RoboMaster armor plates in images and video with three pipelines: classical OpenCV, YOLOv8 only, and YOLOv8 boxes refined by OpenCV. It is a detection study by GitHub user T-tj; the README describes no pose solving, tracking, trajectory or gimbal link.

[Repository](https://github.com/T-tj/rm-armor-detector) · Python · license: not stated · last change 2026-11-30

## What you need

- Python 3 (commands use `python3`; exact version not stated)
- OpenCV
- YOLOv8
- Other packages in `requirements.txt` (contents not shown in the README)
- Weights file `Horizon-Armor-yolov8n-ghost-p2-2026-04-04.pt`, a separate download

## Build and run

1. Install the packages listed in `requirements.txt`. The README gives no install command.
2. Download `Horizon-Armor-yolov8n-ghost-p2-2026-04-04.pt` from the releases page of `BreCaspian/ROBOMASTER-HORIZON-LiDAR-2025` on GitHub.
3. Rename it to `horizon_armor.pt` and put it in `weights/` in the project root. Create the folder if it is missing.
4. Check paths, HSV thresholds and geometry ratios in `src/config.py`. Test media belongs in `data/`, which is not in the repository's top-level listing.
5. From the project root, run classical OpenCV on one image: `python3 scripts/run_image.py`. For video or a camera, the entry script is `scripts/run_video.py`.
6. Run YOLOv8 only, on an image or video: `python3 scripts/run_yolo.py`
7. Run the hybrid pipeline: `python3 scripts/run_hybrid.py`
8. Look for saved results in `outputs/`, which is split into cv, yolo and hybrid folders.

## Where things are

| Path | What is there |
|---|---|
| `src/config.py` | Global settings: paths, HSV thresholds, geometry ratios |
| `src/base_runner.py` | Shared runner: input selection, per-frame processing, saving, display |
| `src/detector.py` | Classical step 1: light-bar candidates filtered by area, aspect ratio, height and fill |
| `src/geometry.py` | Classical step 2: pairs light bars into armor plates using relative ratios |
| `src/cv_runner.py` | DetectionRunner for the classical pipeline, images and video |
| `src/yolo_runner.py` | YoloRunner for the YOLOv8-only pipeline |
| `src/hybrid_runner.py` | HybridRunner: YOLOv8 box, crop, then OpenCV refinement |
| `src/utils.py` | Drawing and color decision helpers |
| [`scripts/`](https://github.com/T-tj/rm-armor-detector/tree/main/scripts) | Entry scripts: run_image.py, run_video.py, run_yolo.py, run_hybrid.py |
| [`docs/`](https://github.com/T-tj/rm-armor-detector/tree/main/docs) | Documents and screenshots |

## Good to know

- Classical pairing rules: height offset at most 40% of the mean light-bar height, and center distance 1 to 4 times the height. A tall 3x15 morphology kernel fixed broken bars; a square kernel had merged neighbors.
- The author judges the classical version unfit for matches. HSV thresholds and `MIN_AREA` needed retuning whenever lighting or exposure changed, and video showed flickering false boxes from floor reflections.
- The hybrid runs OpenCV only on the YOLOv8 crop, so reflections outside the box cannot leak in. The author claims compute falls by tens of times, with no benchmark shown.
- YOLOv8 alone does not give corner points precise enough for geometric solving, which is the reason for the hybrid version.
- If only one light bar is visible, the color check fails: it samples the left and right thirds of the box and picks up background. This is left unfixed.
- When editing the hybrid code, crop from a clean copy of the frame, since drawn purple boxes are read as light bars. Add the crop offset (x1, y1) to local coordinates and clip boxes to the YOLOv8 limits.
- The README gives no accuracy, frame rate or test hardware. Its claims of zero flicker and no tuning for YOLOv8 rest on screenshots only.
- The model, about 4 MB, comes from the Horizon team. The README describes no training code or dataset, and does not say which classes the model outputs.
- No license is stated, so reuse terms are unclear. Ask the author before copying code, and check the Horizon repository's terms for the weights.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
