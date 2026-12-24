# blenderproc_armors: synthetic armor image generator, IRobot (Xidian University), 2026

<!-- source: https://github.com/XDU-IRobot/blenderproc_armors -->
<!-- section: vision/datasets -->
<!-- about: BlenderProc scripts from Xidian University's IRobot team that render synthetic armor plate images with four-corner, BOP and COCO labels; armor models are not in the file list. -->

Python scripts by IRobot (Xidian University) that use BlenderProc to render labeled images of RoboMaster armor plates for training detection, keypoint and 6D pose models. The armor script is documented in detail, but the listed files lack the armor models it needs. A power rune script is also included.

[Repository](https://github.com/XDU-IRobot/blenderproc_armors) · Python · IRobot (Xidian University) · 2026 · license: not stated · last change 2026-09-22

## What you need

- Windows or Linux
- Conda with Python 3.11
- BlenderProc 2.7.2 and its matching Blender runtime
- GPU or CPU able to render with BlenderProc
- bop_toolkit_lib (may need a manual download)
- Other Python packages in requirements.txt
- Armor plate models as .blend files, with emissive light bar materials
- Distractor .blend files and .hdr or .exr environment maps

## Build and run

1. Create the environment: `conda create -n blender python=3.11 -y`, then `conda activate blender`.
2. Install packages: `pip install -r requirements.txt`. If bop_toolkit_lib fails, try `blenderproc pip install bop_toolkit_lib`; the authors had to place it by hand.
3. Check the install with `blenderproc --version`.
4. Put the armor model in the project root with an integer name such as `3.blend`; the number becomes the category ID. Keep distractors in `distractors/` and environment maps in `HDR/`.
5. For a first test, edit `main_armors.py` and set `num_scenes` to 5 instead of 250.
6. From the project root run `blenderproc run main_armors.py 3.blend distractors output --hdr_dir HDR --dataset_name my_dataset`.
7. Check the images in `output/visual/`: green keypoints must sit on the armor plate corners and the red box must cover the target. Then restore `num_scenes`.
8. Convert `output/data.txt` to YOLO format with your own script before training; no converter is described.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/XDU-IRobot/blenderproc_armors/blob/main/README.md) | Chinese guide to setup, options, output formats, tuning and troubleshooting for the armor script |
| [`main_armors.py`](https://github.com/XDU-IRobot/blenderproc_armors/blob/main/main_armors.py) | Main armor plate rendering and labeling script; most settings are constants in this file |
| [`main_energy_unit.py`](https://github.com/XDU-IRobot/blenderproc_armors/blob/main/main_energy_unit.py) | Separate script for the energy unit (power rune) model; not covered in the main README |
| [`energy_unit.blend`](https://github.com/XDU-IRobot/blenderproc_armors/blob/main/energy_unit.blend) | Blender model whose name matches the energy unit script |
| [`README2.md`](https://github.com/XDU-IRobot/blenderproc_armors/blob/main/README2.md) | Second README; its content was not available for this note |
| [`distractors/`](https://github.com/XDU-IRobot/blenderproc_armors/tree/main/distractors) | Distractor objects; only files ending in .blend are loaded, not .blend1 |
| [`HDR/`](https://github.com/XDU-IRobot/blenderproc_armors/tree/main/HDR) | Environment maps used for random lighting |
| [`requirements.txt`](https://github.com/XDU-IRobot/blenderproc_armors/blob/main/requirements.txt) | Python dependency list |
| [`run_batch2.sh`](https://github.com/XDU-IRobot/blenderproc_armors/blob/main/run_batch2.sh) | Shell script, by its name for batch runs; not explained in the README |

## Good to know

- The README expects armor models `3.blend`, `4.blend` and `5.blend` in the root, but the file list shows only `energy_unit.blend`. Plan to supply your own armor models.
- The README also describes `sync_data_txt.py`, which matches `data.txt` labels to BOP image names when the two differ, plus `debug_occlusion.py`, `build_data_new.py`, `rename_data_simple.py` and `project_report.md`. None are in the top-level file list.
- One run makes 250 scenes with up to 4 views each, so at most about 1,000 images at 640 x 480 with 50 render samples. Fewer result when camera sampling fails. No render time is given.
- Four corner points are typed in by hand in `manual_points_local`, in meters, with the plate front facing local -X. IDs 1 and 9 use the large plate, all others the small one. Measure again for any new model.
- Each `data.txt` line holds image name, category ID, four corner points, then box center, width and height, all in pixels and not normalized. The script also writes BOP and COCO datasets.
- Camera intrinsics are fixed at fx 572.4114, fy 573.57043, cx 320, cy 240, and camera distance is 0.4 to 4.8 m. Change these in the code to match your own camera.
- Category IDs 1-8 glow red and 9-16 glow blue by default. The model needs an emission material whose starting color is not black, or the light bars will not light up.
- Running again with the same output folder appends to the old data. Use a new folder per experiment and avoid interrupting a run. On Windows, keep the BOP writer at `num_worker=0`.
- The index entry says the authors call the energy unit script unverified and that its 6D pose training failed. The README gives no training results for armor plates either. No license is stated.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
