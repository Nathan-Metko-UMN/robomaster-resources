# gravity_identification: gravity compensation fitting for 6-DOF arms (ROBOTZ, 2026)

<!-- source: https://github.com/yagami-light7/gravity_identification -->
<!-- section: embedded/engineer-control -->
<!-- about: Python tool that fits gravity compensation for a 6-DOF serial arm from logged joint angles and torques, then exports a C header for the microcontroller. -->

Python scripts that log joint angles and torques from a real 6-DOF serial (PUMA-type) arm, check them against a URDF gravity model in Pinocchio, then fit a light sine/cosine model per joint and export it as a C header. By ROBOTZ, Guangxi University. The full chain is present, with sample data, saved results and a demo video.

[Repository](https://github.com/yagami-light7/gravity_identification) · Python · ROBOTZ (Guangxi University) · 2026 · license: CC BY-NC-ND 4.0 (forum post); repo has no license file · last change 2026-05-01 · **[Code tour](../code-tours/yagami-light7-gravity-identification.md)**

## What you need

- Windows with Conda (recommended environment)
- Python 3.11
- Pinocchio 3.9.0
- NumPy
- SciPy
- pyserial (serial capture only)
- A correct URDF of your arm
- An embedded controller that streams joint angles and torques over serial in the expected binary frame

## Build and run

1. Create the environment: `conda create -n mec_arm python=3.11 -y`, then `conda activate mec_arm`.
2. Install libraries: `conda install pinocchio numpy scipy -c conda-forge --solver libmamba -y`, then `pip install pyserial`.
3. Check the install: `python -c "import pinocchio as pin; import numpy; import scipy; import serial; print('env ok')"`.
4. Test the chain without hardware: `python launch/demo_synthetic.py` builds synthetic samples from the URDF.
5. Set `PORT` for your machine and match your firmware's frame to `launch/collect_serial_raw.py`, then run it. It saves a raw CSV and a filtered near-static `mc02_capture_cleaned.csv`.
6. Run `python launch/run_identification.py` to see how well the URDF gravity model explains the data. It writes plots and a report under `results/`.
7. Run `python launch/fit_trig_gravity_model.py` to fit each joint and export `gravity_trig_model.h`.
8. In firmware, include the header, call `MecArm_Gravity_Jx(...)` with the current joint angles, and add the result to the controller torque as feedforward.

## Where things are

| Path | What is there |
|---|---|
| [`launch/collect_serial_raw.py`](https://github.com/yagami-light7/gravity_identification/blob/main/launch/collect_serial_raw.py) | Serial capture, raw CSV output and joint-speed filter for near-static samples |
| [`launch/run_identification.py`](https://github.com/yagami-light7/gravity_identification/blob/main/launch/run_identification.py) | Identification from CSV with the URDF model, plus plots and report |
| [`launch/fit_trig_gravity_model.py`](https://github.com/yagami-light7/gravity_identification/blob/main/launch/fit_trig_gravity_model.py) | Per-joint sine/cosine fit and C header export |
| [`launch/demo_synthetic.py`](https://github.com/yagami-light7/gravity_identification/blob/main/launch/demo_synthetic.py) | Hardware-free test of the identification chain |
| [`src/urdf_import.py`](https://github.com/yagami-light7/gravity_identification/blob/main/src/urdf_import.py) | URDF loading and conversion from physical joint angles to Pinocchio coordinates |
| [`src/base_params.py`](https://github.com/yagami-light7/gravity_identification/blob/main/src/base_params.py) | SVD step that finds and fits the identifiable parameters |
| [`docs/svd_base_parameter_identification.md`](https://github.com/yagami-light7/gravity_identification/blob/main/docs/svd_base_parameter_identification.md) | Math behind the SVD parameter identification |
| [`docs/trig_gravity_model_math.md`](https://github.com/yagami-light7/gravity_identification/blob/main/docs/trig_gravity_model_math.md) | Math behind the sine/cosine fit, ridge term and header export |
| [`mec_arm_model/urdf/mec_arm.urdf`](https://github.com/yagami-light7/gravity_identification/blob/main/mec_arm_model/urdf/mec_arm.urdf) | URDF of the team's arm; STL meshes are in the sibling meshes folder |
| [`data/gravity_samples_demo.csv`](https://github.com/yagami-light7/gravity_identification/blob/main/data/gravity_samples_demo.csv) | Demo dataset for checking the pipeline, not real-arm data |
| [`results/trig_fit/mc02_capture_cleaned/`](https://github.com/yagami-light7/gravity_identification/tree/main/results/trig_fit/mc02_capture_cleaned) | Five timestamped fits, each with an exported header, summary JSON and report |
| [`video/VID_20260426_004041.mp4`](https://github.com/yagami-light7/gravity_identification/blob/main/video/VID_20260426_004041.mp4) | Demo of the compensation on the real arm |

## Good to know

- Static gravity only. Inertia, Coriolis and external forces are not identified, so samples must be taken at or near standstill.
- The Pinocchio model stays on the PC as a check. The microcontroller runs only the fitted sine/cosine functions, which cost far less to compute.
- Ridge regularization limits torque spikes caused by bad samples. A small lambda follows the data more closely but can overshoot locally; a large one is steadier but can underfit.
- Static data cannot determine every link parameter uniquely, so the SVD step fits only identifiable combinations. The rebuilt parameters are an equivalent set, not true link masses.
- For another arm, supply your own URDF, match the serial frame and `PORT`, and align angle and torque definitions with the scripts. The README warns that results are unreliable otherwise.
- The basis functions are hand-picked from sines and cosines of summed joint angles (q2, q2+q3, q2+q3+q4), so an arm with different geometry may need other terms.
- The README gives no numeric torque error. It refers to error plots; look in the `summary.json`, `fit_summary.json` and `report.md` files under `results/` for figures.
- The README lists `data/mc02_capture_cleaned.csv`, but the file list does not show it. Raw captures are in timestamped folders under `csv/rawdata/`.
- No license is stated. The README does not name the arm's motors or main controller, and no firmware source for the serial sender is listed.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
