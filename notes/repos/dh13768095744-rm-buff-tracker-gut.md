# RM_Buff_Tracker_GUT: classical power rune tracker, Guilin Univ. of Technology, 2023

<!-- source: https://github.com/DH13768095744/RM_Buff_Tracker_GUT -->
<!-- section: vision/energy-rune -->
<!-- about: Python power rune tracker and predictor using thresholding and box overlap, with no classifier; needs the first frame's boxes and reports 86 FPS on an i5-8300H. -->

Python demo that tracks the power rune's center R and blades in video using only thresholding and box overlap, then predicts rune motion. Written by one member of team Qunxing, Guilin University of Technology. Shared to show the method; it runs on recorded video, not as a full auto-aim system.

[Repository](https://github.com/DH13768095744/RM_Buff_Tracker_GUT) · Python · Stellaris (Guilin University of Technology) · 2023 · license: MIT · last change 2023-11-18

## What you need

- Python (cached files in the repository come from CPython 3.8)
- OpenCV-Python (author used 4.7.0)
- NumPy
- Matplotlib
- SciPy
- Windows 10 (author's system; others may need retuning)
- Test videos, downloaded separately from Baidu Pan

## Build and run

1. Install the four libraries: OpenCV-Python, NumPy, Matplotlib and SciPy. No `requirements.txt` is listed.
2. Download the test videos from the Baidu Pan link in `readme.md` (extraction code 6666).
3. Put each video in its matching folder under `examples/`, next to that folder's `parameter.yaml`.
4. For prediction, run `predict_example_main.py`; its `LIST` holds the five configurations in `examples/example_for_prediction/`.
5. For tracking only, `main.py` appears to be the entry point; the README does not name the script.
6. When the first selection window opens, draw a box around the center R and press Enter.
7. In the second window, draw a box around the blade to be hit and press Enter. Tracking starts from these two boxes.
8. If tracking fails, adjust `parameter.yaml`: HSV limits, dilation `kernel`, `outsideRate`, `insideRate` and the `MayBeTarget` size tolerances.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/DH13768095744/RM_Buff_Tracker_GUT/blob/main/readme.md) | Method, parameters, usage and video links, in Chinese |
| [`predict.md`](https://github.com/DH13768095744/RM_Buff_Tracker_GUT/blob/main/predict.md) | Prediction method added on 2023-08-01: difference-based sine fitting |
| [`predict_example_main.py`](https://github.com/DH13768095744/RM_Buff_Tracker_GUT/blob/main/predict_example_main.py) | Entry point for the prediction demo |
| [`main.py`](https://github.com/DH13768095744/RM_Buff_Tracker_GUT/blob/main/main.py) | Top-level script, probably the tracking demo |
| [`utils/buffTracker.py`](https://github.com/DH13768095744/RM_Buff_Tracker_GUT/blob/main/utils/buffTracker.py) | Rune tracker module, judging by its name |
| [`utils/angleProcessor.py`](https://github.com/DH13768095744/RM_Buff_Tracker_GUT/blob/main/utils/angleProcessor.py) | Angle processing module, judging by its name |
| [`utils/dataProcessor.py`](https://github.com/DH13768095744/RM_Buff_Tracker_GUT/blob/main/utils/dataProcessor.py) | Data processing module, judging by its name |
| [`utils/parameterUtils.py`](https://github.com/DH13768095744/RM_Buff_Tracker_GUT/blob/main/utils/parameterUtils.py) | Parameter file helpers, judging by its name |
| [`set_parameter.py`](https://github.com/DH13768095744/RM_Buff_Tracker_GUT/blob/main/set_parameter.py) | Probably the parameter tuning script; not described in the README |
| [`check.py`](https://github.com/DH13768095744/RM_Buff_Tracker_GUT/blob/main/check.py) | Purpose not described in the README |
| [`examples/`](https://github.com/DH13768095744/RM_Buff_Tracker_GUT/tree/main/examples) | Ten `parameter.yaml` files: five for tracking (8 mm and 12 mm lenses, red and blue, one old rune) and five for prediction (big and small rune) |

## Good to know

- The first frame's boxes for the center R and the target blade must be supplied. The demo asks for them by mouse; the author suggests an object detector for real use. If they are wrong, the tracker cannot correct itself.
- Center R tracking: threshold, dilate, filter boxes by size, then keep the box with the highest CIoU against the last frame. Everything else depends on not losing the R.
- Blade tracking: circles mask outside light and the inner flowing lights. Remaining boxes are shifted to the current R position and matched to the last frame by IoU. Unlit blade positions come from rotating the known box around the R in 72-degree steps.
- Blade state comes from logic, not a classifier. A single lit blade is the target; when another lights up, it becomes the target and the old target is marked as shot. A false match breaks this.
- Reported average is 86.46 FPS at 768 x 1280 on an i5-8300H CPU. Speed depends on resolution. The README text gives no figures for tracking or prediction accuracy.
- Dilation must join the flowing lights to the hit frame without joining them to the center R. A low camera frame rate can merge the R with the lights, which makes tracking fail.
- The author found a 12 mm lens easier to tune than an 8 mm lens. Results may also change with the operating system and OpenCV version.
- The README describes no camera driver, pose solving, embedded controller link or ROS interface. A team would need to add these to use it on a robot.
- MIT license. Last change was 2023-11-18, so check it against the current power rune before use. Test videos are not in the repository.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
