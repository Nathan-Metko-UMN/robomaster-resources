# Code tour: LabelMaster: armor, power rune and ore keypoint labeling tool, Nangong Xiaoying, 2023

<!-- source: https://github.com/Astropiper/LabelRoboMaster -->
<!-- section: vision/datasets -->
<!-- about: Qt/OpenCV desktop tool for labeling armor plate, power rune, ore and exchange station keypoints, with auto-labeling for armor, interpolation and written labeling rules. -->

Qt/OpenCV desktop program for Linux or Windows PCs that labels keypoints, class and color on RoboMaster images, with optional neural network auto-labeling. The README describes version 1.3.6, built on LabelRoboMaster from SJTU. No robot code is included.

[Repository](https://github.com/Astropiper/LabelRoboMaster) · 2023 · license: MIT (stated on the later copy) · commit `b517820` of 2023-09-15 · [README notes](../repos/astropiper-labelrobomaster.md)

## How it runs

1. `main.cpp`: reads two optional arguments, an image or folder path and a one-digit mode (0 `Armor`, 1 `Wind` for the power rune, 2 `Engineer`, 3 `Wind_Armor`), then opens `MainWindow`.
2. `configure.cpp`: `Configure` loads `configure.txt` from the working directory: snap distance, brightness factor, last folder, last picture, last mode and auto-brighten flag. Its destructor writes them back.
3. `model.cpp`: `SmartModel` loads the int8 OpenVINO network from Qt resources and does a test run. If that fails it loads the fp32 ONNX model on OpenVINO, then on plain OpenCV DNN, always on CPU.
4. `mainwindow.cpp`: the constructor connects buttons to `DrawOnPic`, fills the file list with `*.jpg`, `*.png` and `*.jpeg` files, and reopens the last folder and picture if no path was given.
5. `mainwindow.cpp`: choosing a file calls `DrawOnPic::setCurrentFile`. The slider handler also calls `illuminate()` for each picture when `auto_enhance_V` is on, which is the default.
6. `drawonpic.cpp`: in `ADDING_MODE` each left click adds a point. After 4 points (5 in `Wind` mode) a `box_t` is appended to `current_label`. In `NORMAL_MODE` points are dragged to fit the SVG template.
7. `mainwindow.cpp` and `model.cpp`: the auto-label button calls `DrawOnPic::smart()`. `SmartModel::run` fits the image into 640x640 with padding, keeps results above 0.5 confidence and drops overlapping boxes.
8. `labeldialog.cpp`: double-clicking a target opens `LabelDialog` to set class and color or delete it. The saved class and color become the default for the next new box.
9. `mainwindow.cpp`: next and previous call `DrawOnPic::saveLabel()` first if auto-save is checked, then change picture. The body of `saveLabel()` is in the part of `drawonpic.cpp` not shown here.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/Astropiper/LabelRoboMaster/blob/b517820cc8591c056098b3ac808338b084b6eabd/README.md) | Chinese guide: armor labeling rules with good and bad examples, shortcuts, Linux build, label format, program arguments and custom labels |
| [`main.cpp`](https://github.com/Astropiper/LabelRoboMaster/blob/b517820cc8591c056098b3ac808338b084b6eabd/main.cpp) | Entry point and the two command-line arguments |
| [`model.hpp`](https://github.com/Astropiper/LabelRoboMaster/blob/b517820cc8591c056098b3ac808338b084b6eabd/model.hpp) | `box_t` (up to 5 points, `color_id`, `tag_id`, `conf`) and the `SmartModel` interface |
| [`drawonpic.h`](https://github.com/Astropiper/LabelRoboMaster/blob/b517820cc8591c056098b3ac808338b084b6eabd/drawonpic.h) | `LabelMode` enum, drawing state, coordinate transforms and the list of all canvas functions |
| [`drawonpic.cpp`](https://github.com/Astropiper/LabelRoboMaster/blob/b517820cc8591c056098b3ac808338b084b6eabd/drawonpic.cpp) | Canvas: mouse handling, parallel and parallelogram correction, cover brush, and `load_svg()` with template points per mode. The middle of the file was not visible for this tour |
| [`mainwindow.cpp`](https://github.com/Astropiper/LabelRoboMaster/blob/b517820cc8591c056098b3ac808338b084b6eabd/mainwindow.cpp) | Window logic: file list, target list, auto-save, mode switch, three-step interpolation, image deletion |
| [`labeldialog.cpp`](https://github.com/Astropiper/LabelRoboMaster/blob/b517820cc8591c056098b3ac808338b084b6eabd/labeldialog.cpp) | Class and color name tables for each mode, `setup_boxes()` and `update_list_name()` |
| [`model.cpp`](https://github.com/Astropiper/LabelRoboMaster/blob/b517820cc8591c056098b3ac808338b084b6eabd/model.cpp) | Network loading with fallbacks, preprocessing, output decoding and overlap removal |
| [`configure.hpp`](https://github.com/Astropiper/LabelRoboMaster/blob/b517820cc8591c056098b3ac808338b084b6eabd/configure.hpp) | Default settings: `point_distance` 5, `V_rate` 4, `auto_enhance_V` 1 |
| [`configure.cpp`](https://github.com/Astropiper/LabelRoboMaster/blob/b517820cc8591c056098b3ac808338b084b6eabd/configure.cpp) | Reads and writes `configure.txt`, guarded by the version string `CONFIGURE_1.0` |
| [`configuredialog.cpp`](https://github.com/Astropiper/LabelRoboMaster/blob/b517820cc8591c056098b3ac808338b084b6eabd/configuredialog.cpp) | Settings dialog with sliders for snap distance and brightness factor, in steps of 0.1 |
| [`mainwindow.ui`](https://github.com/Astropiper/LabelRoboMaster/blob/b517820cc8591c056098b3ac808338b084b6eabd/mainwindow.ui) | Qt Designer layout of the main window; contents not shown here |
| [`resource.qrc`](https://github.com/Astropiper/LabelRoboMaster/blob/b517820cc8591c056098b3ac808338b084b6eabd/resource.qrc) | Qt resource list; the code loads SVG templates and network files from built-in resource paths |
| [`CMakeLists.txt`](https://github.com/Astropiper/LabelRoboMaster/blob/b517820cc8591c056098b3ac808338b084b6eabd/CMakeLists.txt) | Build file; contents not shown here |
| [`.github/workflows/ubuntu.yml`](https://github.com/Astropiper/LabelRoboMaster/blob/b517820cc8591c056098b3ac808338b084b6eabd/.github/workflows/ubuntu.yml) | Linux AppImage build with Qt 5.15.2 and OpenVINO 2021.4.689; useful as a dependency list |
| [`.github/workflows/windows.yml`](https://github.com/Astropiper/LabelRoboMaster/blob/b517820cc8591c056098b3ac808338b084b6eabd/.github/workflows/windows.yml) | Windows builds with Qt 5.15.2 or 5.12.10, using OpenCV 4.5.3 or OpenVINO 2021.4.689 |

## To run it on your robot

- Classes: edit `Armor_names`, `Engineer_names` or `Wind_names` in `labeldialog.cpp`, plus the fixed loop counts in `update_list_name()`. The list order sets `tag_id`, so match your training code.
- More than 12 classes: enlarge `tag_name[12]` in `model.hpp` and `model.cpp`, and `standard_tag_render[12]` in `drawonpic.h`.
- Colors: in `Armor` mode `color_id` is 0 blue, 1 red, 2 extinguished, 3 purple; `Engineer` has only `Gold` as 0. Change `Color_names` and `setup_boxes()` in `labeldialog.cpp` and `color_list` in `mainwindow.cpp` together.
- New stickers or templates: add the SVG to `resource.qrc`, then set its file, size polygon and 4 reference points in `load_svg()` in `drawonpic.cpp`. Also check `label_to_size()`, whose body was not shown.
- Own auto-label network: replace the files loaded in `SmartModel::SmartModel()`. `run()` expects rows of 8 point values, 1 confidence logit, 4 color and 9 class scores. Input is 640x640: raw BGR for int8, RGB divided by 255 for ONNX.
- New label mode: extend `LabelMode` in `drawonpic.h`, `load_svg()` and the point count in `mouseReleaseEvent` in `drawonpic.cpp`, and both switches in `labeldialog.cpp`. The mode list index in the window must match the enum value.
- Build: the README guide uses Ubuntu 20.04 with OpenCV 4.5.4. The int8 model needs OpenCV with OpenVINO support; without it the code tries the ONNX model.

## Worth reusing

- Armor labeling rules in `README.md`: label when under 30% is hidden, one light bar is at least 70% visible and the tilt is under 80 degrees. No code needed.
- `SmartModel` in `model.cpp` and `model.hpp`: armor keypoint detector with backend fallback. Needs OpenCV DNN, Qt types and the network files.
- Template points in `load_svg()` in `drawonpic.cpp`: label point positions on the small armor (557 x 516) and large armor (871 x 478) SVG drawings.
- Corner correction in `DrawOnPic::mouseMoveEvent`: parallelogram mode computes one corner from the other three, parallel mode shifts one corner in x. Simple math, but mixed into the event handler.
- Midpoint interpolation in `MainWindow::on_interpolateButton_clicked`: fills a frame from the same target in two other frames. Tied to the Qt widgets.

## Watch out

- `on_delImageButton_clicked` in `mainwindow.cpp` calls `remove()` on the image with no prompt in that handler. It finds the label by replacing `.jpg` with `.txt`, so labels of `.png` or `.jpeg` images are not removed.
- Interpolation copies only 4 points. In `Wind` mode, which uses 5, the fifth point of the new box stays at its default (0, 0).
- Check the mode at start-up: `label_mode` is set from the saved mode, but the mode box is set to `init_mode`, 0 by default, and templates were already loaded for `Armor`. They can disagree.
- `configure.txt` is read word by word, so a last-folder path with spaces breaks the saved settings. The file is relative to the working directory, so starting elsewhere gives other settings.
- Auto-label decodes only 9 classes, so the three balancing infantry classes are never produced. Any two boxes whose outer rectangles overlap are reduced to one.
- The fallback ONNX load in `SmartModel` is outside the `try` block, so a missing or bad file can stop start-up. Errors during auto-labeling go to `warning.txt` in the working directory.
- The README says brightening and histogram equalization fail if the file path has Chinese characters. A file path argument is split on `/` only, so Windows backslash paths to a single image fail.
- Not visible for this tour: `saveLabel()`, `loadLabel()`, `smart()`, key handling and the README label format section. Read them before writing a converter. Check `LICENSE` too; its text was not shown.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
