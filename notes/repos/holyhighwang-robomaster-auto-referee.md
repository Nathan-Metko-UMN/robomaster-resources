# RM Auto Referee: OCR script that operates the RoboMaster referee control panel, 2026

<!-- source: https://github.com/HolyHighWang/RoboMaster_Auto_Referee -->
<!-- section: tools/other -->
<!-- about: Windows Python tool that reads the RoboMaster referee client's screen with PaddleOCR and clicks through JSON-defined steps; includes configs from the 2026 national finals. -->

Windows Python program that watches the referee client's main control panel, reads on-screen text with PaddleOCR, and clicks through steps defined in JSON. It is a tool for event referee staff, not robot code. The author says its configs were used at the 2026 national finals. No team is named.

[Repository](https://github.com/HolyHighWang/RoboMaster_Auto_Referee) · Python · 2026 · license: not stated · last change 2026-08-07

## What you need

- Windows 10 or Windows 11
- Miniconda or Anaconda, added to PATH
- Python 3.10
- PaddlePaddle, CPU or GPU build (the README gives >=2.6.0,<3.0.0 for the CPU build)
- PaddleOCR (PP-OCRv4 models, about 30 MB, downloaded on first run)
- Optional NVIDIA GPU with cuDNN >=8.9,<9.0 (CUDA 11 build) and `zlibwapi.dll`
- Python packages: opencv-python, mss, pywin32, keyboard, Pillow, numpy, matplotlib, shapely, pyclipper, lmdb, tqdm
- The RoboMaster referee client open on the captured monitor

## Build and run

1. Create and activate the environment: `conda create -n RM_Auto_Referee python=3.10 -y`, then `conda activate RM_Auto_Referee`.
2. Automatic install: run `setup.bat`. The author warns it can fail on new computers and recommends the manual install.
3. Manual install: the README uses `pip install --no-index --find-links=offline_packages ...`, but that folder is not in the repository. The README's own way to fill it is `pip download -r requirements.txt -d offline_packages`.
4. GPU only: `conda install "cudnn>=8.9,<9.0=*cuda11*" -y`, then copy `zlibwapi.dll` into `%CONDA_PREFIX%\Library\bin\`. The DLL is not in the repository.
5. Run `python get_ROI.py` to draw boxes on the screen and get coordinates, then put them in the `config/mode_1.json` to `config/mode_4.json` files.
6. Check each part with `debug_01_screenshot.py`, `debug_02_ocr.py`, `debug_03_click.py` and `debug_04_statemachine.py`, or use `debug_all.py`.
7. Start with `run.bat` or `python main.py`. F3, F4, F5 and F6 start modes 1 to 4.
8. Press F1 to stop the running mode. Close the program with `close.bat`, or with Ctrl+C in the terminal.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/HolyHighWang/RoboMaster_Auto_Referee/blob/main/README.md) | Setup, hotkeys, JSON step reference and change log, in Chinese |
| [`main.py`](https://github.com/HolyHighWang/RoboMaster_Auto_Referee/blob/main/main.py) | Program entry point |
| [`config/`](https://github.com/HolyHighWang/RoboMaster_Auto_Referee/tree/main/config) | Global settings (`settings.json`) and the four mode files, per the README |
| [`config-26UC_THE_FINALS/`](https://github.com/HolyHighWang/RoboMaster_Auto_Referee/tree/main/config-26UC_THE_FINALS) | Copy of the configs used at the 2026 national finals |
| [`src/`](https://github.com/HolyHighWang/RoboMaster_Auto_Referee/tree/main/src) | Per the README: screen capture, recognition, mouse control, state machine, hotkeys, status window, on-screen hints |
| [`get_ROI.py`](https://github.com/HolyHighWang/RoboMaster_Auto_Referee/blob/main/get_ROI.py) | Tool for selecting screen regions and getting their coordinates |
| [`debug_all.py`](https://github.com/HolyHighWang/RoboMaster_Auto_Referee/blob/main/debug_all.py) | Keyboard-driven menu for the debug scripts |
| [`debug_05_keyboardInput.py`](https://github.com/HolyHighWang/RoboMaster_Auto_Referee/blob/main/debug_05_keyboardInput.py) | Separate script that types a command to reset the power rune's collapse mechanic |
| [`requirements.txt`](https://github.com/HolyHighWang/RoboMaster_Auto_Referee/blob/main/requirements.txt) | Python dependencies |
| [`setup.bat`](https://github.com/HolyHighWang/RoboMaster_Auto_Referee/blob/main/setup.bat) | Automatic install script |
| [`machine_config/`](https://github.com/HolyHighWang/RoboMaster_Auto_Referee/tree/main/machine_config) | Not explained in the README |

## Good to know

- Each mode is a JSON list of steps. Types: `ocr_check`, `click`, `ocr_branch`, `loop`, `wait`, `template_check` (OpenCV template match) and `color_check` (HSV range). A new sequence built from these types needs only JSON edits.
- Screen regions use relative coordinates from 0.0 to 1.0, which the README says adapt to any resolution. A changed panel layout would still need new regions.
- The README names two uses: an automatic large power rune sequence and a match reset (mode 4). It does not describe what modes 1 to 3 each do.
- The collapse reset for the large power rune is not part of `main.py`. The author ran out of time to merge it, so `debug_05_keyboardInput.py` must be started separately.
- The `offline_packages` and `dlls` folders used by the manual setup are missing from the file list, so those commands fail as written until you supply the files.
- OCR language is set by `ocr.lang` in `settings.json`: `ch` or `en`. The README's examples match Chinese labels, so a client in another language needs new `expected_text` values.
- Clicks move the real mouse, then return it to its earlier position. Green boxes mark OCR regions and yellow boxes mark buttons. A failed GPU run falls back to CPU.
- For a fully offline computer, copy the `.paddleocr` folder from the user directory of a computer that has already downloaded the models.
- No license is stated. No recognition accuracy or speed figures are given. The last change was 2026-08-07.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
