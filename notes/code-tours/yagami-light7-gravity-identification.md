# Code tour: gravity_identification: 6-DOF arm gravity fitting, ROBOTZ (Guangxi University), 2026

<!-- source: https://github.com/yagami-light7/gravity_identification -->
<!-- section: embedded/engineer-control -->
<!-- about: Python tools that log joint angles and torques from a 6-DOF arm, check them against a URDF model, and export per-joint gravity compensation functions as a C header. -->

Python tools for a PC (README recommends Windows, Conda, Python 3.11) that turn logged joint angles and torques of a 6-DOF arm into a gravity feedforward, exported as the C header `gravity_trig_model.h`. The PC side looks complete. The firmware that sends the data and calls the header is not included.

[Repository](https://github.com/yagami-light7/gravity_identification) · ROBOTZ (Guangxi University) · 2026 · license: CC BY-NC-ND 4.0 (forum post); repo has no license file · commit `896f911` of 2026-05-02 · [README notes](../repos/yagami-light7-gravity-identification.md)

## How it runs

1. Optional check: `launch/demo_synthetic.py` loads the URDF, makes 5 poses with Pinocchio gravity torques, identifies the parameters, then prints true and predicted torque for one unseen pose. It needs no robot.
2. Capture: `capture_raw_csv()` in `launch/collect_serial_raw.py` reads 58-byte frames from `COM7` at 115200 baud, checks the CRC16, and writes `seq`, `tick_ms`, `theta1..6`, `tau1..6` to `csv/mc02_capture_raw.csv` until Ctrl+C.
3. Clean: `write_clean_csv()` in the same file estimates joint speed by central difference and keeps rows where every joint is at or below 0.01 rad/s. Output is `data/mc02_capture_cleaned.csv`.
4. Load: `launch/run_identification.py` reads the clean CSV through `src/csv_dataset.py` into `GravitySample` objects (`src/dataset.py`) and builds the Pinocchio model with `urdf_import()` in `src/urdf_import.py`.
5. Stack: `build_identification_matrices()` in `src/identify.py` calls `pin_compute_gravity_regressor()` (`src/gravity.py`, speed and acceleration zero) per sample. For N samples, `A` is 6N x 60 and `b` has 6N torques.
6. Identify: `identify_base_params()` in `src/base_params.py` uses an SVD to drop directions the data cannot determine, solves least squares, and `reconstruct_full_params()` maps the result back to 60 parameters.
7. Report: `run_identification.py` predicts every sample again and saves JSON, NPZ, CSV, SVG plots and `report.md` under `results/mc02_capture_cleaned/<timestamp>/`, using `src/results_io.py`, `src/report_plots.py` and `src/report_writer.py`.
8. Fit for the robot: if that error is small, run `launch/fit_trig_gravity_model.py`. It reads the clean CSV, not the identified parameters, and fits each joint's sine and cosine `JOINT_TERMS` by ridge least squares. Every 5th sample is for testing.
9. Export: the same script refits on all samples, and `write_export_header()` writes `gravity_trig_model.h` with coefficients and functions `MecArm_Gravity_J1` to `MecArm_Gravity_J6` under `results/trig_fit/`.
10. Deploy by hand: per `README.md`, the embedded controller calls these functions with the current joint angles and adds the result to its own controller torque. No firmware for this step is in the repository.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/yagami-light7/gravity_identification/blob/896f9117c111a560dbb0711bba0570b6fcc58e42/README.md) | Method, install commands, dependencies per script and folder layout, in Chinese |
| [`launch/demo_synthetic.py`](https://github.com/yagami-light7/gravity_identification/blob/896f9117c111a560dbb0711bba0570b6fcc58e42/launch/demo_synthetic.py) | Smallest full run of the identification, with synthetic data |
| [`src/urdf_import.py`](https://github.com/yagami-light7/gravity_identification/blob/896f9117c111a560dbb0711bba0570b6fcc58e42/src/urdf_import.py) | `urdf_path`, model loading, and `build_q()`, which maps 6 joint angles to the Pinocchio vector |
| [`src/gravity.py`](https://github.com/yagami-light7/gravity_identification/blob/896f9117c111a560dbb0711bba0570b6fcc58e42/src/gravity.py) | Pinocchio calls for gravity torque and the torque regressor |
| [`src/identify.py`](https://github.com/yagami-light7/gravity_identification/blob/896f9117c111a560dbb0711bba0570b6fcc58e42/src/identify.py) | Builds `A` and `b`; `predict_gravity()`; also an older full-parameter fit, `identify_gravity_params()`, that the main scripts do not use |
| [`src/base_params.py`](https://github.com/yagami-light7/gravity_identification/blob/896f9117c111a560dbb0711bba0570b6fcc58e42/src/base_params.py) | SVD truncation and least squares on the identifiable parameters |
| [`launch/collect_serial_raw.py`](https://github.com/yagami-light7/gravity_identification/blob/896f9117c111a560dbb0711bba0570b6fcc58e42/launch/collect_serial_raw.py) | Serial protocol, CRC table, raw logging and near-static filter |
| [`src/csv_dataset.py`](https://github.com/yagami-light7/gravity_identification/blob/896f9117c111a560dbb0711bba0570b6fcc58e42/src/csv_dataset.py) | CSV loader with a check for the 12 required columns; `src/dataset.py` holds the sample class |
| [`launch/run_identification.py`](https://github.com/yagami-light7/gravity_identification/blob/896f9117c111a560dbb0711bba0570b6fcc58e42/launch/run_identification.py) | Checks whether the URDF model explains the measured data, then saves a report |
| [`launch/fit_trig_gravity_model.py`](https://github.com/yagami-light7/gravity_identification/blob/896f9117c111a560dbb0711bba0570b6fcc58e42/launch/fit_trig_gravity_model.py) | Per-joint sine and cosine fit, error metrics and C header export |
| [`src/results_io.py`](https://github.com/yagami-light7/gravity_identification/blob/896f9117c111a560dbb0711bba0570b6fcc58e42/src/results_io.py) | Result folders and JSON, NPZ and CSV output; `src/report_plots.py` draws SVG charts and `src/report_writer.py` writes the report |
| [`mec_arm_model/`](https://github.com/yagami-light7/gravity_identification/tree/896f9117c111a560dbb0711bba0570b6fcc58e42/mec_arm_model) | ROS package for the arm. The scripts use only `urdf/mec_arm.urdf` (not shown to this review). `launch/display.launch` looks for its RViz file under a different package name |
| [`docs/`](https://github.com/yagami-light7/gravity_identification/tree/896f9117c111a560dbb0711bba0570b6fcc58e42/docs) | Two math notes: SVD base parameters and the trigonometric gravity model (contents not shown to this review) |
| [`csv/rawdata/`](https://github.com/yagami-light7/gravity_identification/tree/896f9117c111a560dbb0711bba0570b6fcc58e42/csv/rawdata) | Three raw captures from 2026-04-25, in timestamped folders |
| [`data/gravity_samples_demo.csv`](https://github.com/yagami-light7/gravity_identification/blob/896f9117c111a560dbb0711bba0570b6fcc58e42/data/gravity_samples_demo.csv) | Demo data; the README says it only proves that the pipeline runs and does not represent the real arm |
| [`results/`](https://github.com/yagami-light7/gravity_identification/tree/896f9117c111a560dbb0711bba0570b6fcc58e42/results) | Past runs; `results/trig_fit/` holds five generated `gravity_trig_model.h` files |

## To run it on your robot

- Arm model: replace `mec_arm_model/urdf/mec_arm.urdf` or change `urdf_path` in `src/urdf_import.py`. Joint order, zero positions, signs and torque units must match what the robot sends. Only the check uses it, not the C export.
- Joint count: 6 is fixed in `build_q()`, `GravitySample`, `REQUIRED_COLUMNS`, the CSV writers, the frame format and `FIT_JOINTS`. An arm with another joint count needs edits in all of them.
- Serial port: set `PORT` (`COM7`) and `BAUDRATE` (115200) in `launch/collect_serial_raw.py`.
- Firmware sender: write one that matches `<BBHI12fH`: bytes 0xA5 0x5A, uint16 `seq`, uint32 `tick_ms`, 6 angle floats, 6 torque floats, CRC16 (start value 0xFFFF). Little-endian, 58 bytes in total.
- Near-static filter: tune `QDOT_THRESHOLD_RAD_S` (0.01 rad/s) in `launch/collect_serial_raw.py` to your encoder noise and frame rate. The script warns if no rows are kept.
- Joint geometry: rewrite `JOINT_TERMS` in `launch/fit_trig_gravity_model.py`. The current terms add up q2 to q5, which suits an arm whose joints 2 to 5 pitch about parallel axes.
- Fit settings: `RIDGE_LAMBDA` (0.01) and `TEST_STRIDE` (5) are constants in `launch/fit_trig_gravity_model.py`. A larger lambda gives smaller coefficients and a looser fit.
- Input files: `csv_path` in `launch/run_identification.py` and `DATA_CSV` in `launch/fit_trig_gravity_model.py` are fixed to `data/mc02_capture_cleaned.csv`. There are no command-line options.

## Worth reusing

- `launch/fit_trig_gravity_model.py`: fits any CSV with `theta1..6` and `tau1..6` and writes C code. Needs only NumPy; the C output needs CMSIS-DSP (`arm_math.h`).
- `src/base_params.py`: SVD-based parameter identification for any linear problem `A x = b`. Needs only NumPy.
- `launch/collect_serial_raw.py`: framed serial logger with resync after a bad CRC. Needs `pyserial` and a matching firmware sender.
- `write_clean_csv()` in `launch/collect_serial_raw.py`: near-static filter for logged joint data, standard library only apart from the file's `serial` import.
- `src/gravity.py` with `src/identify.py`: gravity regressor from a URDF. Needs Pinocchio (README lists 3.9.0), NumPy, `src/urdf_import.py` and `src/dataset.py`.
- `src/report_plots.py`: bar and line charts written as SVG text without a plotting library. Needs only NumPy.

## Watch out

- `data/mc02_capture_cleaned.csv` is not in the file list, but both main scripts need it. Record data first, or run `write_clean_csv()` on a file from `csv/rawdata/`.
- Each capture overwrites `csv/mc02_capture_raw.csv` and `data/mc02_capture_cleaned.csv`. Copy earlier recordings before you start a new one.
- Do not use the committed headers on your arm. The one in `20260425_225428` cannot compile: its J1 and J6 functions use `q1` and `q6`, which are not parameters. The current script generates the correct parameters.
- J1 and J6 coefficients change greatly between runs (J1 constant: 4.15, 0.0015, -7.30), so those fits look poorly determined. Notes in the committed headers advise deploying J2 and J3 first.
- The exported functions have no torque limit, angle range check or ramp-in. Add these in firmware before enabling the feedforward. The script's own J2 example lists a maximum error of 3.43 N*m.
- Reported errors can look too good: `run_identification.py` tests on the samples it fitted, and `fit_trig_gravity_model.py` tests on every 5th row, which can be almost identical to its neighbors.
- The conclusion in the `src/report_writer.py` report is fixed text, so read the error values instead. The model has no friction or base-tilt term, so either one shows up as torque error.
- The repository has no license file; the index lists CC BY-NC-ND 4.0 from the forum post, which bars commercial use and sharing modified versions. Ask the authors before publishing changes.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
