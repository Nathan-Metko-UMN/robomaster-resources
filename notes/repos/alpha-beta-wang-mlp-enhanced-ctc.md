# MLP-CTC: neural network feedforward for gimbal pitch torque (team and season not stated)

<!-- source: https://github.com/alpha-beta-wang/MLP-enhanced-CTC -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: PyTorch pipeline that fits leftover gimbal pitch torque with a 1-8-8-1 network and exports the weights as a C/C++ header for feedforward in firmware. -->

PyTorch pipeline that trains a 1-8-8-1 network to predict the pitch torque left over after computed torque control (CTC), caused by cable pull, off-center assembly and friction. It exports the weights as a C/C++ header for firmware. It covers training and export; the README names no robot type or team.

[Repository](https://github.com/alpha-beta-wang/MLP-enhanced-CTC) · Python · license: not stated · last change 2026-09-07

## What you need

- Python 3.10 or newer
- `uv` for the environment and dependencies
- PyTorch, NumPy and Matplotlib (versions locked in `uv.lock`)
- Windows, Linux or macOS
- Optional: a CSV log of pitch angle and residual torque from a real robot
- For deployment: an existing CTC pitch controller on a microcontroller (no board or motor named)

## Build and run

1. Install `uv`, then run `uv venv` and `uv sync` in the repository root.
2. For real data, create `data/raw/pitch_data.csv`: UTF-8, one header row, column 1 pitch angle in rad, column 2 residual torque in N·m. Suggested angle range is -0.52 to +0.52 rad.
3. Compute residual torque as measured holding torque minus the torque from the base model.
4. The README start command is `uv run python main.py`, but no root `main.py` is in the file list. The README also describes a `src/main.py`; check that file for how to start it.
5. Check `output/fitting_result.png`: training loss on a log scale at left, data points against the network curve at right.
6. Copy `output/ctc_mlp_weights.h` into the firmware project, include it, and run the network in the control interrupt.

## Where things are

| Path | What is there |
|---|---|
| `src/dataset.py` | Synthetic data generation, CSV loading and normalization |
| `src/model.py` | The 1-8-8-1 network with Tanh activation |
| `src/train.py` | Training with MSE loss, Adam and weight decay |
| `src/evaluate.py` | Fit evaluation and the two-panel plot |
| `src/exporter.py` | Converts trained weights to a C/C++ header |
| `src/main.py` | Script that runs the pipeline, according to the README |
| [`doc/`](https://github.com/alpha-beta-wang/MLP-enhanced-CTC/tree/master/doc) | Per the README, a control derivation and a guide to the header format with firmware example code |
| [`pyproject.toml`](https://github.com/alpha-beta-wang/MLP-enhanced-CTC/blob/master/pyproject.toml) | Python version and dependencies |

## Good to know

- The root `main.py` used by every README run command is missing from the top-level file list, so the documented commands will probably fail as written.
- No `data/` or `output/` folder is listed, so expect no robot log or trained weights. If the CSV is missing, the program makes synthetic data and does not stop with an error. Confirm your log was loaded before you flash the exported weights.
- The README reports loss falling from about 0.87 to 0.0013 over 500 epochs. It does not say which data this used, and it gives no tracking error or before/after result from a robot.
- The only input is pitch angle. Friction that depends on speed or direction, and effects of yaw position or temperature, cannot be represented.
- The header holds the weights as constant arrays plus Z-score normalization parameters. Firmware must apply the same normalization.
- The network only adds a correction to CTC. The README overview does not include a base controller, so you need your own working one.
- For another robot, record new holding torque data and retrain, because cable pull and imbalance differ between builds.
- No license is stated. Ask the author before reusing the code.
- The repository was created and last changed on 2026-09-07 and has 0 stars. The README is in Chinese.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
