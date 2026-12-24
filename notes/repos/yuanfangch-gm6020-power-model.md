# GM6020 power model: input power formula for the DJI GM6020 motor, with raw logs

<!-- source: https://github.com/YuanFangCH/gm6020-power-model -->
<!-- section: embedded/chassis-control -->
<!-- about: Six-term input power formula for the DJI GM6020 motor in forward voltage mode, with coefficients, a Python validation script and 11 raw logs. -->

Six-term formula that estimates the input power of a DJI GM6020 motor in forward voltage mode, with the fitting script, old and new formula comparison, and raw logs. Published by YuanFangCH; no team or robot is named. Results come from past logs only, with no independent bench retest.

[Repository](https://github.com/YuanFangCH/gm6020-power-model) · Python · license: not stated · last change 2026-12-08

## What you need

- DJI GM6020 motor (the motor modeled)
- MP5857 on the input side, source of the voltage and branch current readings
- VOFA+ (the logs are 25-channel CSV exports from it)
- Python (version not stated)
- NumPy
- Matplotlib

## Build and run

1. Install the libraries: `python -m pip install numpy matplotlib`
2. From the repository root, rerun the validation: `python GM6020PowerValidation/validate_power.py raw_vofa --output reproduced_results`
3. Compare the files in `reproduced_results` with the archived ones in `GM6020PowerValidation/results/`.
4. To use the model, read the formula and channel definitions in `GM6020PowerValidation/README.md` and take the coefficients from `GM6020PowerValidation/results/coefficients.json`.

## Where things are

| Path | What is there |
|---|---|
| `GM6020PowerValidation/README.md` | Formula, channel definitions and validation method |
| `GM6020PowerValidation/results/coefficients.json` | Full-precision coefficients and row counts per source |
| `GM6020PowerValidation/validate_power.py` | Script that recomputes the validation from the raw logs |
| `GM6020PowerValidation/results/metrics.csv` | Errors by group |
| `GM6020PowerValidation/results/all_samples.csv` | Prediction and error for every row, deduplicated |
| `GM6020PowerValidation/results/error_comparison.png` | Error distribution plot |
| GM6020PowerValidation/ (.docx file) | Word report on the new formula and its validation, Chinese file name |
| [`raw_vofa/`](https://github.com/YuanFangCH/gm6020-power-model/tree/main/raw_vofa) | 11 unmodified VOFA+ CSV logs, 25 channels, 63,247 rows |
| `GM6020PowerExperiment/README.md` | How the data was collected and what each channel means |
| [`GM6020_original_formula_validation.csv`](https://github.com/YuanFangCH/gm6020-power-model/blob/main/GM6020_original_formula_validation.csv) | Row-by-row replay of the old formula with rounded coefficients |
| Two top-level .xlsx files | Fit comparison (old coefficients, deduplicated data, window validation) and the earlier valid-data workbook, which has overlapping rows |
| Top-level .md file with a Chinese name | Experiment and engineering plan |

## Good to know

- Mean absolute error over all 12,147 valid rows fell from 1.362 W (old formula) to 0.511 W (new), tested by holding out whole target-speed levels.
- At about 24 V the error is higher: 0.866 W with the new formula, down from 1.324 W with the old one.
- The new formula is slightly worse at steady speed: averaged over 60 at-speed windows, its error is 0.565 W against 0.522 W for the old one.
- The largest single underestimate by the new formula is 7.522 W, so leave margin if you use it for a power limit.
- The data covers forward rotation in voltage mode only. Reverse rotation and current mode would need new measurements.
- There are 7,952 valid rows at about 12 V and 4,195 at about 24 V, so the data leans toward the lower voltage.
- The raw logs contain overlapping rows and rows that failed measurement checks. The script removes duplicates and keeps only valid, running, fault-free samples.
- The main README does not print the formula or describe firmware integration. The formula is in the validation folder's README, which was not read for this note.
- No license is stated. The documentation is in Chinese, including a Word validation report and an experiment plan.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
