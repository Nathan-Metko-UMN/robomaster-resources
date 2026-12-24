# SegLabel: web tool for labeling glowing targets for YOLO segmentation (RoboMaster)

<!-- source: https://github.com/YuhangNie/seg-label -->
<!-- section: vision/datasets -->
<!-- about: Web tool that pre-segments images with BiRefNet_HR, trims light bloom from glowing targets, and exports YOLO-seg datasets, with multi-user labeling and video checks. -->

A browser-based labeling server that outlines objects automatically with the BiRefNet_HR model, trims light bloom from glowing targets, and exports YOLO-seg datasets. It is a vision group tool for making training data, not robot code. Also runs segmentation on videos. Team not stated.

[Repository](https://github.com/YuhangNie/seg-label) · Python · license: not stated · last change 2026-12-18

## What you need

- Python 3 (check `pyproject.toml` for the minimum version)
- PyTorch and torchvision matched to your CUDA version
- NVIDIA GPU: about 5.0 GB of video memory at 2048x2048 FP16, measured on an RTX 4090
- BiRefNet_HR weights from Hugging Face (`model.safetensors`, about 424 MB)
- FastAPI and other packages, installed from `pyproject.toml`
- Web browser
- Ultralytics YOLO, only to train on the exported dataset

## Build and run

1. Install PyTorch for your CUDA version: `pip install torch torchvision`
2. In the repository root, install the project: `pip install -e .`
3. Download the weights to `models/birefnet_hr/`: `./scripts/download_model.sh` (add `--mirror` only for networks in China)
4. Check that `models/birefnet_hr/` holds `model.safetensors`, `config.json`, `birefnet.py` and `BiRefNet_config.py`
5. Start the server: `./scripts/serve.sh`, or `PYTHONPATH=src python3 -m seglabel --port 8765`. Add `--fp32` for full precision
6. Open `http://127.0.0.1:8765` and import an image or video by local path or upload. For a remote server, forward the port with `ssh -L 8765:127.0.0.1:8765 user@host`
7. Label the images, using the color filter to remove bright background screens. Press `Enter` or `N` to save and confirm, then export YOLO-seg as a folder or ZIP
8. Train: `yolo segment train data=<export folder>/data.yaml model=yolo11s-seg.pt imgsz=640 epochs=100`

## Where things are

| Path | What is there |
|---|---|
| `docs/USER_GUIDE.md` | Full manual: tutorial, tuning guide, API examples, shortcuts, FAQ |
| [`pyproject.toml`](https://github.com/YuhangNie/seg-label/blob/main/pyproject.toml) | Package metadata and dependencies |
| `scripts/download_model.sh` | Downloads the weights; `--v1` gets the older 1024x1024 model |
| `scripts/serve.sh` | Starts the web server |
| `src/seglabel/main.py` | FastAPI application setup |
| `src/seglabel/core/` | Central configuration and logging |
| `src/seglabel/vision/` | BiRefNet inference, bloom removal and result rendering |
| `src/seglabel/services/` | Workspaces, batch segmentation and video jobs |
| `src/seglabel/api/v1/` | REST API routes and per-user separation |
| `src/seglabel/web/` | Browser interface for images and video |
| `tests/test_api.py` | End-to-end tests, including simultaneous users |

## Good to know

- Bloom removal converts sRGB to linear light, then searches along the contour normal in 0.25 px steps for the half-peak edge. The API example uses `fwhm_ratio` 0.45. The aim is to stop glowing targets in dark scenes from being outlined too large.
- The author reports about 201 ms per image on an RTX 4090 at 2048x2048 FP16, with a mask IoU of 0.968 against FP32. That compares the two precisions; it is not accuracy against hand labels. No such accuracy figure is given.
- There are 8 default classes, `class_0` to `class_7`, on keys 1 to 8. Rename them for your own targets. The README does not mention armor plate or power rune presets, though its export example has a class named `rune_part`.
- One-click batch labeling assigns classes and marks images as confirmed, skipping those a person already confirmed. Review the results before training, because export includes confirmed images by default.
- Users share one GPU model but have separate data under `workspace/users/<user_id>/`. If two people use the same ID on the same image, the last save wins. Give each person an ID and a range of images.
- Users are identified by an `X-User-Id` header, and the README describes no login. The uvicorn example listens on `0.0.0.0`, so keep the server on a trusted network.
- Exported `data.yaml` contains an absolute `path`, so check it after moving a dataset. Exports can use symbolic links to save disk space; the ZIP download is the portable option.
- No license is stated, so ask the author about reuse terms. The repository had 0 stars and was active only from 2026-12-02 to 2026-12-18.
- The README is in Chinese, and it does not say whether the web interface has an English option. The start and download scripts are shell scripts; no Windows instructions are given.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
