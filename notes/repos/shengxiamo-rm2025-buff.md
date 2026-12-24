# rm2025-buff: training recipe for a 2025 power rune keypoint model (YOLOv8n-pose)

<!-- source: https://github.com/shengxiamo/rm2025-buff -->
<!-- section: vision/energy-rune -->
<!-- about: Recipe for training a YOLOv8n-pose model to detect 5 keypoints on the 2025 power rune, from GMaster 2023 pretraining to OpenVINO export and quantization. -->

Scripts and commands to train a YOLOv8n-pose model that finds 5 keypoints on the 2025 RoboMaster power rune. It pretrains on older rune data, then fine-tunes on relabeled images. The team is not named. The README covers training and export only, not aiming or robot integration.

[Repository](https://github.com/shengxiamo/rm2025-buff) · Python · 2025 · license: MIT · last change 2025-01-12 · **[Code tour](../code-tours/shengxiamo-rm2025-buff.md)**

## What you need

- Python with the YOLOv8 `yolo` command line tool (version not stated)
- Starting weights `yolov8n-pose.pt`
- GMaster 2023 open-source keypoint dataset (Xi'an Jiaotong-Liverpool University)
- Label Studio, recommended for labeling
- OpenVINO with the `mo` model conversion tool (version not stated)
- Your own labeled rune images for fine-tuning

## Build and run

1. Get the GMaster 2023 dataset from github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023.
2. Convert and split it: `python ./scripts/split_data.py --data ./datasets/buff_data --ratio 0.8 --output ./datasets/buff_format`
3. Pretrain: `yolo pose train data=buff.yaml model=yolov8n-pose.pt epochs=200 batch=32 imgsz=640 iou=0.7 max_det=10 kobj=10 rect=True name=buff`
4. Label rune images with 5 keypoints in Label Studio and export as JSON-MIN. Set the JSON, image and output paths in `create_dataset.py`, then run it.
5. Split that output: `python ./scripts/split_data.py --data ./datasets/new_buff_data --ratio 0.8 --output ./datasets/new_buff_format`
6. Fine-tune: point `buff.yaml` at the new dataset and repeat the training command with `model=` set to your pretrained `best.pt`. The README uses `/runs/buff/weights/best.pt`; use the path YOLO prints on your machine.
7. Check results: set the model and image or video paths in `scripts/predict_yolo.py` or `scripts/predict_video_yolo.py`, then run it.
8. Export: `yolo export model=models/best.pt format=onnx dynamic=False half=True simplify=True opset=13`, then `mo --input_model ./models/best.onnx --output_dir ./models`, then `python ./scripts/ov_quantize.py`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/shengxiamo/rm2025-buff/blob/main/README.md) | Full workflow in Chinese: pretraining, labeling, fine-tuning, validation, export |
| [`buff.yaml`](https://github.com/shengxiamo/rm2025-buff/blob/main/buff.yaml) | Dataset configuration passed to the training command; edit the dataset path here |
| [`scripts/`](https://github.com/shengxiamo/rm2025-buff/tree/main/scripts) | Dataset conversion and splitting, prediction and OpenVINO quantization scripts |
| [`models/`](https://github.com/shengxiamo/rm2025-buff/tree/main/models) | Model folder used by the export commands; contents not listed |
| [`args.yaml`](https://github.com/shengxiamo/rm2025-buff/blob/main/args.yaml) | Configuration file not explained in the README; the name matches the settings file YOLO saves per training run |
| [`input/`](https://github.com/shengxiamo/rm2025-buff/tree/main/input) | Not described in the README |
| [`LICENSE`](https://github.com/shengxiamo/rm2025-buff/blob/main/LICENSE) | MIT license text |

## Good to know

- Old rune images can be reused for the 2025 rune: ignore the glowing outer outline and relabel 5 redefined keypoints. The author reports that a model trained this way recognizes the new rune.
- No accuracy, inference speed or dataset size is given, so the claim that it works on the 2025 rune has no numbers behind it.
- The README does not say which 5 points to label or in what order. Check `buff.yaml` and `create_dataset.py` before labeling.
- The README says the relabeled set must be made by hand and gives no download link for the author's labels.
- The README does not say whether trained weights are included. Check `models/` before planning to skip training.
- The introduction mentions predicting rune motion, but the README has no steps for rotation prediction, trajectory or gimbal control.
- Dataset paths depend on your YOLO settings, and several scripts need paths edited in the source before they run.
- No package versions or requirements file are listed. The `mo` command exists only in some OpenVINO releases, so check yours before exporting.
- MIT license on this repository. The GMaster dataset is a separate project, so check its terms. Created and last changed on 2025-01-12, with 1 star.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
