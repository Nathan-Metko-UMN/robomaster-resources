# LabelMaster for Yuelu: armor plate and power rune labeling tool, Hunan University, 2026

<!-- source: https://github.com/alectimison-maker/LabelMaster-for-Yuelu -->
<!-- section: vision/datasets -->
<!-- about: Linux labeling program that pre-labels armor plates and unhit power rune blades with bundled models, then lets you correct points and save 9-value, 13-value or LabelMe JSON labels. -->

A Linux desktop program from team Yuelu (Hunan University) for labeling auto-aim training images. Bundled models pre-label armor plates (box corners and class) and power rune blades still to be hit; a person then checks and drags the points. Version 1.1.1 ships as a .deb package.

[Repository](https://github.com/alectimison-maker/LabelMaster-for-Yuelu) · Python · YueLu (Hunan University) · 2026 · license: not stated · last change 2026-11-01

## What you need

- Debian or Ubuntu on amd64 for the .deb package
- Python (main language, for running from source)
- OpenVINO: preferred backend for the armor plate model
- ONNX model: fallback for armor plates, and the format of the power rune model

## Build and run

1. Install the package: `sudo dpkg -i ./dist/labelmaster-for-yuelu_1.1.1_amd64.deb`, or download the latest one from the GitHub Releases page.
2. Start it from the application menu or with `labelmaster-for-yuelu`.
3. To run from source instead: `bash ./run_labelmaster_for_yuelu.sh`.
4. Press `Space` to auto-label the current image, drag corners to correct them, then press `S` to save. `Q` and `E` go to the previous and next image; `Delete` or `Backspace` removes the selected target.
5. For a batch, run batch auto-labeling, review the results, then use the save-all action. Batch results are only pre-labels until you save them.
6. To find images that need work, filter by label count: no box, one box or several boxes. Right-click deletes a wrong box, and auto-labeling of a single image can be undone.
7. Choose the save folder and the armor plate label format (9-point, 13-point or both) in the program.
8. To rebuild the package: `bash ./packaging/build_deb.sh`. The output goes to `./dist/`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/alectimison-maker/LabelMaster-for-Yuelu/blob/main/README.md) | Features, label formats, class IDs, shortcuts (Chinese) |
| `app/main.py` | Main program entry point |
| `assets/models/` | Armor plate models `yolov5.xml`, `yolov5.bin`, `model-opt.onnx`; power rune model `energy_rune_5kp.onnx` and its license copy |
| `assets/icons/` | Icons used for the perspective drawing style |
| `packaging/build_deb.sh` | Debian package build script |
| `packaging/build_deb_portable.py` | Pure Python package builder for systems without `dpkg-deb` |
| [`dist/`](https://github.com/alectimison-maker/LabelMaster-for-Yuelu/tree/main/dist) | Built .deb packages 1.0.0, 1.1.0 and 1.1.1 |
| [`run_labelmaster_for_yuelu.sh`](https://github.com/alectimison-maker/LabelMaster-for-Yuelu/blob/main/run_labelmaster_for_yuelu.sh) | Script to start the program from source |

## Good to know

- Three modes: automatic box and class; automatic box with a class you choose, for images of one robot type; and power rune pre-labeling.
- `labels_9/*.txt` rows are `cls_id x1 y1 x2 y2 x3 y3 x4 y4`. `labels_13/*.txt` adds `cx cy w h` after the class. Coordinates are normalized; corner order is top left, bottom left, bottom right, top right. Both can be saved at once.
- Class IDs: B1 to B4 = 0 to 3, BS = 4, BO = 5, BG = 6; R1 to R4 = 7 to 10, RS = 11, RO = 12, RG = 13. The README does not explain the letters. Remap the IDs if your dataset uses another order.
- Power rune labels are LabelMe JSON in `labels_rune/`: a four-point polygon plus one R mark point per blade. The model predicts the R mark directly, and no computed center is added.
- Only blades still to be hit (model class 0) are exported. Blades already hit are not labeled, so the tool does not cover datasets that need both states.
- The power rune model comes from Shenzhen University's RobotPilots team (https://github.com/SZURPVision/RuneDetectionModel). Its license copy is `assets/models/RuneDetectionModel-LICENSE`.
- No license is stated for the repository itself. The included license file is for the power rune model.
- Rotation-augmented detection is offered to find more upright or steeply tilted armor plates, but the README gives no accuracy or speed figures.
- The README lists no Python version, library versions or dependency install steps for running from source, and describes no Windows or macOS build.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
