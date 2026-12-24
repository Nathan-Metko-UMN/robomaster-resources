# Code tour: rm2025-buff: training recipe for a 2025 power rune keypoint model (team not known)

<!-- source: https://github.com/shengxiamo/rm2025-buff -->
<!-- section: vision/energy-rune -->
<!-- about: Scripts and commands to train a YOLOv8n-pose model on 5 power rune keypoints for 2025, then export and quantize it for OpenVINO; several scripts need fixes. -->

Python scripts and commands for a PC that train YOLOv8n-pose to find the power rune with 5 keypoints, then export and quantize it for OpenVINO. It is a recipe with rough scripts: several need path or logic fixes, and there is no rotation prediction, pose solving or robot code.

[Repository](https://github.com/shengxiamo/rm2025-buff) · 2025 · license: MIT · commit `00adf46` of 2025-01-12 · [README notes](../repos/shengxiamo-rm2025-buff.md)

## How it runs

1. Get old data: `README.md` starts from the GMaster 2023 dataset (YOLO-of-RoboMaster-Keypoints-Detection-2023), placed in `datasets/buff_data` with `images` and `labels` folders.
2. Split: `scripts/split_data.py` copies files into `train` and `test` folders under `--output`, with `--ratio 0.8`. It only copies files and does not change the label format.
3. Pretrain: the `yolo pose train` command in `README.md` reads `buff.yaml` (4 classes, `kpt_shape: [5, 2]`) and starts from `yolov8n-pose.pt`: 200 epochs, batch 32, image size 640, `kobj=10`.
4. Relabel: `README.md` says to mark 5 new keypoints on old rune images in Label Studio, ignore the outer glowing outline, and export as JSON-MIN. It reports that the trained model then recognizes the new rune.
5. Convert: `scripts/create_datasets.py` reads `label.json` and writes one text line per image: class, box center, width, height, then 5 x,y points, all scaled to 0..1.
6. Check labels: `scripts/seesee.py` draws the box and points numbered 1 to 5 from `new_buff_data/`. Press `e` for next, `q` for previous, `x` to quit.
7. Fine-tune: split the new data with `scripts/split_data.py`, change the path in `buff.yaml`, and run the same training command from `README.md` with the pretrained `best.pt` as the model.
8. Test: `scripts/predict_yolo.py` (one image) and `scripts/predict_video_yolo.py` (video) resize the input to 640x480, run the `.pt` model, and show the annotated result with timing in ms.
9. Export: `README.md` gives `yolo export` to ONNX (opset 13, `half=True`, `simplify=True`), then `mo` to convert the ONNX file to OpenVINO.
10. Quantize: `scripts/ov_quantize.py` loads `models/buff-1.xml`, calibrates NNCF on up to 300 labeled images, and saves `models/buff-1_quantized.xml`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/shengxiamo/rm2025-buff/blob/00adf46b53ddc19bb1852b395e75706bb3750154/README.md) | The full recipe in Chinese: data, pretraining, relabeling, fine-tuning, export and quantization commands |
| [`buff.yaml`](https://github.com/shengxiamo/rm2025-buff/blob/00adf46b53ddc19bb1852b395e75706bb3750154/buff.yaml) | Dataset config: `path: buff_format`, `train`/`test` folders, 5 keypoints with x,y only, classes `RR`, `RW`, `BR`, `BW` |
| [`args.yaml`](https://github.com/shengxiamo/rm2025-buff/blob/00adf46b53ddc19bb1852b395e75706bb3750154/args.yaml) | Full list of Ultralytics training settings, including loss weights and augmentation |
| [`scripts/split_data.py`](https://github.com/shengxiamo/rm2025-buff/blob/00adf46b53ddc19bb1852b395e75706bb3750154/scripts/split_data.py) | Random train/test split by copying files; options `--data`, `--ratio`, `--output` |
| [`scripts/create_datasets.py`](https://github.com/shengxiamo/rm2025-buff/blob/00adf46b53ddc19bb1852b395e75706bb3750154/scripts/create_datasets.py) | Converts the Label Studio JSON export to YOLO keypoint label files |
| [`scripts/label.json`](https://github.com/shengxiamo/rm2025-buff/blob/00adf46b53ddc19bb1852b395e75706bb3750154/scripts/label.json) | Label file in the tree with the name `create_datasets.py` reads; its content was not shown for this tour |
| [`scripts/seesee.py`](https://github.com/shengxiamo/rm2025-buff/blob/00adf46b53ddc19bb1852b395e75706bb3750154/scripts/seesee.py) | Viewer that draws boxes and numbered keypoints to check labels by eye |
| [`scripts/predict_yolo.py`](https://github.com/shengxiamo/rm2025-buff/blob/00adf46b53ddc19bb1852b395e75706bb3750154/scripts/predict_yolo.py) | Runs a `.pt` model on one image and shows the result |
| [`scripts/predict_video_yolo.py`](https://github.com/shengxiamo/rm2025-buff/blob/00adf46b53ddc19bb1852b395e75706bb3750154/scripts/predict_video_yolo.py) | Runs a `.pt` model on a video, frame by frame; `q` quits |
| [`scripts/ov_quantize.py`](https://github.com/shengxiamo/rm2025-buff/blob/00adf46b53ddc19bb1852b395e75706bb3750154/scripts/ov_quantize.py) | NNCF quantization of the OpenVINO model, with the `CustomDataset` image loader |
| [`scripts/predict_ov.py`](https://github.com/shengxiamo/rm2025-buff/blob/00adf46b53ddc19bb1852b395e75706bb3750154/scripts/predict_ov.py) | OpenVINO CPU test on one image, still set up for a 4-keypoint armor plate model |
| [`scripts/change_label.py`](https://github.com/shengxiamo/rm2025-buff/blob/00adf46b53ddc19bb1852b395e75706bb3750154/scripts/change_label.py) | Side tool not in the README: turns 5-point labels into 14-point segmentation outlines and splits them |
| [`models/buff-1_quantized.xml`](https://github.com/shengxiamo/rm2025-buff/blob/00adf46b53ddc19bb1852b395e75706bb3750154/models/buff-1_quantized.xml) | Quantized OpenVINO model description; its content was not shown for this tour |
| [`LICENSE`](https://github.com/shengxiamo/rm2025-buff/blob/00adf46b53ddc19bb1852b395e75706bb3750154/LICENSE) | MIT license |

## To run it on your robot

- `buff.yaml`: set `path` to your split dataset. The file says `buff_format`, while the README writes to `./datasets/buff_format` and `./datasets/new_buff_format`.
- `scripts/create_datasets.py`: set the JSON path, the source image folder and the output folder. All are hard-coded and relative to the folder you run from.
- `scripts/predict_yolo.py` and `scripts/predict_video_yolo.py`: replace the author's Windows paths under `D:\PycharmProjects\rm_buff` and the `/input/video.mp4` path.
- `scripts/predict_ov.py`: change `model_path` from `models/armor-5.xml` and the `./input/sample.jpg` path, and take the last 10 values instead of `pred[:, -8:]` for this 5-point model. The `kpt_shape` variable there is never used.
- `scripts/ov_quantize.py`: change `./models/buff-1.xml` and `data_path`. The README export starts from `best.onnx`, so rename the converted model or edit the script.
- `buff.yaml`: if you use other classes or keypoints, change `names` and `kpt_shape`, then also `classify` and the fixed 5-point code in `scripts/create_datasets.py`.
- Training command in `README.md`: `batch=32` and `imgsz=640` may need to change for your GPU, and the fine-tune model path `/runs/buff/weights/best.pt` must point to your own run.

## Worth reusing

- Two-stage recipe in `README.md`: pretrain on old rune data, then fine-tune on relabeled images. Needs Ultralytics and the GMaster 2023 dataset.
- `scripts/seesee.py`: quick label viewer for YOLO keypoint files. Needs only OpenCV; draws one object per image and expects `.jpg` files.
- `scripts/ov_quantize.py`: short NNCF quantization example with a folder-based image loader. Needs `nncf`, `openvino`, `torch`, `torchvision` and Pillow.
- `preprocess` and `postprocess` in `scripts/predict_ov.py`: run a YOLOv8 pose model in OpenVINO. Needs `ultralytics` and `torch`; fix the keypoint count first.
- `get_keypoints` in `scripts/change_label.py`: projects a fixed outline into the image from 4 keypoints. Needs OpenCV and labels in the original 5-point order.
- Label conversion in `scripts/create_datasets.py`: turns Label Studio percent values into YOLO 0..1 values. Fix its path and check bugs first.

## Watch out

- `scripts/split_data.py` samples `images` and `labels` separately, so an image and its label can land in different sets. Split by shared file name before training. There is also no fixed random seed.
- `scripts/create_datasets.py` creates `datasets/buff_data/` but writes to `new_buff_data/`, which must already exist. It also puts the image name into the source path twice, so reads fail with a normal folder.
- The 5-point check in `scripts/create_datasets.py` counts the fields of the first keypoint, not the number of keypoints. It can reject good labels, and skipped items leave an empty `.txt` file.
- `scripts/create_datasets.py` uses only the first box in each image and imports an unused name from `sympy`, so that package must be installed. The README calls the file `create_dataset.py`.
- The README intro mentions prediction, but no shown file predicts rune rotation, solves its position or talks to a robot. You get image keypoints only.
- The README does not state the order of the 5 keypoints or what `RR`, `RW`, `BR` and `BW` mean. Use `scripts/seesee.py` to see the order in labeled data.
- The tree used for this tour names 16 of 20 files. It shows no `.pt` or `.bin` weights, `models/buff-1.xml` or requirements file, so check the repository. You may have to train your own model and work out package versions.
- `args.yaml` has `fliplr: 0.5`, but `buff.yaml` has no `flip_idx` to swap left and right points. Check how your Ultralytics version handles this.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
