# energy-rune-yolo: YOLO pose training project for the RoboMaster power rune

<!-- source: https://github.com/BeInBlackHole/energy-rune-yolo -->
<!-- section: vision/energy-rune -->
<!-- about: Two-keypoint YOLO pose training and inference project for the power rune, with three weights, a sample clip and a Linux installer, but no dataset. -->

A hands-on teaching project that detects the power rune with a two-keypoint YOLO pose model. It covers label correction, training, evaluation, comparison videos and a browser training panel. Three trained weights are included, the dataset is not. The README names no team.

[Repository](https://github.com/BeInBlackHole/energy-rune-yolo) · Python · license: MIT · last change 2026-12-09 · **[Code tour](../code-tours/beinblackhole-energy-rune-yolo.md)**

## What you need

- Linux (a CI script for ubuntu-24.04 is included but not enabled) or Windows with VS Code
- Python with a virtual environment; Python version not stated
- PyTorch, about 1 to 2 GB download; CPU build by default
- Optional CUDA GPU for training; README example uses the cu124 PyTorch build
- Author's test machine: RTX 5070 Laptop GPU
- VS Code extensions for editing and debugging: Python, Python Debugger, Pylance
- For retraining only: 2,131 raw frames, 16 raw videos, `labels_original.zip`, the `yolo_pose2_aligned/` keypoint dataset, `yolo26n.pt`

## Build and run

1. Clone and install on Linux: `git clone https://github.com/BeInBlackHole/energy-rune-yolo.git`, `cd energy-rune-yolo`, `bash install.sh`. This creates `.venv` and puts commands in `~/.local/bin`.
2. Check dependencies, GPU and data with `energy-rune-check`.
3. Run `energy-rune-infer` with no arguments to process `samples/clip16.mp4`. Results go to `runtime/infer/clip16/`: an annotated video and a per-frame detection CSV.
4. Use your own image, folder or video: `energy-rune-infer --source your.mp4 --weights models/v19_original_best.pt`. Set the threshold with `--conf 0.4`. On Windows, run `python src/infer.py` instead.
5. Start the browser training panel with `energy-rune` or `./run.sh`, then open `http://127.0.0.1:8765/`. Change the port with `--port 9000`.
6. To train, obtain the data, set `ENERGY_RUNE_HOME` to its folder, then run VS Code task 04 to rebuild the dataset in `runtime/dataset/`.
7. Preview a training setup with `python src/train.py --config experiments/lesson.json --plan`. VS Code task 10 does this check and task 11 starts the training.
8. Evaluate your weights with VS Code task 09, make a video with task 12, and compare two training runs with task 13.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/BeInBlackHole/energy-rune-yolo/blob/main/README.md) | Install, inference, data layout, environment variables and the VS Code task list (Chinese) |
| [`src/`](https://github.com/BeInBlackHole/energy-rune-yolo/tree/main/src) | Current main code, including `infer.py`, `train.py` and `inspect_label.py` |
| [`models/`](https://github.com/BeInBlackHole/energy-rune-yolo/tree/main/models) | Three weights: original v19, an earlier fine-tuned v19, and v19 trained on corrected disk labels |
| [`samples/`](https://github.com/BeInBlackHole/energy-rune-yolo/tree/main/samples) | `clip16.mp4`, a 102-frame 720p 30 fps test clip |
| [`experiments/`](https://github.com/BeInBlackHole/energy-rune-yolo/tree/main/experiments) | JSON training configs: `lesson.json`, `batch16.json`, `batch8.json` |
| `data/results/` | Results of the finished 10-epoch training and comparisons, plus `label_demo.jpg` |
| [`docs/`](https://github.com/BeInBlackHole/energy-rune-yolo/tree/main/docs) | Source code tutorial and a troubleshooting guide (Chinese) |
| [`project.json`](https://github.com/BeInBlackHole/energy-rune-yolo/blob/main/project.json) | Data and output paths; holds the author's Windows `D:/` paths |
| [`install.sh`](https://github.com/BeInBlackHole/energy-rune-yolo/blob/main/install.sh) | Linux installer; `--uninstall` removes it |
| [`ci/`](https://github.com/BeInBlackHole/energy-rune-yolo/tree/main/ci) | `linux-install.yml`, an install test workflow that is inactive until moved to `.github/workflows/` |
| `reference/legacy/` | 63 older experiment scripts and records, kept for reading, with old absolute Windows paths |

## Good to know

- Raw frames, videos and labels are not distributed. A fresh clone can run inference, the training panel and video comparison, but cannot rebuild the dataset or retrain.
- Label correction shifts each original box to match the glowing ring of the rune. The rebuilt set has 1,543 training and 343 validation images.
- The README gives no accuracy or inference speed figures. It points to `data/results/` for the 10-epoch training and comparison results.
- Earlier trials at image sizes 960 and 1280 did not fix the box offset problem. The author advises 640 for a first run and sizes in multiples of 32.
- The default install uses CPU PyTorch. Inference works, but training is very slow. Install a CUDA build of PyTorch for training.
- Paths resolve in this order: environment variable, `project.json`, platform default. Linux ignores the `D:/` paths in `project.json`. On another Windows PC, edit `project.json` and the interpreter path in `.vscode`.
- The README describes no camera input, pose solving, aim prediction or link to an embedded controller. Treat it as a detector and training workflow, not a complete power rune auto-aim system.
- The step-by-step handbook is a Word file in the top folder. The README, tutorial and troubleshooting guide are also in Chinese.
- MIT license. The repository was created and last changed on 2026-12-09 and had 0 stars when indexed.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
