# ATLabelMaster: armor plate corner labeling tool by team Actor Thinker

<!-- source: https://github.com/PraySky1337/ATLabelMaster -->
<!-- section: vision/datasets -->
<!-- about: Qt/C++20 tool from Actor Thinker for labeling armor plate corners, color and class, with masking and assisted labeling; reads the SJTU format. -->

Desktop program for labeling armor plates in images to train a neural network detector for auto-aim. Each label stores color, class and four corner points. Made by team Actor Thinker as a hard fork of the SJTU LabelRoboMaster tool, with fewer features. The labeling guide is unfinished.

[Repository](https://github.com/PraySky1337/ATLabelMaster) · C++ · Actor Thinker (Hebei University of Science and Technology) · license: MIT · last change 2026-02-06

## What you need

- Qt and C++20 (from the library index; versions are not in the README)
- CMake (a `CMakeLists.txt` is at the top level)
- Docker, optional (`Dockerfile` and `.devcontainer/` are present)
- Your own armor plate images; the README links no dataset download

## Build and run

1. Build or install the program first. The README gives no steps; start from `CMakeLists.txt`, `Dockerfile` or `mkdeb.sh`.
2. If your data uses the older SJTU label format, switch the dataset format at the top left of the window, then import it.
3. Left click creates a target and right click deletes one. Middle button pans, wheel zooms.
4. Hold Alt for trapezoid mode or Shift for parallelogram mode. Ctrl masks an area.
5. Press Space for assisted labeling, then always fine-tune the corners by hand.
6. Press S to save, Q for the previous image, E for the next. Q and E also save if auto-save is on.
7. Press F1 for dataset statistics and Esc for settings.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/PraySky1337/ATLabelMaster/blob/main/README.md) | Shortcuts, label format, class tables and pictures of common labeling mistakes (Chinese) |
| [`CMakeLists.txt`](https://github.com/PraySky1337/ATLabelMaster/blob/main/CMakeLists.txt) | Top-level CMake build file |
| [`LabelMaster/`](https://github.com/PraySky1337/ATLabelMaster/tree/main/LabelMaster) | Folder named after the tool; contents not listed. A second folder, `labelmaster/`, differs only in letter case |
| [`docs/`](https://github.com/PraySky1337/ATLabelMaster/tree/main/docs) | Documentation folder; contents not listed |
| [`README_PIXEL_EDITION.md`](https://github.com/PraySky1337/ATLabelMaster/blob/main/README_PIXEL_EDITION.md) | Separate README for a "pixel edition"; not reviewed |
| [`REFACTOR_PLAN.md`](https://github.com/PraySky1337/ATLabelMaster/blob/main/REFACTOR_PLAN.md) | Refactoring plan, by its name; not reviewed |
| [`CHANGELOG.md`](https://github.com/PraySky1337/ATLabelMaster/blob/main/CHANGELOG.md) | Change history |
| [`Dockerfile`](https://github.com/PraySky1337/ATLabelMaster/blob/main/Dockerfile) | Container setup |
| [`mkdeb.sh`](https://github.com/PraySky1337/ATLabelMaster/blob/main/mkdeb.sh) | Script that, by its name, makes a Debian package; see also `packaging/` |

## Good to know

- Label line: `color label x1 y1 x2 y2 x3 y3 x4 y4`. Coordinates are normalized. Points run counterclockwise from top left: top left, bottom left, bottom right, top right.
- Color IDs: 0 blue, 1 red, 2 gray, 3 purple. Class IDs: 0 G, 1 to 4 for numbers 1 to 4, 5 outpost, 6 base small plate, 7 base large plate. That makes 4 x 8 = 32 combinations.
- Color and class are separate fields because the team split the detection head. A training pipeline that expects one combined class ID needs a conversion.
- Number 5 plates and the large 3, 4 and 5 plates are not supported. The team masks all number 5 plates, and masks 3/4/5 plates when labeling the rail sentry. Check this against your season's plates.
- The team estimates about 2,000 images per class and about 20,000 in total for a robust model. This is based on other schools' work; no measured training results are given.
- Labeling rule: the green lines of the overlay mark the black-white boundary of the plate pattern. Listed mistakes are forcing the overlay to fit while ignoring the light bars, bent light bar lines, and swapping left and right.
- The README has no build steps, dependency list, supported systems, or description of the model behind assisted labeling.
- `LabelMaster/` and `labelmaster/` differ only in case, so they can collide when cloned on Windows or default macOS file systems. Linux avoids this.
- MIT license. For more labeling rules the README points to the Harbin Institute of Technology, Shenzhen fork: https://github.com/MonthMoonBird/LabelRoboMaster. The team also invites dataset exchange by email.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
