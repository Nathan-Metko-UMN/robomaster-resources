# Armor27 Dataset Exporter: Blender add-on for synthetic armor plate datasets, season 2027

<!-- source: https://github.com/Hikos666/armor27-dataset-exporter -->
<!-- section: vision/datasets -->
<!-- about: Blender 5.2+ add-on that renders synthetic 2027 armor plate images with four-corner labels, data splits and quality statistics for auto-aim training; verified on Linux only. -->

Blender add-on that batch-renders synthetic images of RoboMaster armor plates and writes matching corner labels, train/val/test splits and quality statistics for training auto-aim detectors. Published by GitHub user Hikos666, team not stated. Packaged as v1.0.0.

[Repository](https://github.com/Hikos666/armor27-dataset-exporter) · Python · 2027 · license: not stated · last change 2026-11-04 · **[Code tour](../code-tours/hikos666-armor27-dataset-exporter.md)**

## What you need

- Blender 5.2.0 or newer (verified on 5.2.1)
- `python3` executable on the system, standard library only, for quality checks and statistics
- Linux (the only system it has been verified on)
- `RMUC2027.glb` field model, about 140 MB, from the Releases page

## Build and run

1. Download `armor27-dataset-exporter-v1.0.0-full.zip` and `RMUC2027.glb` from the repository's Releases page.
2. In Blender open Edit > Preferences > Add-ons, install the zip from disk, then enable `Armor27 Dataset Exporter`.
3. Put `RMUC2027.glb` in the same folder as `armor_newnewnew.blend`. Open the blend, import the file as glTF 2.0, check that the root object `00_RMUC20270001_ASM` exists, and save.
4. In the 3D view press `N` and open the dataset tab (its label is in Chinese). Set the resource folder (the one holding `armor_newnewnew.blend` and `IDs/`) and the output folder.
5. Set image count, random seed, plate IDs and colors (at least one of each). The train, validation and test ratios must add up to 1.
6. Set lambda: 0 gives exactly equal plate counts per class, 1 randomizes by block. At 0 the total plate count must be divisible by the number of chosen classes.
7. Click the start button. Progress, rejection reasons and errors appear in the panel; full logs are `generation.log` and `process.log` in the batch folder.
8. Optional: run `python3 build_release.py` to build the add-on-only zip, the full zip and a SHA256 file into `build/`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Hikos666/armor27-dataset-exporter/blob/main/README.md) | Setup, usage, output layout and label format, in Chinese |
| `src/armor27_dataset_exporter/` | The add-on: entry point, sidebar panel, generation, quality check and statistics |
| `src/armor27_dataset_exporter/armor_newnewnew.blend` | Base scene with armor plates, camera and lights, about 1 MB, no field |
| `src/armor27_dataset_exporter/IDs/` | Textures for the armor plate ID markings |
| [`build_release.py`](https://github.com/Hikos666/armor27-dataset-exporter/blob/main/build_release.py) | Builds the release zips and checksum file |
| [`manifest.json`](https://github.com/Hikos666/armor27-dataset-exporter/blob/main/manifest.json) | Top-level JSON file; the README does not explain it |
| [`docs/`](https://github.com/Hikos666/armor27-dataset-exporter/tree/main/docs) | Contents not described in the README |

## Good to know

- Each label line is one plate with 17 fields: `joint_id cx cy w h`, then x, y, v for the left-top, left-bottom, right-bottom and right-top corners. Coordinates are normalized to image size with the origin at top left.
- `joint_id = color_id * 9 + class_id`, so color is `joint_id // 9` and class is `joint_id % 9`. Visibility v is 0 for no valid label, 1 for occluded, 2 for visible. Images without a target get an empty label file.
- Generation fails if the field model has not been imported, because sampling areas are computed from the field root object. The field file is not in the repository or in either zip.
- Images vary in pose, distance, occlusion, glare, motion blur and noise. The number of plates per image can be set. Purple (`color_id` 2) is never generated.
- Rendering runs in a separate background Blender process and does not save or overwrite the open file. Stopping finishes the current image and keeps a checkpoint.
- Resuming continues the latest batch that has a `manifest.json`. Classes, colors, count and lambda must match the original batch.
- Each batch folder holds images, labels, `manifest.json` (pose, material, visibility and split per image), `coverage.json`, and a `statistics/` folder with JSON and CSV reports.
- The README text gives no render speed, no detector training results and no test on real camera images, so the benefit for real auto-aim is unknown.
- No license is stated, so reuse terms are unclear; ask the author. The repository was created and last changed on 2026-11-04.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
