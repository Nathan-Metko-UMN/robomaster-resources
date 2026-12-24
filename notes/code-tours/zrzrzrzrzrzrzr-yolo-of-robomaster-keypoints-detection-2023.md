# Code tour: GMaster 2023 (XJTLU): YOLOv7 keypoint models for armor plates and power rune

<!-- source: https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023 -->
<!-- section: vision/armor-detection -->
<!-- about: YOLOv7-based training code and C++ OpenVINO inference for armor plate, power rune and vision marker detection, by GMaster (XJTLU), 2023 season. -->

Python training code and a C++ OpenVINO demo that detect armor plates (4 keypoints, 14 classes), the power rune (5 keypoints, 4 classes) and vision marker boards (boxes only). Trained on Ubuntu 20.04 with GPUs, run on an Intel NUC 11. The file tree has no weights, tracking, pose solving or robot communication.

[Repository](https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023) · GMaster (Xi'an Jiaotong-Liverpool University) · 2023 · license: Apache-2.0 · commit `c517731` of 2023-08-30 · [README notes](../repos/zrzrzrzrzrzrzr-yolo-of-robomaster-keypoints-detection-2023.md)

## How it runs

1. Labels: `pre-processing_script/change_yolo_kpt.py` turns JSON annotations into text lines: class, x, y, w, h, then normalized keypoints sorted by point label. README order for armor is upper left, lower left, lower right, upper right.
2. Class IDs: `pre-processing_script/change_label.py` remaps a 16-class label set to the team order by rewriting files in place. `label_show.py` draws one labeled image to `label_show_sample.jpg` for checking.
3. Training start: `train.py` reads a dataset file from `data/`, a network file from `cfg/` and a `hyp.*.yaml`. It loads matching pretrained weights, then `check_anchors` tests the anchors unless `noautoanchor` is set.
4. Network: `Model` in `models/yolo.py` builds the layers from the YAML. The last layer is `IKeypoint` (box, class and x, y, confidence per keypoint) or `Detect` (boxes only), at strides 8, 16 and 32.
5. Training output: `train.py` sets up `weights/last.pt`, `weights/best.pt` and `results.txt` in the run folder. `test.py` computes precision, recall and mAP.
6. PC check: `detect.py` runs a `.pt` file on images, video or a stream, applies non-maximum suppression, and saves the drawn result.
7. Export: `export.py` writes TorchScript, ONNX (opset 12) and CoreML. By default it exports the three raw output heads, which is the format the C++ code decodes. The README then uses OpenVINO `mo` to make the xml and bin files.
8. C++ start: `C++_inference_openvino_kpt/demo_kpt.cpp` opens `red-win.MP4`, passes each frame to `yolo_kpt::work` and prints the time in ms.
9. C++ input: `work` in `yolov7_kpt.cpp` calls `letter_box` to resize and pad to `IMG_SIZE`, converts BGR to RGB, divides by 255 and runs the network.
10. C++ output: `generate_proposals` decodes each head with hard-coded anchors, `cv::dnn::NMSBoxes` removes overlaps, and `work` returns `Object` items with `rect`, `label`, `prob` and `kpt` in source image pixels.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023/blob/c517731346954093d982e78ef293928be7b3421d/README.md) | Label format, class tables, dataset sizes, hardware and commands. Several commands do not match the code; see the warnings. |
| [`data/armor/`](https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023/tree/c517731346954093d982e78ef293928be7b3421d/data/armor) | `armor_detect.yaml` and `armor_kpt.yaml` (14 classes, B1 to RS) and `hyp.armor.yaml` (keypoint loss gain 0.10, flips off). |
| [`data/winmill/`](https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023/tree/c517731346954093d982e78ef293928be7b3421d/data/winmill) | Power rune: `win_kpt.yaml` (RR, RW, BR, BW; first letter is red or blue, second is R for to be hit or W for already hit) and `hyp.win.yaml` (keypoint loss gain 0.5). |
| [`data/board/`](https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023/tree/c517731346954093d982e78ef293928be7b3421d/data/board) | Vision marker boards: `board_detect.yaml` (BA, BD, RA, RD) and `hyp.board.yaml`. |
| [`cfg/`](https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023/tree/c517731346954093d982e78ef293928be7b3421d/cfg) | Network files per target: YOLOv8-style or ShuffleNet backbones, some with `SimAM` attention. Each holds `nc` and nine anchors. Only the keypoint files have `nkpt`; `shufflenet-0.5-armor.yaml` and the board file detect boxes only. |
| [`pre-processing_script/`](https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023/tree/c517731346954093d982e78ef293928be7b3421d/pre-processing_script) | Label conversion, class remapping, renaming, label drawing, anchor clustering and dataset split. The source of `split_dataset.py` was not shown. |
| [`train.py`](https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023/blob/c517731346954093d982e78ef293928be7b3421d/train.py) | Training entry point: model, optimizer, EMA, data loaders, anchors, resume and hyperparameter evolution. |
| [`models/yolo.py`](https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023/blob/c517731346954093d982e78ef293928be7b3421d/models/yolo.py) | `Detect`, `IKeypoint`, `Model` and the parser that builds a network from YAML. |
| [`models/common.py`](https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023/blob/c517731346954093d982e78ef293928be7b3421d/models/common.py) | Building blocks, including `C2f` and `SimAM`. Basic layers are in `models/basic.py`, where `Conv` uses `FReLU`. |
| [`models/Models/`](https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023/tree/c517731346954093d982e78ef293928be7b3421d/models/Models) | `shufflenet.py` (`CBRM`, `Shuffle_Block`) and `mobileone.py`, the small backbones. |
| [`test.py`](https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023/blob/c517731346954093d982e78ef293928be7b3421d/test.py) | Evaluation on a train, val or test set, with speed and image size studies. |
| [`detect.py`](https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023/blob/c517731346954093d982e78ef293928be7b3421d/detect.py) | Python inference on images, video and streams. |
| [`export.py`](https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023/blob/c517731346954093d982e78ef293928be7b3421d/export.py) | Export to TorchScript, ONNX and CoreML. |
| [`C++_inference_openvino_kpt/yolov7_kpt.h`](https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023/blob/c517731346954093d982e78ef293928be7b3421d/C%2B%2B_inference_openvino_kpt/yolov7_kpt.h) | C++ settings as macros (mode, image size, thresholds, device, model path) and the class names for each mode. |
| [`C++_inference_openvino_kpt/yolov7_kpt.cpp`](https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023/blob/c517731346954093d982e78ef293928be7b3421d/C%2B%2B_inference_openvino_kpt/yolov7_kpt.cpp) | Preprocessing, OpenVINO inference, head decoding, box filtering and drawing. The anchors are hard-coded here. |
| [`DH_camera_read/`](https://github.com/zRzRzRzRzRzRzR/YOLO-of-RoboMaster-Keypoints-Detection-2023/tree/c517731346954093d982e78ef293928be7b3421d/DH_camera_read) | Separate C++ recorder for DH industrial cameras through `GxIAPI.h`. `radar()` saves two cameras to AVI files. |

## To run it on your robot

- `data/*/*.yaml`: replace the absolute dataset paths under `/media/zr/` and `/root/autodl-tmp/`. Keep the `names` order equal to the class IDs in your labels.
- `cfg/`: set `nkpt` to your keypoint count. `train.py` replaces `nc` with the dataset value, but the code shown does not do this for `nkpt`.
- `pre-processing_script/change_anchor.py`: change the hard-coded dataset path, cluster count 24 and image size 1280. The network files here use 9 anchors.
- `yolov7_kpt.h`: set `DETECT_MODE` (0 armor, 1 rune, 2 board), `MODEL_PATH` (empty in all modes), `IMG_SIZE` (416) and `DEVICE` (`GPU`).
- `yolov7_kpt.h`: tune `CONF_THRESHOLD` (0.40) and `NMS_THRESHOLD` (0.10). Remove `VIDEO` on a robot without a display, because `work` opens a window.
- `yolov7_kpt.cpp`, `generate_proposals`: copy the anchors of your trained model into the array for your `IMG_SIZE`. Only 640, 416 and 320 have arrays.
- `export.py`: set `--weights`, `--img-size` (default 416 416) and `--device`. The default device is `1`, the second GPU.
- `DH_camera_read/include/DH_CAM.h`: set `LEFT_SN`, `RIGHT_SN`, `CAR_SN` and `REORD_PATH`. Exposure (20000) and gain (10) for `radar()` are in `src/DH_CAM.cpp`.

## Worth reusing

- `yolo_kpt` class (`yolov7_kpt.cpp` and `.h`): C++ decoder for YOLOv7 keypoint heads. Needs OpenCV and OpenVINO; the README lists version 2022.2.
- `IKeypoint` in `models/yolo.py`: keypoint head with a configurable point count. Needs PyTorch and `models/`. The YAML option `dw_conv_kpt: True` has no effect, because the parser does not pass it on.
- `change_label.py`: remaps class IDs across a folder of YOLO labels. Uses only the Python standard library; edit the two order lists.
- `DHCamera` in `CamWrapper.cpp`: opens a camera by serial number and gives frames through a callback. Needs the GxIAPI SDK, OpenCV and glog.
- `hyp.armor.yaml` and `hyp.win.yaml`: starting augmentation values with flips off, so left and right keypoints are not swapped.
- Power rune dataset of about 3,000 images, linked in the README on Baidu Netdisk. The armor dataset link in the README is blank.

## Watch out

- `cfg/armor/yolov8-0.5-SimAM-armor.yaml`, used in the README armor command, holds the rune settings: `nkpt: 5` and rune anchors. Fix both for 4-point armor. `shufflenet-SImAM-0.5-armor.yaml` has `nkpt: 4`.
- C++ anchors at `IMG_SIZE` 416 are the rune anchors. Armor or board models at 416 decode to wrong box sizes until you replace them. Board class names in `yolov7_kpt.h` also swap red and blue compared with `board_detect.yaml`.
- `letter_box` loses one row or column when the total padding is odd. A 1280x1024 frame at 416 gives 415 rows, and `work` then reads past the image. Fix the padding first.
- C++ keeps keypoint index 2 even outside the box and leaves it out of the drawn center; other keypoints outside the box become (0, 0). The README lists the rune R point last, so check your label order. Remove this rule for armor.
- `win_kpt.yaml` uses the training images as `val`, so rune mAP is measured on training data. `detect.py` and the C++ rune mode draw only class 0; the C++ armor and board modes draw nothing. Check the returned results, not the picture.
- README errors: `move_label.py` and `change_json.py` are not in the tree, `hyp.armor.yaml` is in `data/armor/`, and `export.py` has no `--iou-thres`, `--conf-thres` or `--max-wh`.
- `label_show.py` and `change_name.py` call module-level `@staticmethod` functions, which fails before Python 3.10; the README trains on 3.8.6. `change_label.py` can write IDs 14 and 15, which `train.py` rejects when `nc` is 14.
- Camera code: `car()` reads null left and right cameras, `g_pRaw8Buffer` is never allocated in the code shown (used for 10 and 12-bit formats), and frames must be 1280x1024. The author no longer maintains the repository.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
