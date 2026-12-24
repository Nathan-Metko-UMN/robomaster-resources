# se3_yolo: YOLO26 detector training configs, 3SE Competitive Robotics Team, season 2027

<!-- source: https://github.com/3SE-Competitive-Robotics-Team/se3_yolo -->
<!-- section: vision/deployment -->
<!-- about: Ultralytics YOLO26 training and ONNX export configs for armor plates, power runes, robots and the RMUC 2027 hangar H marker, with a Blender image generator; no data or weights. -->

Config and script repository from the 3SE team for training Ultralytics YOLO detectors for armor plates, power runes, robots and the H marker on the RMUC 2027 hangar platform. The H marker part includes a Blender renderer that labels its own images. No datasets or trained weights are included.

[Repository](https://github.com/3SE-Competitive-Robotics-Team/se3_yolo) · Python · 3SE (Southeast University) · 2027 · license: not stated · last change 2026-11-17

## What you need

- Python project managed with `uv` (version pinned in `.python-version`)
- Ultralytics YOLO, with YOLO26 n, s or m starting weights
- CUDA GPU, Apple MPS or CPU for training
- Blender, only for rendering H marker images (version not stated in README)
- 3SE `firefly` repository with the `rmuc2027@1.0.0` field CAD, only for H marker images
- Your own labeled images for armor, power rune and robot models
- ONNX Runtime or similar to run exported models

## Build and run

1. Install dependencies with `uv sync`, then check the setup with `uv run yolo checks`.
2. For armor, power rune or robot models, put YOLO-format images and labels under `datasets/<target>/images` and `labels`, each split into `train` and `val`.
3. Train: `uv run yolo detect train model=yolo26n.pt data=configs/robot/data.yaml project="$PWD/runs/robot" name=yolo26n`. Swap paths for `armor` or `energy_mechanism`.
4. For H marker images, clone `firefly` beside this repository and run in Blender: `blender --background --factory-startup --python-exit-code 1 --python scripts/collect_h_marker.py -- --firefly-root ../firefly --output datasets/h_marker`
5. Check the rendered set: `uv run python scripts/check_h_marker.py datasets/h_marker`. If rendering was interrupted, first rerun the render command with `--resume` at the end. Each new set needs a new output folder.
6. Train the H marker model: `uv run yolo detect train cfg=configs/h_marker/train.yaml device=mps project="$PWD/runs/h_marker"`. Use `device=0` for CUDA or `device=cpu`.
7. Validate: `uv run yolo detect val model=runs/robot/yolo26n/weights/best.pt data=configs/robot/data.yaml`. For the H marker, use its own paths and add `split=test imgsz=416`.
8. Export: `uv sync --group export`, set `model` in `configs/<target>/export.yaml` to your weights, then `uv run yolo export cfg=configs/<target>/export.yaml`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/3SE-Competitive-Robotics-Team/se3_yolo/blob/main/README.md) | Setup, training, H marker rendering and export commands (Chinese) |
| `configs/armor/` | Dataset and ONNX export configs for armor plates |
| `configs/energy_mechanism/` | Configs for the power rune |
| `configs/robot/` | Configs for whole-robot detection |
| `configs/h_marker/` | Dataset, training and export configs for the hangar H marker |
| `scripts/collect_h_marker.py` | Blender script that renders and labels H marker images |
| `scripts/check_h_marker.py` | Acceptance check for a rendered dataset |
| [`tests/`](https://github.com/3SE-Competitive-Robotics-Team/se3_yolo/tree/main/tests) | Unit tests for label geometry and dataset splits |
| [`pyproject.toml`](https://github.com/3SE-Competitive-Robotics-Team/se3_yolo/blob/main/pyproject.toml) | Python dependencies, including the `export` group |

## Good to know

- The README gives no accuracy, speed or real-camera results for any model.
- Default H marker set: 768 images at 640x480 from 48 random groups, split by whole group into 512 train, 128 validation and 128 test. About 25% of each group are negatives.
- Boxes come from rendered visibility masks, so occlusion by field parts is included. All splits share one static CAD field, so test scores only measure performance inside that simulation.
- The renderer varies lighting, exposure, JPEG compression and camera pose. Motion blur, rolling shutter, lens distortion, moving robots and transfer to a real camera are not covered.
- The H marker model outputs only a bounding box. Pose needs separate corner detection, camera calibration and a geometric solve. Both H boards share one class, so localization must tell them apart and resolve heading symmetry.
- The H marker baseline is a nano model: 30 epochs, 416 input, fixed seed. The sample ONNX export config uses 640 input, opset 12 and `simplify: true`.
- The README's Blender command uses a macOS application path; replace it with your own Blender path on Linux or Windows.
- The renderer checks fingerprints of the CAD assets, so a different field model will likely need script changes.
- No license is stated. Ask the team before reusing the code.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
