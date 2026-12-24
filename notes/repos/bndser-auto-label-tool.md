# Auto_label_tool: PyQt5 armor plate keypoint labeling tool with AI pre-labeling, 2026

<!-- source: https://github.com/BNDSer/Auto_label_tool -->
<!-- section: vision/datasets -->
<!-- about: PyQt5 tool for labeling four armor plate corners by hand or with an Ultralytics model, with 16 red and blue classes and YOLO keypoint output. -->

Desktop program for marking the four corners of RoboMaster armor plates in images, by hand or with an Ultralytics model, to make YOLO keypoint training data for auto-aim. Published by GitHub user BNDSer; the team is not stated. The README describes a working tool with one known labeling bug.

[Repository](https://github.com/BNDSer/Auto_label_tool) · Python · 2026 · license: not stated · last change 2026-03-06

## What you need

- Python 3.10 (recommended)
- PyQt5
- numpy
- opencv-python
- ultralytics 8.3.203 (recommended version, only for AI labeling)
- Linux preferred; Windows may fail to read image paths

## Build and run

1. Install for manual labeling: `pip install PyQt5 numpy opencv-python`. For AI labeling, also install `ultralytics==8.3.203`.
2. Start the program with `python main.py`.
3. Click `RM Mode` in the right panel before anything else. It loads the 16 classes; skipping it can cause label loading errors.
4. Open the image folder with the button at top left. A matching label folder is found automatically, for example `labels` for `images`.
5. Choose a class, start a new annotation (N), then click the corners in this order: top left, bottom left, bottom right, top right.
6. Drag points to correct them. To remove one label, click it in the image, then clear it (C). U undoes the last point.
7. Save with S, or change image with the left and right arrow keys, which saves automatically.
8. When all images are done, use the bottom left button to delete images without labels and their empty label files.

## Where things are

| Path | What is there |
|---|---|
| [`main.py`](https://github.com/BNDSer/Auto_label_tool/blob/master/main.py) | Program entry point and the only Python file at the top level |
| [`README.md`](https://github.com/BNDSer/Auto_label_tool/blob/master/README.md) | Chinese guide: labeling rules with pictures, class table, label format, shortcuts |
| [`docs/`](https://github.com/BNDSer/Auto_label_tool/tree/master/docs) | Contents not listed; may hold the README pictures |

## Good to know

- Class IDs 0-7 are blue: B1 hero, B2, B3, B4, BG sentry, BO outpost, BD drone, BB base. IDs 8-15 are red in the same order: R1, R2, R3, R4, RG, RO, RD, RB. A model trained with another class order needs remapping.
- Each label line has 17 columns: class ID, box center x and y, width, height, then x, y and visibility for 4 keypoints. Coordinates are normalized to 0-1. Visibility is 2 visible, 1 occluded, 0 not visible.
- Labeling rules: mark a plate only if both light bars are clearly visible. Skip unlit plates, plates that are sideways or upside down, very blurred or ghosted images, and number 5 plates.
- Known problem: labels on the first image may be wrong or shifted because of a boundary issue. Check that image by hand.
- Changing image and deleting both save automatically. The final cleanup deletes image files as well as labels, so work on a copy of the dataset.
- On Windows, opencv or numpy version problems can occasionally stop image paths from being recognized. The README reports stable operation on Linux.
- The README does not explain how to load a model or run AI labeling, and no model weights are listed. It tells labelers to skip AI labeling because their images were already pre-labeled.
- The README tells labelers to skip preprocessing and hand in original-size images with labels. It appears to be written for the author's own labeling group; no dataset is listed.
- No license is stated. The interface labels quoted in the README are in Chinese, apart from `RM Mode`.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
