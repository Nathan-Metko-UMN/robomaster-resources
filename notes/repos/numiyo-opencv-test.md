# OpenCV_Test: beginner OpenCV exercises up to armor plate detection (team unknown, 2026)

<!-- source: https://github.com/numiyo/OpenCV_Test -->
<!-- section: vision/tutorials -->
<!-- about: Python OpenCV exercises for vision group beginners, from preprocessing and HSV color segmentation to digit recognition and armor plate detection on still images. -->

Python solutions to a vision group's OpenCV skills test: preprocessing, red/blue segmentation, shape and printed digit recognition, armor plate location and a tuning tool. It works on still images, not on a robot. The author marks all required and optional tasks as done; no team is named.

[Repository](https://github.com/numiyo/OpenCV_Test) · Python · 2026 · license: MIT · last change 2026-02-01

## What you need

- Python 3.7+
- OpenCV 4.5+ (`opencv-python`)
- NumPy 1.19+
- Windows, Linux or macOS (setup commands are given for all three)

## Build and run

1. Optional: create a virtual environment with `python -m venv venv`, then activate it with `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Linux/Mac).
2. Install the libraries: `pip install opencv-python numpy`
3. Enter the source folder with `cd src`; the commands below use paths relative to it.
4. Start the interactive mode with `python main.py`, or run every test with `python main.py -t all`.
5. Run one test: `python main.py -t armor -i ../images/armor_test.jpg -c blue`. Other `-t` values are `preprocess`, `color` and `shape`, each with its own image.
6. Open the trackbar tuner: `python main.py --tuner ../images/color_test.jpg color`
7. Regenerate the test images: `python main.py --generate`
8. Modules also run alone, for example `python armor_detection.py ../images/armor_test.jpg blue`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/numiyo/OpenCV_Test/blob/main/README.md) | Chinese overview: task list, commands, processing steps and parameter tables |
| `src/main.py` | Entry point with interactive and command-line modes; also runs the lighting and occlusion tests |
| `src/basic_preprocessing.py` | Grayscale conversion, Gaussian blur and histogram equalization |
| `src/color_detection.py` | HSV red/blue segmentation, noise removal and contour labels |
| `src/shape_number_recognition.py` | Shape classification and printed digits 0-9 by template matching |
| `src/armor_detection.py` | Light bar search, pairing and armor plate corner location |
| `src/parameter_tuner.py` | OpenCV trackbar window for tuning parameters |
| `src/generate_test_images.py` | Script that creates the test images |
| [`images/`](https://github.com/numiyo/OpenCV_Test/tree/main/images) | Test images, with `lighting/` and `occlusion/` subfolders for robustness tests |

## Good to know

- Armor plate detection filters by color, finds light bars and pairs them. A pair needs an angle difference under 15 degrees, a height difference under 30% and a plausible spacing-to-height ratio; non-maximum suppression removes duplicates.
- Starting HSV ranges: red H 0-10 and 160-179, blue H 100-130, both with S and V 100-255; green H 40-80 with S and V 50-255. Red needs two ranges because its hue wraps around 0.
- Other listed settings: 5x5 kernel with 1 iteration for morphological opening and closing, Canny thresholds 50 and 150, 5x5 Gaussian kernel.
- Shapes are classified by contour vertex count: 3 to 6 vertices give triangle to hexagon, and more than 6 gives circle or ellipse by circularity. Digits use template matching, with no OCR library.
- Tests are only marked as passed. The README gives no recognition rates, frame rates or position errors, although it says the lighting and occlusion tests report recognition rates.
- The repository includes a script that generates test images, and the README does not mention real match footage. Expect to retune for a real camera.
- The README describes no live camera input, distance estimation, target tracking, trajectory calculation or gimbal communication, so this is not a complete auto-aim system.
- The README tree shows `output/` and `docs/`, but neither is in the repository's top-level listing.
- MIT license. The author describes the code as assessment practice for learning and says to adjust parameters for real use. Created and last changed on 2026-02-01.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
