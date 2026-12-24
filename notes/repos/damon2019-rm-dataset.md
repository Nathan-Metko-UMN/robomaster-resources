# YNU-RMOD: robot and armor plate detection dataset with a rotated-box labeling tool (2020)

<!-- source: https://github.com/Damon2019/RM-DATASET -->
<!-- section: vision/datasets -->
<!-- about: Dataset of 57,111 images at 416x416 with robot, sentry and armor plate labels by color, plus a LabelImg-based tool for rotated boxes (2020). -->

A dataset of 57,111 images for training detectors to find RoboMaster robots and armor plates by color, released in 2020 by a team that calls the set YNU-RMOD. It extends DJI's ROCO dataset. The repository also holds a LabelImg-based tool for drawing rotated boxes.

[Repository](https://github.com/Damon2019/RM-DATASET) · HTML · 2020 · license: license not stated · last change 2020-08-03

## What you need

- Access to Baidu Netdisk to download the images

## Build and run

1. Download the dataset from https://pan.baidu.com/s/1PIwo_XcOmsrCQqq3X-dTHA with extraction code `nqr0`.
2. For the labeling tool, read `Label_V2/README.md`, which the main README names as the source of detailed instructions.
3. In the tool, click Open for one image or Open Dir for a folder. For large batches, put the images in the `Picture_Data` folder first.
4. In the Edit menu choose Rectangles (upright box), Polygons (rotated box) or Points.
5. Click the first point, release the mouse, move to the other edge of the target and click again to finish the label.
6. For a rotated box, click top left, then top right, then bottom right. The tool fits the matching rotated rectangle.
7. Save with `Ctrl+S`. The tool writes a JSON label file.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Damon2019/RM-DATASET/blob/master/README.md) | Dataset sources, instance counts per class, download link and short labeling guide |
| [`Label_V2/`](https://github.com/Damon2019/RM-DATASET/tree/master/Label_V2) | Labeling tool for upright boxes, rotated boxes and points, based on LabelImg |
| `Label_V2/README.md` | Detailed instructions for the labeling tool |
| [`images/`](https://github.com/Damon2019/RM-DATASET/tree/master/images) | Image folder; its contents are not listed, and the dataset itself is a separate download |

## Good to know

- Image sources: 25,795 from DJI ROCO, 13,521 from match video, 8,108 from a lab-built field, 6,240 from RoboMaster websites and 3,447 taken at competition venues.
- Labeled instances: car_red 36,744; car_blue 38,905; car_unknow 11,385; watcher_red 1,390; watcher_blue 2,484; watcher_unknow 2,528; armor_red 142,221; armor_blue 161,333; armor_grey 22,146.
- Sentries (the watcher classes) have only 6,402 instances against 325,700 armor plates, so the classes are strongly unbalanced.
- The listed classes separate robots, sentries and armor by color only. They do not give armor numbers or robot types such as hero or infantry.
- All images are cropped to 416x416, the default YOLO input size, so they suit small computers such as the Jetson TX2 and Jetson Nano.
- The team removed about 10,000 ROCO images that were blurred or had boxes under 250 pixels in area. Expect weak coverage of very small, distant targets.
- The team added its own images because ROCO uses high-definition arena cameras with high, third-person views, unlike a robot's industrial camera. It reports that models trained on ROCO alone were not robust in its lab.
- The README gives no trained model, accuracy figures, training/validation split or dataset label format. It also does not say how to install the labeling tool.
- No license is stated. The last change was on 2020-08-03, and the download link was not checked for this note.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
