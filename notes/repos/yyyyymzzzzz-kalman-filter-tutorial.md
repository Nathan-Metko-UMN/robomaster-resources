# Kalman-Filter-Tutorial: Kalman filter lesson on 2D armor plate tracking, 2026 season

<!-- source: https://github.com/yyyyymzzzzz/Kalman-Filter-Tutorial -->
<!-- section: vision/prediction-ballistics -->
<!-- about: Kalman filter tutorial with a PDF, exercise and answer notebooks, and recorded data for tracking an armor plate in 2D. -->

Self-study tutorial for vision group members learning the Kalman filter through auto-aim. It has a PDF lesson, a fill-in notebook, an answer notebook, a script version and recorded armor plate data. It is teaching material, not robot code. The team is not stated.

[Repository](https://github.com/yyyyymzzzzz/Kalman-Filter-Tutorial) · Jupyter Notebook · 2026 · license: not stated · last change 2025-12-01

## What you need

- Python 3.7 or newer
- numpy
- opencv-python
- jupyter

## Build and run

1. Install the libraries: `pip install numpy opencv-python jupyter`.
2. Read `Kalman-Filter-Tutorial.pdf` for the lesson.
3. Open `kalman_filter_tutorial-todo.ipynb` in Jupyter and fill in the TODO blanks.
4. Compare your work with `kalman_filter_tutorial.ipynb`, which contains the answers.
5. Run it on both the uniform and shuffle data sets, checking that the video file paths are correct.
6. Change the noise parameters and watch how the tracking and prediction error respond.

## Where things are

| Path | What is there |
|---|---|
| [`Kalman-Filter-Tutorial.pdf`](https://github.com/yyyyymzzzzz/Kalman-Filter-Tutorial/blob/main/Kalman-Filter-Tutorial.pdf) | Written lesson |
| [`kalman_filter_tutorial-todo.ipynb`](https://github.com/yyyyymzzzzz/Kalman-Filter-Tutorial/blob/main/kalman_filter_tutorial-todo.ipynb) | Exercise notebook with blanks to fill in |
| [`kalman_filter_tutorial.ipynb`](https://github.com/yyyyymzzzzz/Kalman-Filter-Tutorial/blob/main/kalman_filter_tutorial.ipynb) | Complete notebook with answers |
| [`kalman_armor_tracker.py`](https://github.com/yyyyymzzzzz/Kalman-Filter-Tutorial/blob/main/kalman_armor_tracker.py) | Python script version of the tracker |
| `data/corners_uniform.txt` | Armor plate corner data, constant-speed motion |
| `data/corners_shuffle.txt` | Armor plate corner data, random motion |
| `data/video_uniform.mp4` | Video for the constant-speed data |
| `data/video_shuffle.mp4` | Video for the random-motion data |
| `scripts/draw_corners_on_video.py` | Helper script for visualizing data on the video |

## Good to know

- The filter state is [x, y, vx, vy] with a constant velocity model. It tracks in 2D; the README describes no 3D pose, spinning target model or trajectory compensation.
- README noise values: `POSITION_PROCESS_NOISE` = 1.0, `VELOCITY_PROCESS_NOISE` = 10.0, `MEASUREMENT_NOISE` = 10.0. `INITIAL_UNCERTAINTY` is also adjustable, but no value is given.
- Tuning advice: for steady motion, lower velocity process noise and raise measurement noise. For random motion, raise velocity process noise and lower measurement noise somewhat.
- The program predicts the position a set time ahead and compares it with the true later position to compute error. The README gives no error figures.
- Overlay colors: green is the current detection, blue the past track, magenta the current tracked position, red the predicted position, yellow the true future position.
- To use your own data, write one line per detection: `frame_id armor_idx color number conf conf_class x1 y1 x2 y2 x3 y3 x4 y4`. Armor plate detection itself is not described as part of the project.
- The Singer model for highly maneuverable targets is an optional advanced exercise. The README does not say whether a worked solution is included.
- The README is in Chinese. The language of the PDF and notebooks was not checked, so expect to need translation.
- No license is stated, so ask the author before reusing or redistributing the code. The last change was on 2025-12-01.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
