# AIM Radar: YOLOv5 drone detection in RoboMaster match video (team not stated, 2026)

<!-- source: https://github.com/Gentle-Lijie/aim-drone-radar -->
<!-- section: vision/radar -->
<!-- about: YOLOv5 scripts that detect drones in RoboMaster match video or a camera feed, with a keyboard review tool that builds new training sets from the results. -->

Python scripts to train, fine-tune, benchmark and run a YOLOv5 detector that finds drones in RoboMaster arena video. It includes a keyboard review tool and a dataset builder for retraining. The README names no team and covers image detection only, not a full radar station.

[Repository](https://github.com/Gentle-Lijie/aim-drone-radar) · Python · 2026 · license: MIT (stated in README) · last change 2026-01-30

## What you need

- Python 3.10+
- NVIDIA GPU, RTX series recommended, with CUDA Toolkit
- Windows or Linux
- PyTorch and torchvision (README gives commands for CUDA 12.1 and 12.4)
- YOLOv5 framework in a `yolov5/` folder
- OpenCV
- Matplotlib and Streamlit for visualization
- Camera or video file as input (no camera model stated)

## Build and run

1. Create and activate a virtual environment: `python -m venv .venv`, then `source .venv/bin/activate` on Linux or `.\.venv\Scripts\Activate.ps1` in PowerShell.
2. Install PyTorch for your CUDA version, e.g. `pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121`, then `pip install -r requirements.txt`.
3. Check that `torch.cuda.is_available()` returns True. `CUDA_Setup.md` covers setup and troubleshooting.
4. Detect: `python scripts/detect_video.py --weights models/DroneDetection/best.pt --source 0` for a camera, or `--source video.mp4` for a file.
5. Run a folder of images with `python scripts/batch_inference.py`, then sort the output with `python scripts/organize_results.py --input inference_results/run_XXXXXXXX_XXXXXX`.
6. Review: `python scripts/manual_review.py --input inference_results/run_XXXXXXXX_XXXXXX --mode detected` (use `--mode empty` to find misses). Add `--apply` afterwards to move the images.
7. Run `python scripts/train_enhanced.py` to build a YOLO dataset from reviewed images and choose hyperparameters. It prints a training command to run in another terminal.
8. Train directly: `python scripts/train_yolov5.py --data models/AntiUAV/data.yaml --epochs 100 --weights yolov5s.pt`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Gentle-Lijie/aim-drone-radar/blob/main/README.md) | Setup, commands and folder layout (Chinese) |
| [`CUDA_Setup.md`](https://github.com/Gentle-Lijie/aim-drone-radar/blob/main/CUDA_Setup.md) | CUDA setup and troubleshooting guide |
| [`DEPLOY.md`](https://github.com/Gentle-Lijie/aim-drone-radar/blob/main/DEPLOY.md) | Deployment guide |
| [`dataset.md`](https://github.com/Gentle-Lijie/aim-drone-radar/blob/main/dataset.md) | Dataset format description |
| [`models/`](https://github.com/Gentle-Lijie/aim-drone-radar/tree/main/models) | Weights listed in the README: DroneDetection/best.pt, model3.pt and AntiUAV/ |
| `scripts/detect_video.py` | Detection on a video file or camera |
| `scripts/manual_review.py` | Keyboard tool for sorting correct hits, false alarms, wrong detections and misses |
| `scripts/train_enhanced.py` | Interactive menu that turns reviewed images into a YOLO dataset and training command |
| `scripts/benchmark_models.py` | Model evaluation script |
| [`benchmark_results.json`](https://github.com/Gentle-Lijie/aim-drone-radar/blob/main/benchmark_results.json) | By its name, saved benchmark output |
| [`inference_results/`](https://github.com/Gentle-Lijie/aim-drone-radar/tree/main/inference_results) | Batch inference output |
| [`progress.md`](https://github.com/Gentle-Lijie/aim-drone-radar/blob/main/progress.md) | Progress log |

## Good to know

- The README says only YOLOv5 weights are supported, not YOLOv8 or v11. The top level still holds `yolo11n.pt` and `yolo26n.pt`, and their purpose is not explained.
- Three model options are described: DroneDetection/best.pt generalizes best, model3.pt is general purpose, and AntiUAV is for drone swarms.
- The README gives no accuracy, frame rate or latency figures. Check `benchmark_results.json` before choosing a model.
- The README layout shows a `yolov5/` folder, but it is missing from the top-level file list. You may need to add the YOLOv5 framework yourself; the README does not say how.
- Review keys: Y or right arrow = correct, N or left arrow = false alarm, W or down arrow = target present but detected wrongly, U = undo, Q or Esc = save and quit.
- The dataset builder writes box labels for positive images and empty label files for negatives. Training presets are balanced, high recall and high precision.
- The README does not mention drone position estimation, camera calibration, aiming or a referee system link. A radar station would need these added.
- The README says MIT, but no license file appears at the top level and GitHub shows no license.
- The repository was created 2026-01-29 and last changed 2026-01-30, so there is little sign of upkeep. Intel CPU optimization on Linux is claimed, but the README gives no steps for it.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
