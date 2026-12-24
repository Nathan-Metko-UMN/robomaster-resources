# DatasetMaker: semi-automatic armor plate dataset labeling tool (2025, team not stated)

<!-- source: https://github.com/lovodllt/DatasetMaker -->
<!-- section: vision/datasets -->
<!-- about: C++ desktop tool for labeling armor plate classification and detection datasets in YOLO format, with model-assisted labels and a four-corner mode. -->

C++ desktop GUI for making YOLO-format datasets for auto-aim: armor plate classification (number or type) and armor plate detection. A bundled model can propose labels, which the user corrects by hand. The latest logged version is v1.1.0. Power rune and engineer datasets are planned, not supported.

[Repository](https://github.com/lovodllt/DatasetMaker) · C++ · 2025 · license: not stated · last change 2025-07-31

## What you need

- C++ toolchain with CMake (a `CMakeLists.txt` is present; no versions given)

## Build and run

1. Build steps are not documented. Start from `CMakeLists.txt` to find the required libraries.
2. Open an image folder with Ctrl+O, turn on label mode with Ctrl+L, then choose a labeling mode: cls (classification) or detection.
3. Drag a box on the image. It appears green as a temporary label; press Enter to confirm it, and it turns blue.
4. Click a label to select it (red) and edit it. In cls, keys 1 to 5 set the numbers, 6 outpost, 7 guard, 8 base, 9 negative. In detection, Q is red, E is blue, and 1 to 9 pick the label.
5. For automatic labels, turn on Auto Mode. It labels each new image and creates confirmed labels directly, so check each result.
6. For four-point labels, use pose mode in detection: click the four armor plate corners. The label is created on the fourth click. Esc cancels before that.
7. Save with Ctrl+S after choosing a save path. Moving with A (previous) or D (next) also saves. Ctrl+D is the delete shortcut; Delete or Backspace removes a label.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/lovodllt/DatasetMaker/blob/main/README.md) | Usage guide in Chinese: modes, shortcuts, changelog |
| [`CMakeLists.txt`](https://github.com/lovodllt/DatasetMaker/blob/main/CMakeLists.txt) | Build definition; check here for dependencies |
| [`src/`](https://github.com/lovodllt/DatasetMaker/tree/main/src) | C++ source files |
| [`include/`](https://github.com/lovodllt/DatasetMaker/tree/main/include) | C++ headers |
| [`model/`](https://github.com/lovodllt/DatasetMaker/tree/main/model) | Model folder, probably the auto-labeling model; contents not described |
| [`ui/`](https://github.com/lovodllt/DatasetMaker/tree/main/ui) | GUI layout files |
| [`translations/`](https://github.com/lovodllt/DatasetMaker/tree/main/translations) | Interface translation files; languages not stated |
| [`picture/`](https://github.com/lovodllt/DatasetMaker/tree/main/picture) | Pictures, probably the README screenshots |

## Good to know

- The README gives no build instructions, operating system, dependency list or prebuilt program.
- No license is stated, so reuse terms are unclear. Ask the author before redistributing or building on the code.
- The author calls the current auto-label model basic and says results are mediocre on low-resolution images. No accuracy figures are given.
- Pose mode auto-labeling is weak, so expect mostly manual corner clicks. In return, perspective warp always succeeds in this mode, according to the author.
- In cls, warp needs Auto Mode and has strict conditions. It is recommended only for bag footage recorded on the robot, and falls back to the unwarped image if it fails.
- Saved classification images can be binarized and resized to a custom size.
- Detection can save labels by color (blue armor, red armor). With save Label on, it also saves plate images as in cls, so one pass can build both datasets. The other cls functions work in detection only when save Label is on.
- Known bug: dragging a corner in pose mode sometimes starts a new point instead. Cancel the drawing and select the label again. If shortcuts stop working, check the window focus.
- Small project: 1 star, created 2025-06-29, last changed 2025-07-31. A development log in Chinese is in the top-level folder.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
