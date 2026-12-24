# Code tour: robomaster-vision-benchmark: train and compare three armor plate detectors (2026)

<!-- source: https://github.com/GabrieleZhang/robomaster-vision-benchmark -->
<!-- section: vision/armor-detection -->
<!-- about: Python scripts to train YOLOv11-S, YOLO26-S and RT-DETR-L on armor plates and compare accuracy and speed on GPU and CPU; dataset and weights are not included. -->

Python scripts that train YOLOv11-S, YOLO26-S and RT-DETR-L on armor plates with Ultralytics, then measure accuracy and speed on an NVIDIA GPU and, through OpenVINO, on a CPU. They run on a PC, not a robot. No dataset, weights or robot code is included, and one script has a syntax error.

[Repository](https://github.com/GabrieleZhang/robomaster-vision-benchmark) · 2026 · license: not stated · commit `abe3fb4` of 2026-03-16

## How it runs

1. Pick a config in `configs/`: `yolov11.yaml`, `yolo26.yaml` or `rtdetr_l.yaml`. Each sets the model name, dataset path, 300 epochs, 640 px images, batch 16, optimizer, augmentation and output folder.
2. Run the matching script with `--config`: `train/yolov11-train.py`, `train/YOLO26-train.py` or `train/RTDETR-train.py`. The trainer class loads the YAML; `_validate_config()` exits if the dataset file is missing and creates the output folder.
3. In the same `train/` file, `train()` loads `pretrained_weights` if that path exists, otherwise `<model name>.pt` (COCO weights). It passes all settings to Ultralytics `model.train()` and logs the paths of `best.pt` and `last.pt`.
4. Check one YOLO model with `eval/eval_yolov11.py` or `eval/eval_yolo26.py`. `--data` runs `evaluate_accuracy()`, `--speed-test` runs `measure_speed()`, `--analyze` counts parameters. Results are only logged, not saved.
5. Check RT-DETR with `eval/eval_rtdetr.py --model --data`. `run_full_evaluation()` runs accuracy, small-object, latency (30 warm-up, 200 timed runs) and complexity steps, then writes `evaluation_results.json` beside the weights.
6. Compare all three on the GPU with `eval/benchmark_models.py`. `Benchmark.run()` does validation, 100 timed `predict()` calls and a `thop` FLOPs count per model. `export()` writes `benchmark.csv`, `table.tex` and `speed_accuracy.png`.
7. Export each `best.pt` to OpenVINO yourself; no script in the repository does this. `eval/benchmark_cpu_local.py` expects a folder with `best.xml` and `best.bin` for each model.
8. Run `eval/benchmark_cpu_local.py`. It compiles each model for `CPU`, does 50 warm-up and 300 timed runs on random input, prints mean latency, standard deviation and FPS, and writes `cpu_benchmark_results.csv`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/GabrieleZhang/robomaster-vision-benchmark/blob/abe3fb46429d765daaaba807c6a30efa8e9c68eb/README.md) | In English: result tables, test hardware, dataset summary (about 30,000 images, 20 classes, 80/20 split) and planned next steps. Its Project Structure section is empty. |
| [`configs/yolov11.yaml`](https://github.com/GabrieleZhang/robomaster-vision-benchmark/blob/abe3fb46429d765daaaba807c6a30efa8e9c68eb/configs/yolov11.yaml) | YOLOv11-S settings: optimizer `auto`, `lr0` 0.01, mosaic 1.0, no rotation. Comments list the sizes from n to x. |
| [`configs/yolo26.yaml`](https://github.com/GabrieleZhang/robomaster-vision-benchmark/blob/abe3fb46429d765daaaba807c6a30efa8e9c68eb/configs/yolo26.yaml) | YOLO26-S settings: optimizer `musgd`, `lr0` 0.01, mosaic 1.0, rotation 10 degrees. |
| [`configs/rtdetr_l.yaml`](https://github.com/GabrieleZhang/robomaster-vision-benchmark/blob/abe3fb46429d765daaaba807c6a30efa8e9c68eb/configs/rtdetr_l.yaml) | RT-DETR-L settings: `AdamW`, `lr0` 0.0001, mosaic off. Comments advise weak augmentation for this model. |
| [`train/yolov11-train.py`](https://github.com/GabrieleZhang/robomaster-vision-benchmark/blob/abe3fb46429d765daaaba807c6a30efa8e9c68eb/train/yolov11-train.py) | `YOLO11Trainer`: loads the YAML, checks paths and CUDA, calls `model.train()`, logs final metrics. Read this trainer first. |
| [`train/YOLO26-train.py`](https://github.com/GabrieleZhang/robomaster-vision-benchmark/blob/abe3fb46429d765daaaba807c6a30efa8e9c68eb/train/YOLO26-train.py) | `YOLO26Trainer`: nearly the same code, with different defaults and log text. |
| [`train/RTDETR-train.py`](https://github.com/GabrieleZhang/robomaster-vision-benchmark/blob/abe3fb46429d765daaaba807c6a30efa8e9c68eb/train/RTDETR-train.py) | `RTDETRTrainer`: same structure, using the Ultralytics `RTDETR` class. |
| [`eval/eval_yolov11.py`](https://github.com/GabrieleZhang/robomaster-vision-benchmark/blob/abe3fb46429d765daaaba807c6a30efa8e9c68eb/eval/eval_yolov11.py) | `YOLO11Evaluator`: accuracy, forward-pass speed, model size, and `test_nms_impact()`, which compares the bare forward pass with full `predict()`. |
| [`eval/eval_yolo26.py`](https://github.com/GabrieleZhang/robomaster-vision-benchmark/blob/abe3fb46429d765daaaba807c6a30efa8e9c68eb/eval/eval_yolo26.py) | `YOLO26Evaluator`: accuracy, forward-pass speed, model size, and `compare_with_yolo11()`, which times only YOLO26. |
| [`eval/eval_rtdetr.py`](https://github.com/GabrieleZhang/robomaster-vision-benchmark/blob/abe3fb46429d765daaaba807c6a30efa8e9c68eb/eval/eval_rtdetr.py) | `RoboMasterEvaluator`: four-step evaluation of RT-DETR with latency percentiles and a JSON report. |
| [`eval/benchmark_models.py`](https://github.com/GabrieleZhang/robomaster-vision-benchmark/blob/abe3fb46429d765daaaba807c6a30efa8e9c68eb/eval/benchmark_models.py) | `Benchmark`: side-by-side GPU comparison with CSV, LaTeX table and plot. Settings are in the `CONFIG` dictionary, which needs a fix before it runs. |
| [`eval/benchmark_cpu_local.py`](https://github.com/GabrieleZhang/robomaster-vision-benchmark/blob/abe3fb46429d765daaaba807c6a30efa8e9c68eb/eval/benchmark_cpu_local.py) | OpenVINO CPU timing for all three exported models. Settings are constants at the top. |
| [`requirements.txt`](https://github.com/GabrieleZhang/robomaster-vision-benchmark/blob/abe3fb46429d765daaaba807c6a30efa8e9c68eb/requirements.txt) | Python dependency list. Its contents were not visible for this tour. |

## To run it on your robot

- Dataset: supply your own YOLO-format `dataset.yaml` with images and labels. Set `data.yaml_path` in all three files in `configs/`; the committed value `.../dataset.yaml` is a placeholder.
- Output folder: replace the placeholder `.../runs` in `output.project` and choose `output.name` in each file in `configs/`.
- Model size: change `model.name` in the config, for example `yolo11n` or `yolo26n` for a small CPU model. To start from your own weights, set `model.pretrained_weights`.
- Training hardware: `device: 0`, `batch: 16` and `workers: 8` in each config. The README lists an RTX 4090 with 24 GB; reduce `batch` if your GPU has less memory.
- GPU comparison: in `eval/benchmark_models.py`, set the dataset path and the three `path` entries in `CONFIG` to your `best.pt` files. `device`, `conf` 0.25 and `iou` 0.7 are also set there.
- CPU comparison: in `eval/benchmark_cpu_local.py`, set the three folders in `MODELS` to your OpenVINO exports. Run it on the onboard computer you will use; the README figures come from an Intel Core Ultra 9.
- Image size: 640 is set in each config, in `CONFIG`, and as a fixed value in `eval/eval_rtdetr.py`. The two YOLO evaluators take `--imgsz` for timing only. The CPU script uses the input size of the exported model.

## Worth reusing

- `eval/benchmark_cpu_local.py`: short OpenVINO timing script for any single-input model exported as `best.xml` and `best.bin`. Needs `openvino`, `numpy` and `pandas`.
- `train/yolov11-train.py` with `configs/yolov11.yaml`: YAML-driven Ultralytics training for any YOLO-format dataset. Needs `ultralytics`, `torch`, `pyyaml` and `loguru`.
- `benchmark_latency()` in `eval/eval_rtdetr.py`: warm-up, CUDA synchronization and p50 to p99 latency around `predict()`. Needs a loaded Ultralytics model.
- `test_nms_impact()` in `eval/eval_yolov11.py`: times the bare forward pass against full `predict()`. The gap also includes image pre-processing, not only NMS.
- `Benchmark.export()` in `eval/benchmark_models.py`: writes a DataFrame with `Model`, `FPS`, `mAP50` and `Params_M` columns to CSV, LaTeX and a speed-accuracy plot. Needs `pandas` and `matplotlib`.

## Watch out

- `eval/benchmark_models.py` does not run as committed: the first `CONFIG` entry is a bare string with no key, a syntax error. Change it to `"dataset": "<path>"`, the key `evaluate_accuracy()` reads.
- The small, medium and large AP values in `eval/eval_rtdetr.py` are wrong. They read `metrics.box.maps[0]` to `[2]`, which Ultralytics fills with AP per class, not per object size.
- Evaluator speeds are not comparable: the YOLO scripts time only the forward pass, `eval_rtdetr.py` times full `predict()`. Without `--data`, the YOLO scripts never move the model to the GPU, so they probably time the CPU. All inputs are random.
- `eval/benchmark_cpu_local.py` uses the `THROUGHPUT` hint but sends one blocking request at a time, so its latency may not show the best the CPU can do. `THREADS`, `BATCH` and `IMGSZ` are never used.
- In `eval/eval_yolo26.py`, `--e2e` changes only log text and `--compare-yolo11` never loads YOLO11. The printed 43% CPU speed gain is fixed text; the README measured 13.19 FPS against 13.22 for YOLOv11-S.
- `--resume` in the training scripts only loads the checkpoint as starting weights; epochs and optimizer state start again. If the path does not exist, training falls back to the COCO weights without an error.
- Help text and log messages name files that do not exist, such as `train_yolo11.py`, `yolo11_s.yaml` and `predict_yolo26.py`. The `experiment` block (`use_wandb`) in the configs is never read.
- The models output boxes and classes; there is no corner detection, pose estimation or robot interface. `fliplr: 0.5` mirrors training images, which may hurt if your classes include armor numbers. No license is stated.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
