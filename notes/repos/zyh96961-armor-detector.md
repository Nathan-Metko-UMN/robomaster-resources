# armor-detector: six-stage armor plate detection pipeline and data filter toolkit in Python

<!-- source: https://github.com/ZYH96961/armor-detector -->
<!-- section: vision/armor-detection -->
<!-- about: Python armor plate vision pipeline from OpenVINO-to-ONNX conversion through YOLO, PnP and Foxglove display, plus a separate JSON-configured data filter toolkit. -->

Two independent Python modules: an offline-capable armor plate vision chain (model conversion, YOLO detection, video-serial sync, PnP, coordinate transform, Foxglove display) and a JSON-configured data filter toolkit. Published by GitHub user ZYH96961; team, season and target robot are not stated.

[Repository](https://github.com/ZYH96961/armor-detector) · Python · license: not stated · last change 2026-12-18

## What you need

- Python 3.8+
- `filters/`: standard library only
- `armor_detector/`: `numpy`, `opencv-python`, `onnx` for some modules (no versions given)
- Your own ONNX armor detection model and a video file for offline PnP
- Optional: ROS2 Humble and `foxglove_bridge`, only for the live node
- Optional: Foxglove Studio for display

## Build and run

1. Install the libraries: `pip install numpy opencv-python onnx`
2. Check stages without ROS2 or video: in `armor_detector`, run `python3 PnP_solving/main.py --selftest`. Do the same for `Coordinate_transform_and_TF/main.py` and `Foxglove_visualization_and_tuning/main.py`.
3. Solve poses offline: `python3 PnP_solving/main.py <model.onnx> <video.mp4> --frames 0,60,120 --out pnp_results.csv`
4. Start the live ROS2 node: `bash Foxglove_visualization_and_tuning/ros2_node/start_foxglove.sh`, then connect Foxglove Studio to `ws://localhost:8765`
5. Try the filters: in `filters`, run `python run.py --list` to see plugins and `python run.py --demo` to run all four on synthetic data
6. Edit `filters/config.json`: in each field's `pipeline`, set `enabled`, `order` and `params` for each plugin
7. Filter a CSV: `python run.py --input ../armor_detector/frame_pose.csv --output output/frame_pose_filtered.csv`. Results are added as `*_filtered` columns.
8. Create before/after SVG plots and a report: `python visualize.py`

## Where things are

| Path | What is there |
|---|---|
| `armor_detector/README.md` | Detailed documentation for the vision pipeline |
| `armor_detector/IR_to_ONNX/` | Stage 1: OpenVINO IR to ONNX conversion, opset downgrade, compatibility cleanup |
| `armor_detector/Processing_and_converting_image_information/` | Stage 2: YOLO preprocessing, inference and postprocessing |
| `armor_detector/Synchronizing_video_and_serial_data/` | Stage 3: matching video timestamps to serial data |
| `armor_detector/PnP_solving/` | Stage 4: armor plate corners to pose |
| `armor_detector/Coordinate_transform_and_TF/` | Stage 5: camera frame to `base_link`, TF tree |
| `armor_detector/Foxglove_visualization_and_tuning/` | Stage 6: display data, ROS2 node, live parameter tuning |
| `armor_detector/LOGGING.md` | Log level conventions; the shared framework is in `logging_config.py` |
| `filters/README.md` | Filter theory, reasons for the choices, measured results |
| `filters/config.json` | Selects which filters run, their order and parameters |
| `filters/base.py` | Filter base class and plugin registry |
| `filters/plugins/` | Kalman, moving average, low-pass and EMA filters |

## Good to know

- The README reports 50.8% less pitch jitter and 76.6% less yaw jitter after filtering. It does not give the test conditions, the filter used or the added delay; it points to `filters/README.md` for details.
- Data files, logs, images and build output are excluded by `.gitignore`. The sample input `frame_pose.csv` may therefore be missing, so start with `--demo` or supply your own CSV.
- The README does not mention a supplied model or video. Expect to bring both, and check that your model's output format matches the stage 2 postprocessing.
- To add a filter, put a `.py` file in `filters/plugins/` that inherits from `Filter` and uses the `@register` decorator. The main program needs no changes.
- The README does not say where to set camera calibration, armor plate dimensions or the camera to `base_link` offset. Find and check these in the code before using it on another robot.
- The README describes no target tracking, trajectory compensation, gimbal control or firing logic, so do not assume this is a complete auto-aim system.
- No camera, onboard computer, inference speed or detection accuracy is stated.
- No license is stated. Ask the author about terms before reusing the code.
- The README names `dev/vision-team` as the vision group's development branch and `main` as the main branch. The repository was created and last changed on 2026-12-18, with 0 stars.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
