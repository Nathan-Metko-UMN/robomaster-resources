# Total3DAutoAim: one learned motion predictor for armor plates and the power rune (2025)

<!-- source: https://github.com/soloplayl/Total3DAutoAim_md -->
<!-- section: vision/prediction-ballistics -->
<!-- about: PyTorch Transformer that predicts future 3D positions of armor plates and power rune targets from past x, y, z points, with simulated data, OpenVINO export and a C++ example; not fully robot-tested. -->

PyTorch Transformer that takes a short history of target x, y, z points and predicts where the target will be, for both auto-aim and power rune. By Zhang Ziqi, who names his team only as "Iron Man" (literal translation). Research prototype: the author says it was never fully tested on a robot.

[Repository](https://github.com/soloplayl/Total3DAutoAim_md) · Python · 2025 · license: not stated · last change 2026-05-27

## What you need

- Python 3.9.1 in a conda environment
- Packages in `requirements.txt`, including PyTorch
- Optional NVIDIA GPU with CUDA, cuDNN and a CUDA build of PyTorch, installed separately
- C++ example: CMake, OpenCV, OpenVINO 2024.6.0 (archive install)
- Your own detector and pose solver that outputs target x, y, z
- Optional: cnpy library to log data from C++ as npz

## Build and run

1. Create the environment: `conda create -n rm python==3.9.1`, `conda activate rm`, `pip install -r requirements.txt`. List options with `python aim_cmd.py -h`.
2. Prepare a text file, one sample per row: x,y,z (3 columns), t,x,y,z (4), x,y,z plus reference point (6), or t,x,y,z plus rotation vector (7). Set `feature_dim` to match, and `unit=m` if not in mm.
3. Or simulate data: `python aim_cmd.py mode=vane_generate data_path=<new file> unit=mm` (power rune) or `mode=armor_generate` (armor plates). When training on it, add `data_mode=vane_generate` or `data_mode=armor_generate`.
4. Train: `python aim_cmd.py mode=train input_dim=3 input_size=20 outputsize=10 offset=36 data_path=model/datasets/processed_log.txt unit=mm model_path=model/Total_predictor.pth`
5. Check predictions: `python aim_cmd.py mode=predict data_path=model/datasets/processed_log.txt unit=mm model_path=model/Total_predictor.pth`
6. Export to ONNX and OpenVINO: `python aim_cmd.py mode=export data_path=model/datasets/processed_log.txt model_path=model/Total_predictor.pth`
7. C++ example: in the `build` folder of `c++_AutoAim_example`, run `cmake .. && make -j8 && ./Total3DAutoAim_CPPInference` (the README omits the space after `cmake`).
8. On the robot: subtract the first point of the window from all points, run the model, then add that point back to get coordinates in your own robot's frame.

## Where things are

| Path | What is there |
|---|---|
| [`aim_cmd.py`](https://github.com/soloplayl/Total3DAutoAim_md/blob/main/aim_cmd.py) | Command-line entry for training, prediction, export and data generation; default settings are in `default_config` |
| [`block.py`](https://github.com/soloplayl/Total3DAutoAim_md/blob/main/block.py) | Definitions of the two models: `DualBranchTimeSeriesPredictor` (default) and the lighter `vane_transformer` |
| [`train.py`](https://github.com/soloplayl/Total3DAutoAim_md/blob/main/train.py) | Training and validation loop, including `create_dataset` for reading data |
| [`loss.py`](https://github.com/soloplayl/Total3DAutoAim_md/blob/main/loss.py) | Loss functions |
| [`predicted.py`](https://github.com/soloplayl/Total3DAutoAim_md/blob/main/predicted.py) | Runs a trained model and reports error per axis in mm |
| [`export.py`](https://github.com/soloplayl/Total3DAutoAim_md/blob/main/export.py) | Model export; keeps only the coordinate output |
| [`utils/`](https://github.com/soloplayl/Total3DAutoAim_md/tree/main/utils) | Helpers: `generate_dataset.py` (armor plate simulation), `generate_dataset_vane.py` (power rune simulation), `vision_dataset.py` (3D data viewer) |
| [`model/`](https://github.com/soloplayl/Total3DAutoAim_md/tree/main/model) | Trained test model, plus `datasets/processed_log.txt`, a sample large power rune recording |
| [`c++_AutoAim_example/`](https://github.com/soloplayl/Total3DAutoAim_md/tree/main/c%2B%2B_AutoAim_example) | C++ inference example using OpenVINO |
| [`ir_pred_model/`](https://github.com/soloplayl/Total3DAutoAim_md/tree/main/ir_pred_model) | Not described in the README; the name suggests exported OpenVINO IR models |
| [`cost_time_images/`](https://github.com/soloplayl/Total3DAutoAim_md/tree/main/cost_time_images) | Not described in the README; the name suggests inference timing images |

## Good to know

- It only predicts motion. It does not find armor plates in images, and the README describes no ballistics or gimbal control. The author advises adding a guard against drift because the output sometimes wanders.
- The default model predicts target center translation, rotation, radius and starting angle, then combines them with the Rodrigues formula. It needs no rotation center or power rune center mark.
- Author's table, model error only: average error 15.3 mm for spinning targets, 17.3 mm for moving at 1000 to 2000 mm/s, 3.1 mm when still. Share under 62.5 mm: 99.28%, 99.52% and 100%. No combined spin and drive result is given.
- Large power rune limit: with a short input window the model lags and predicts almost linearly. Suggested fixes are 70 input points, with the first 60 pooled to 20, or predicting angular speed instead.
- It is sensitive to frame timing. The author got the best results by interpolating observations to a fixed time step, which also allows training on simulated data. Match the training time step to your own loop.
- Window settings at 0.015 s per frame: hero at the outpost uses input 10, offset 32, output 10 (0.48 to 0.63 s ahead; spinning or still targets only); infantry and sentry use input 10, offset 8, output 12 (0.12 to 0.3 s). Large outputs may not converge.
- The author suggests at least 4000 samples per class and an 80/20 split. Train first with loss weights 1 (coordinates), 10000 (rotation) and 5000 (angle), then with coordinates only.
- README names do not always match: commands use `input_dim` and `outputsize`, the table uses `feature_dim` and `output_size`; the table lists `data_mode` as `txt`, `vane` or `armor`; learning rates also differ. Check `aim_cmd.py` first.
- No license file is listed. The README says the code is for learning only and bars commercial or other unauthorized use, so ask the author before reusing it.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
