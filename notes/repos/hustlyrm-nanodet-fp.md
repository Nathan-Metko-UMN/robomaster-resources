# Nanodet_FP: four-point armor plate detector based on NanoDet-Plus (HUST LYRM)

<!-- source: https://github.com/HUSTLYRM/Nanodet_FP -->
<!-- section: vision/armor-detection -->
<!-- about: HUST LYRM training code that adds four corner points to NanoDet-Plus for armor plate detection, with ONNX export and an OpenVINO C++ demo. -->

Python training code from HUST LYRM that modifies NanoDet-Plus to output four corner points of an armor plate along with the bounding box. It covers training, ONNX export and OpenVINO inference. It is a detector only; no gimbal control or trajectory code is listed.

[Repository](https://github.com/HUSTLYRM/Nanodet_FP) · Python · LANGYA (Huazhong University of Science and Technology) · license: Apache-2.0 · last change 2024-03-02

## What you need

- Linux or macOS (upstream NanoDet requirement)
- CUDA: README lists both >= 10.0 and >= 10.2
- Python: README lists both >= 3.6 and >= 3.7; its conda example uses 3.8
- PyTorch: README lists both >= 1.9 and >= 1.10.0, < 2.0.0
- PyTorch Lightning (README news mentions 1.7 and 1.9)
- OpenVINO, for the C++ demo and model conversion
- Your own armor plate images with four-point labels

## Build and run

1. Create the environment: `conda create -n nanodet python=3.8 -y`, then `conda activate nanodet`.
2. Install PyTorch: `conda install pytorch torchvision cudatoolkit=11.1 -c pytorch -c conda-forge`.
3. Clone HUSTLYRM/Nanodet_FP. The clone command in the README points to the original RangiLyu/nanodet, which lacks the four-point changes.
4. In the repository folder run `pip install -r requirements.txt`, then `python setup.py develop`.
5. Edit `config/nanodet-plus-m_320-voc.yml`: `save_dir`, `num_classes`, the train and val paths, GPU ids, batch size and learning rate.
6. Train: `python tools/train.py config/nanodet-plus-m_320-voc.yml`. View logs with `tensorboard --logdir ./` in the save folder.
7. Export: `python tools/export_onnx.py --cfg_path ${CONFIG_PATH} --model_path ${PYTORCH_MODEL_PATH}`.
8. Convert for OpenVINO: `python3 mo.py --input_model <model.onnx> --output_dir <folder>`. Then see `demo_openvino/README.md`.

## Where things are

| Path | What is there |
|---|---|
| [`config/nanodet-plus-m_320-voc.yml`](https://github.com/HUSTLYRM/Nanodet_FP/blob/main/config/nanodet-plus-m_320-voc.yml) | Config used in the team's training command |
| [`nanodet/model/head/nanodet_plus_head.py`](https://github.com/HUSTLYRM/Nanodet_FP/blob/main/nanodet/model/head/nanodet_plus_head.py) | NanoDet-Plus detection head; the README says the head gained corner point output channels |
| [`nanodet/model/loss/wing_loss.py`](https://github.com/HUSTLYRM/Nanodet_FP/blob/main/nanodet/model/loss/wing_loss.py) | Wing loss, added by the team |
| [`nanodet/model/loss/polygon_iou_loss.py`](https://github.com/HUSTLYRM/Nanodet_FP/blob/main/nanodet/model/loss/polygon_iou_loss.py) | Polygon IoU loss, added in v0.2.0 |
| [`nanodet/data/transform/warp.py`](https://github.com/HUSTLYRM/Nanodet_FP/blob/main/nanodet/data/transform/warp.py) | Image warping, with the added `warp_points()` function |
| [`nanodet/data/dataset/`](https://github.com/HUSTLYRM/Nanodet_FP/tree/main/nanodet/data/dataset) | Dataset loaders (COCO and XML files) |
| [`nanodet/model/module/nms.py`](https://github.com/HUSTLYRM/Nanodet_FP/blob/main/nanodet/model/module/nms.py) | Non-maximum suppression, changed in v0.2.1 |
| [`tools/`](https://github.com/HUSTLYRM/Nanodet_FP/tree/main/tools) | Training, testing, inference and export scripts |
| [`demo_openvino/`](https://github.com/HUSTLYRM/Nanodet_FP/tree/main/demo_openvino) | C++ OpenVINO inference demo with its own README |
| [`docs/`](https://github.com/HUSTLYRM/Nanodet_FP/tree/main/docs) | Config reference, update notes and a PDF on the conversion to a four-point model |

## Good to know

- The README gives no accuracy or speed for the armor plate model. Its benchmark tables are upstream NanoDet results on COCO, not RoboMaster data.
- No dataset or trained armor plate weights appear in the file list or README. The linked weights are upstream COCO models.
- Corner points have no label assignment of their own. They reuse the bounding box assignment, which the authors chose for simplicity.
- The authors warn that the data augmentation in this repository is not sufficient.
- For keypoint evaluation, the local `cocoeval` may need editing: it defaults to 17 keypoints, and the README says to set the weights to [0.25, 0.25, 0.25, 0.25].
- Label format is unclear. The README says it mainly supports the YOLO format used by SJTU, but v0.1.0 describes XML labels, and the listed loaders are only COCO and XML.
- Some files named in the README are not in the file list: `evaluator/coco_keypoints.py`, `config/nanodet-plus-m_416-yolo.yml`, and the ncnn, MNN and Android demo folders.
- The authors call their PDF incomplete and advise reading the code, where TODO tags mark the changed places.
- License is Apache-2.0. The last change was 2024-03-02. The README names CenterNet and RTMDet as possible later alternatives.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
