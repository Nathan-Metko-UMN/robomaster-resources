# RMYC Raspi Framework: Raspberry Pi control of RoboMaster S1 and EP robots in Python

<!-- source: https://github.com/n1ghts4kura/rmyc-raspi-framework -->
<!-- section: s1-ep/projects -->
<!-- about: Python framework from a youth competition (RMYC) team for controlling a RoboMaster S1 or EP from a Raspberry Pi, with a match program and a web data collection tool. -->

Python framework that controls a RoboMaster S1 or EP robot from a Raspberry Pi, written by a youth competition (RMYC) team. It has a match program and a web tool for data collection. The README covers only setup and start commands and does not state how complete the code is.

[Repository](https://github.com/n1ghts4kura/rmyc-raspi-framework) · Python · license: GPL-3.0 · last change 2026-01-01

## What you need

- RoboMaster S1 or EP robot
- Raspberry Pi (model not stated)
- Python 3 with `venv` (minor version not stated)
- Python packages in `requirements.txt`
- Bundled wheel `robomaster-0.1.1.68-py3-none-any.whl`

## Build and run

1. Create and enter a virtual environment: `python -m venv ./venv`, then `source ./venv/bin/activate`.
2. Install packages: `pip install -r requirements.txt`. The README adds a Tsinghua University PyPI mirror and a 200 s timeout; outside China the default index should do.
3. Optional: raise CPU performance with `sudo sh ./tools/set_cpu_performance.sh`, then check it with `sudo sh ./verify_power.sh`.
4. Optional: apply the CPU setting at every boot with `sudo sh ./tools/install_cpu_performance_service.sh`. Undo it with `sudo sh ./tools/uninstall_cpu_performance_service.sh`.
5. Start the match program from the repository root: `python -m src.main`.
6. For data collection, run `python -m src.backend.app` and open `http://<Raspberry Pi IP>:5000/collector` in a browser.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/n1ghts4kura/rmyc-raspi-framework/blob/master/README.md) | Setup, match start and data collection commands |
| [`structure.md`](https://github.com/n1ghts4kura/rmyc-raspi-framework/blob/master/structure.md) | By its name, a description of the project structure; contents not seen |
| [`src/`](https://github.com/n1ghts4kura/rmyc-raspi-framework/tree/master/src) | Source code, including the match program (`src.main`) and the web backend (`src.backend.app`) |
| [`tools/`](https://github.com/n1ghts4kura/rmyc-raspi-framework/tree/master/tools) | Scripts to set CPU performance and to install or remove the boot service |
| [`requirements.txt`](https://github.com/n1ghts4kura/rmyc-raspi-framework/blob/master/requirements.txt) | Python package list |
| [`robomaster-0.1.1.68-py3-none-any.whl`](https://github.com/n1ghts4kura/rmyc-raspi-framework/blob/master/robomaster-0.1.1.68-py3-none-any.whl) | Bundled `robomaster` Python package, version 0.1.1.68 |

## Good to know

- It targets the S1 and EP kits used in the youth competition. The README does not mention university competition robots, their main controllers or the referee system.
- The README does not explain how to connect the Raspberry Pi to the robot, which camera to use, or what the match program makes the robot do.
- The README sends readers to the repository's GitHub wiki for learning material. The wiki was not read for this note.
- The auto-aim model work is credited to a team member's separate repository, `Aunnno/RMYC-recognition` on GitHub. The README does not say whether model weights are included here.
- The README calls `verify_power.sh` from the repository root, but no such file is in the top-level list. It may be in `tools/`.
- The README does not say whether `requirements.txt` installs the bundled `robomaster` wheel. Check this before the first run.
- No measured results are given, such as frame rate, latency or hit rate.
- License is GPL-3.0: if you distribute software based on this code, you must release its source under the same license.
- Created 2025-09-03, last changed 2026-01-01, 2 stars.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
