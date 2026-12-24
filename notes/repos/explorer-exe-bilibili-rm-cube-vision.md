# rm_cube_vision: webcam detection and ranging of red and yellow cubes (campus contest task)

<!-- source: https://github.com/explorer-exe-bilibili/rm_cube_vision -->
<!-- section: vision/tutorials -->
<!-- about: Python and OpenCV webcam program that detects red and yellow cubes by HSV color and shows their distance, with calibration tools and tests, for a campus contest task. -->

Python and OpenCV program that finds solid red and yellow cubes with a laptop webcam and shows their distance in cm. It answers a RoboMaster campus contest assessment (20, 35 and 44 cm, within 1 cm) and does not target a competition robot. It includes calibration tools, tests and docs; the team is not stated.

[Repository](https://github.com/explorer-exe-bilibili/rm_cube_vision) · Python · license: not stated · last change 2026-11-20

## What you need

- Ubuntu installed natively; the assessment forbids virtual machines and WSL (version not stated)
- Laptop built-in webcam; the program negotiates 1280x720 at 30 fps with MJPG
- Python 3 with `python3-venv`; no GPU needed
- `opencv-python` and the other packages in `requirements.txt`
- System packages `libgl1` and `v4l-utils`
- Red and yellow solid-color cubes with a side length measured to the millimeter
- Checkerboard for calibration, e.g. 9x6 inner corners with 25 mm squares, or 11x8 with 20 mm squares
- Tape measure to check the readings

## Build and run

1. Install: `chmod +x setup_ubuntu.sh`, then `./setup_ubuntu.sh`. It creates a virtual environment, installs the packages and runs the unit tests; `OK` means success.
2. Activate and check the camera: `source .venv/bin/activate`, then `python main.py --list-cameras`.
3. Set the cube side lengths in cm: `python main.py --size-red 10.0 --size-yellow 10.0 --save-config`.
4. Calibrate the camera: `python tools/calib_chessboard.py --square 20` (square size in mm). It detects the board size; collect at least 12 images over 6 of the 9 screen zones, then press Enter.
5. Without a board, use two known distances: `python calibrate.py --color red --size 10.0 --dist 20 --dist2 44`.
6. Set the color ranges: `python pick_hsv.py`, click the red cube, then the yellow cube, optionally skin or the table, and press Enter to save.
7. Start: `python main.py`. Keys: `m` shows the color mask, `s` saves a snapshot, `r` resets the filter, `q` quits.
8. Test without a camera: `python -m unittest discover -s tests -v`, or `python main.py --image samples/scene_35cm.png --no-show --out /tmp/out.png`.

## Where things are

| Path | What is there |
|---|---|
| [`main.py`](https://github.com/explorer-exe-bilibili/rm_cube_vision/blob/main/main.py) | Entry point and command line options |
| [`config.json`](https://github.com/explorer-exe-bilibili/rm_cube_vision/blob/main/config.json) | All parameters: cube sizes, focal length, HSV ranges, filter and detection limits |
| `rmvision/detector.py` | Main cube detection flow |
| `rmvision/colors.py` | HSV thresholding and mask cleanup |
| `rmvision/measure.py` | Pinhole distance calculation, filtering, optional PnP |
| `rmvision/intrinsics.py` | Loads and saves camera intrinsics, removes lens distortion |
| [`calibrate.py`](https://github.com/explorer-exe-bilibili/rm_cube_vision/blob/main/calibrate.py) | One-point and two-point distance calibration; `--fix-scale` corrects a proportional error |
| [`pick_hsv.py`](https://github.com/explorer-exe-bilibili/rm_cube_vision/blob/main/pick_hsv.py) | Click tool that measures and saves HSV ranges |
| [`tools/`](https://github.com/explorer-exe-bilibili/rm_cube_vision/tree/main/tools) | Checkerboard calibration (`calib_board.py` is listed as the main tool, `calib_chessboard.py` as the backup that detects board size), `diagnose.py` for color, `bench.py` for accuracy |
| `docs/ACCURACY.md` | Generated accuracy tables |
| `docs/DEMO_CHECKLIST.md` | Checklist for the live demonstration |
| [`tests/`](https://github.com/explorer-exe-bilibili/rm_cube_vision/tree/main/tests) | Tests for geometry, detection, color picking, skin rejection and calibration |

## Good to know

- Distance is focal length x real side length / side length in pixels. Edges are fitted to sub-pixel level, and readings pass a median and exponential filter.
- The published accuracy figures come from synthetic 1280x720 images, not a real camera. With two-point calibration the errors are -0.01 cm at 20 cm, +0.05 at 35, +0.06 at 44 and +0.29 at 80.
- Lens distortion matters. In a synthetic test with the cube 260 px left of center, errors were -1.31 to -4.08 cm without intrinsics and -0.05 to -0.19 cm with checkerboard calibration.
- A new camera or resolution needs a new calibration. A new cube size only needs the size value changed. If several intrinsics files exist, the program uses the most recently modified one.
- Skin overlaps the cubes in hue. The defenses are a saturation minimum of 140, a squareness check and an optional excluded HSV range. Dim light can push cube saturation down to about 150.
- It works only on solid-color objects and reports distance, not bearing. Side light, strong reflections and dark backgrounds are the main failure cases. For tilts above 30 degrees, use `--method pnp`.
- Other colors can be added as a new entry under `targets` in `config.json` without code changes.
- It has no armor plate detection, serial link or gimbal control in the README or file list. For a robot team it is mainly a small example of color detection, calibration and single-camera ranging.
- No license is stated. The README is in Chinese; `--latin` switches the on-screen text to English.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
