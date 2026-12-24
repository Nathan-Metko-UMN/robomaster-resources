# Code tour: Armor27: Blender add-on that renders labeled armor plate images, team unknown, 2027

<!-- source: https://github.com/Hikos666/armor27-dataset-exporter -->
<!-- section: vision/datasets -->
<!-- about: Blender 5.2+ add-on that renders synthetic RoboMaster 2027 armor plate images with corner labels, class balancing, data splits and quality statistics. -->

A Blender 5.2+ add-on, tested only on Linux, that renders synthetic armor plate images on an RMUC 2027 field model and writes four-corner labels, splits and statistics for auto-aim training. Version 1.0.0 covers start, stop, resume and checking. The field model is a separate download.

[Repository](https://github.com/Hikos666/armor27-dataset-exporter) · 2027 · license: not stated · commit `d46a7d5` of 2026-11-04 · [README notes](../repos/hikos666-armor27-dataset-exporter.md)

## How it runs

1. `batch_panel.py`: the sidebar holds `Armor27Settings` (count, seed, classes, colors, plates per image, split ratios, λ). Start calls `_launch`, which checks the asset folder and plate totals.
2. `batch_panel.py`: `_launch` starts a separate background Blender on `tools/generate/generate_batch.py`, logs to `process.log` and saves the process ID in `current_job.json`. The open file is not touched.
3. `tools/placement/sample_field.py`: `prepare()` opens the saved .blend, finds the plate, field and floor objects, checks that the bound LED corners still match the mesh, and sets the image size.
4. `tools/generate/balance.py`: `make_plan` fixes plates per image and the class of every plate before rendering. λ = 0 gives equal class counts; λ = 1 picks each class at random.
5. `tools/generate/scene_groups.py`: `split_groups` assigns whole scene groups to train, val or test, so images sharing one geometry stay in one split.
6. `tools/placement/sample_field.py`: `solve_pose` sets plate and camera from sampled distance, heights and angles. `footprint_and_collision` rejects poses that leave the region or hit the field.
7. `tools/generate/generate_batch.py`: `place_extra_plate` adds more plates. `tools/generate/distractors.py` adds light bars and glowing projectiles. `tools/generate/motion.py` picks exposure, speed and direction for blur.
8. `tools/occlusion_validation/visibility.py`: `evaluate_visibility` casts rays near the corners and over a grid on the LED panel. `retention_reasons` rejects a plate with an invalid corner, under 30% visible area or under 2 visible corners.
9. `tools/generate/generate_batch.py`: renders a JPEG with Cycles on the GPU. `tools/generate/labels.py` defines the 17-field label row. `manifest.json` and the random state are saved after each attempt.
10. `tools/generate/check_dataset.py` checks files, labels, quotas and split leaks. `tools/generate/export_statistics.py` writes CSV tables and `report.json` to `statistics/`. Both use plain Python.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/Hikos666/armor27-dataset-exporter/blob/d46a7d5f1eaf6712270e37390e28982c6627d11a/README.md) | Install steps, field model import, panel use, output folders and label format (Chinese). |
| [`src/armor27_dataset_exporter/batch_panel.py`](https://github.com/Hikos666/armor27-dataset-exporter/blob/d46a7d5f1eaf6712270e37390e28982c6627d11a/src/armor27_dataset_exporter/batch_panel.py) | Sidebar panel, settings, and the start, stop, resume, check and statistics buttons. |
| [`src/armor27_dataset_exporter/tools/generate/generate_batch.py`](https://github.com/Hikos666/armor27-dataset-exporter/blob/d46a7d5f1eaf6712270e37390e28982c6627d11a/src/armor27_dataset_exporter/tools/generate/generate_batch.py) | Main generator: materials, plate copies, render settings, motion blur, sample loop. The middle of the file, about 35,600 characters, was not visible for this tour. |
| [`src/armor27_dataset_exporter/tools/placement/sampling_config.json`](https://github.com/Hikos666/armor27-dataset-exporter/blob/d46a7d5f1eaf6712270e37390e28982c6627d11a/src/armor27_dataset_exporter/tools/placement/sampling_config.json) | Ranges for distance, height and angles, field regions, and rejection limits. |
| [`src/armor27_dataset_exporter/tools/placement/sample_field.py`](https://github.com/Hikos666/armor27-dataset-exporter/blob/d46a7d5f1eaf6712270e37390e28982c6627d11a/src/armor27_dataset_exporter/tools/placement/sample_field.py) | Loads the scene, finds the ground by ray, solves plate and camera pose, checks collisions. Can run alone as a placement test. |
| [`src/armor27_dataset_exporter/tools/placement/constraints.py`](https://github.com/Hikos666/armor27-dataset-exporter/blob/d46a7d5f1eaf6712270e37390e28982c6627d11a/src/armor27_dataset_exporter/tools/placement/constraints.py) | Rotation math, angle convention, distance and yaw sampling, projection limits. No Blender import. |
| [`src/armor27_dataset_exporter/tools/occlusion_validation/visibility.py`](https://github.com/Hikos666/armor27-dataset-exporter/blob/d46a7d5f1eaf6712270e37390e28982c6627d11a/src/armor27_dataset_exporter/tools/occlusion_validation/visibility.py) | Ray-cast corner visibility, visible area fraction, and the keep or reject rule. |
| [`src/armor27_dataset_exporter/tools/generate/labels.py`](https://github.com/Hikos666/armor27-dataset-exporter/blob/d46a7d5f1eaf6712270e37390e28982c6627d11a/src/armor27_dataset_exporter/tools/generate/labels.py) | Label row writer and parser, horizontal flip, geometry checks, split plan, file numbering. |
| [`src/armor27_dataset_exporter/tools/generate/balance.py`](https://github.com/Hikos666/armor27-dataset-exporter/blob/d46a7d5f1eaf6712270e37390e28982c6627d11a/src/armor27_dataset_exporter/tools/generate/balance.py) | Class quotas and plates per image for the whole batch. |
| [`src/armor27_dataset_exporter/tools/generate/scene_groups.py`](https://github.com/Hikos666/armor27-dataset-exporter/blob/d46a7d5f1eaf6712270e37390e28982c6627d11a/src/armor27_dataset_exporter/tools/generate/scene_groups.py) | Group-level splits, size, pose and occlusion buckets, and coverage gaps. |
| [`src/armor27_dataset_exporter/tools/generate/distractors.py`](https://github.com/Hikos666/armor27-dataset-exporter/blob/d46a7d5f1eaf6712270e37390e28982c6627d11a/src/armor27_dataset_exporter/tools/generate/distractors.py) | Light bar and projectile distractors, plus the glare compositor setup. |
| [`src/armor27_dataset_exporter/tools/generate/motion.py`](https://github.com/Hikos666/armor27-dataset-exporter/blob/d46a7d5f1eaf6712270e37390e28982c6627d11a/src/armor27_dataset_exporter/tools/generate/motion.py) | Motion blur sampling and the blur quality bucket. |
| [`src/armor27_dataset_exporter/tools/generate/check_dataset.py`](https://github.com/Hikos666/armor27-dataset-exporter/blob/d46a7d5f1eaf6712270e37390e28982c6627d11a/src/armor27_dataset_exporter/tools/generate/check_dataset.py) | Batch checker that runs without Blender. |
| [`src/armor27_dataset_exporter/tools/generate/export_statistics.py`](https://github.com/Hikos666/armor27-dataset-exporter/blob/d46a7d5f1eaf6712270e37390e28982c6627d11a/src/armor27_dataset_exporter/tools/generate/export_statistics.py) | CSV and JSON statistics export. |
| [`src/armor27_dataset_exporter/tools/asset_validation/asset_bindings.json`](https://github.com/Hikos666/armor27-dataset-exporter/blob/d46a7d5f1eaf6712270e37390e28982c6627d11a/src/armor27_dataset_exporter/tools/asset_validation/asset_bindings.json) | Names of the source .blend, plate, panel and field objects, and the corner points. Contents not shown for this tour. |
| [`build_release.py`](https://github.com/Hikos666/armor27-dataset-exporter/blob/d46a7d5f1eaf6712270e37390e28982c6627d11a/build_release.py) | Builds the `addon` and `full` zip files and their SHA-256 list. |

## To run it on your robot

- Camera: `tools/motion_validation/camera_profile.json` sets `width`, `height` and `fps`; its other values were not shown. `check_dataset.py` accepts only 1440 x 1080, so change both together. Also check the lens and sensor size in the .blend.
- Operating system: tested only on Linux. The panel needs `python3` on the PATH and checks the running job with `os.kill(pid, 0)` and `/proc`. Review `_running` and `_python` in `batch_panel.py` before you use Windows.
- Viewing range: `sampling_config.json` sets distance 0.1 to 8.0 m, camera height 0.25 to 0.8 m, plate bottom height 0.05 to 0.35 m, yaw ±89 deg, pitch ±15 deg, roll ±30 deg.
- Field model: `sampling_config.json` names root `00_RMUC20270001_ASM`, floor `_0001`, and central object `_0002` with material `mat_20`. The root name must match `asset_bindings.json`.
- Plate model: update `armor_root`, `panel_object` and `keypoints` in `asset_bindings.json`. `prepare()` stops if a corner is more than 1e-6 from the mesh (scene units).
- GPU: `configure_render` in `generate_batch.py` sets `OPTIX` and turns off CPU devices. Edit it for a computer without an NVIDIA GPU that supports OptiX.
- Label classes: `labels.py` uses `joint_id = color_id * 9 + class_id`. Colors: 0 blue, 1 red, 2 purple (never rendered), 3 none. Classes: 0 sentry, 1 to 5 numbers, 6 outpost, 7 base. Match your detector.
- Paths: set the asset and output folders in the panel. The job state file defaults to `~/New_space/armor27_dataset/state`; override it with `ARMOR27_STATE_ROOT`.

## Worth reusing

- `labels.py`: writes, parses and checks four-corner label rows, including the corner reorder after a horizontal flip. No imports.
- `balance.py`: `make_plan` builds exact or partly random class quotas for any multi-object dataset. Standard library only.
- `constraints.py`: camera and plate rotation math, log-uniform distance and region sampling. Standard library only.
- `visibility.py`: corner and area visibility by ray casting. Needs Blender's `bpy` and a flat four-corner panel object.
- `check_dataset.py`: checks a finished batch. Needs `labels.py`, `balance.py`, `scene_groups.py`, `distractors.py` and this project's `manifest.json`.
- `scene_groups.py`: `split_groups` keeps related images in one split. Needs `split_plan` from `labels.py`.

## Watch out

- The repository .blend has no field. Download `RMUC2027.glb` (about 140 MB) from the Release, import it into `armor_newnewnew.blend` and save, or generation fails.
- No license is stated. Ask the author before you redistribute the code, the models or datasets made with them.
- With λ = 0 the total plate count must be a multiple of the number of selected classes. The panel refuses to start when the chosen range has no such total.
- `sample_id` starts train at 1, val at 101 and test at 201. `preview/` has no split folders, so with more than 100 train images the train and val preview names overlap.
- `configure_compositor` finds several compositor nodes by their Chinese names. Renaming them, or losing them when moving to another scene, raises an error.
- The generator hashes the whole source .blend after every attempt, and the panel rereads `manifest.json` on each redraw, about once per second. Expect overhead in large batches.
- Visibility, footprint and collision tests use a limited number of rays. The config notes say they are not a full collision or occlusion proof, and that some limits are only initial values.
- The checks do not judge moire, blur or training value, and no detector results appear in the source shown. `catalog.json` and `augment.json` were also not shown.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
