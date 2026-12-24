# FricTool: shot speed and friction wheel analysis from VOFA+ logs, team not stated

<!-- source: https://github.com/otter1441/robomaster- -->
<!-- section: tools/debugging -->
<!-- about: Offline Windows app that splits a VOFA+ CSV from a six-friction-wheel shooter test into shots and reports muzzle speed, wheel speed drop, yaw error and outliers. -->

Offline Windows desktop app for bench tests of shooters with six friction wheels. It reads a VOFA+ CSV, splits it into single shots, and reports muzzle speed, friction wheel speed drop, yaw error and outlier shots. By GitHub user otter1441, who calls it merely usable. Version 1.0.0.

[Repository](https://github.com/otter1441/robomaster-) · Python · 2027 · license: MIT · last change 2026-11-20

## What you need

- Windows 10 or 11
- VOFA+ to record the data and export it as CSV
- A serial port to get test data into VOFA+
- Python 3.13 to run from source (3.11 and later probably work, per the author)
- Packages in `requirements.txt` to run from source
- Packages in `requirements-dev.txt` to build the exe

## Build and run

1. Without Python: download `FricTool_1.0.0.zip` from the Releases page, extract all of it, and start `FricTool.exe`. Keep the exe next to its `_internal` folder.
2. From source: `git clone https://github.com/otter1441/robomaster-.git`, then `cd robomaster-`.
3. Run `python -m venv .venv`, then activate it: `.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/Scripts/activate` in Git Bash.
4. Run `pip install -r requirements.txt`, then `python main.py`.
5. In the app, open the CSV. It detects UTF-8 or GBK encoding and the delimiter.
6. Assign each column: mode bit, muzzle speed, yaw target, yaw actual, pitch, friction wheels 1 to 3. Check the yellow warnings, because the automatic guess can be wrong.
7. Read the four result tabs: muzzle speed, speed drop, yaw, anomalies. After changing the window, filter or thresholds, press the button that applies them and recalculates all shots.
8. Choose what to export and a folder: 5 CSV files, 1 XLSX with five sheets, 4 PNG plots and 1 JSON file of parameters.

## Where things are

| Path | What is there |
|---|---|
| [`main.py`](https://github.com/otter1441/robomaster-/blob/main/main.py) | Program entry point; `--selftest <csv> --out <folder>` runs an end-to-end check |
| [`core/`](https://github.com/otter1441/robomaster-/tree/main/core) | Calculations: shot splitting, muzzle speed and speed drop statistics, yaw, anomaly rules |
| `core/segment.py` | Shot boundaries |
| `core/drop.py` | Friction wheel speed drop: `extract_drop_one` and `aggregate_drop` |
| [`dataio/`](https://github.com/otter1441/robomaster-/tree/main/dataio) | CSV parsing and the CSV, XLSX and PNG exporters |
| [`app/`](https://github.com/otter1441/robomaster-/tree/main/app) | Session state, background tasks, column role suggestions, logging, version number |
| [`ui/`](https://github.com/otter1441/robomaster-/tree/main/ui) | The four pages, table models, plots and formatting |
| `ui/page_analysis.py` | Analysis page, including the handlers for clicking a shot or an anomaly |
| [`tests/`](https://github.com/otter1441/robomaster-/tree/main/tests) | 203 tests and a synthetic data generator |
| [`tools/`](https://github.com/otter1441/robomaster-/tree/main/tools) | Packaging helpers: Qt trimming, smoke test sample, zip, GBK conversion |
| [`FricTool.spec`](https://github.com/otter1441/robomaster-/blob/main/FricTool.spec) | PyInstaller one-folder build configuration |

## Good to know

- The input must be one CSV with exactly 8 columns and a header row. Column order and names are free. Only muzzle speed is required; calculations for other missing columns are skipped.
- There is no timestamp column. Row order is treated as time, so samples must be evenly spaced. Values that cannot be measured show as `N/A`, not 0 or blank.
- Shot splitting works up to about 5,000 shots per million rows. Denser logs trigger a prompt to analyze in sections. Loading a million rows takes about 2 seconds.
- Only three friction wheel speed channels are read, although the tool targets shooters with six friction wheels. The README does not explain which three to log.
- Known gap: selecting a shot does not show its raw CSV rows. The app gives only the row range, so you must find the rows yourself.
- Known gap: speed drop diagnosis is incomplete. There is no local speed curve per wheel, and warning codes such as `NegDrop` are not explained, so sensor faults, wrong mapping and mechanical faults are hard to tell apart.
- The author says AI made the whole project, including the description and the upload. Its goal is to let the mechanical group get muzzle speed without extra processing by embedded control. The README says to confirm flagged shots against the raw signals.
- The README describes no English interface. It also gives no sample results, accuracy figures, firmware or VOFA+ channel setup. To build the exe, run the batch file in the top folder on Windows; it must stay in GBK/ANSI encoding.
- MIT license: use and changes are allowed if the original author notice is kept. If the app fails to start, check `logs/frictool.log` and `logs/crash_*.log` in the extracted folder.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
