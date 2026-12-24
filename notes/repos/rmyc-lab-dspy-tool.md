# dspy-tool: convert RoboMaster .dsp program files to and from Python (RMYC-Lab)

<!-- source: https://github.com/RMYC-Lab/dspy-tool -->
<!-- section: s1-ep/projects -->
<!-- about: Python command-line tool that converts DJI RoboMaster .dsp program files to Python or XML and back, with a terminal file manager for browsing them. -->

Python command-line package by RMYC-Lab that decodes DJI .dsp program files to Python or raw XML and encodes Python back to .dsp. It also includes a terminal file manager for browsing .dsp files. It is a desktop utility, not robot firmware.

[Repository](https://github.com/RMYC-Lab/dspy-tool) · Python · license: GPL-2.0 · last change 2024-05-01

## What you need

- Python 3.8 or later
- pip, for the PyPI install
- Git and flit, only for installing from source
- Windows, for the file manager shortcuts that open Windows Explorer

## Build and run

1. Install from PyPI: `pip install dspy_tool`.
2. Or from source: `git clone https://github.com/RMYC-Lab/dspy-tool.git`, enter the cloned `dspy-tool` folder, then run `flit install`.
3. Decode to Python: `dsp-codec program.dsp -o OUTPUT_FOLDER -f FILE_NAME`. Without `-f`, the name is built from the input name and current time.
4. Decode to the raw XML instead: add `-r`. Print to the screen instead of a file: add `-s`.
5. Encode Python to .dsp: `dsp-codec program.py -t TITLE -c CREATOR`, which sets the title and creator stored for the file.
6. Register a folder for the file manager: `dsp-fm --add FOLDER`. Check the list with `dsp-fm --list`, remove one with `dsp-fm --remove FOLDER`.
7. Open the terminal interface: `dsp-fm --tui`. It scans the registered folders and shows Python code on the right. Keys: C copy code, D decode and open in Explorer, O open folder, S change style, Q quit.
8. If the commands are not found, check the PATH variable or use `python -m dspy_tool.cli.dsp_codec` and `python -m dspy_tool.cli.file_manager`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/RMYC-Lab/dspy-tool/blob/main/README.md) | Install steps, all options for both commands, short Q&A (Chinese) |
| [`src/`](https://github.com/RMYC-Lab/dspy-tool/tree/main/src) | Python source of the package |
| [`pyproject.toml`](https://github.com/RMYC-Lab/dspy-tool/blob/main/pyproject.toml) | Python project and packaging configuration |
| [`LICENSE`](https://github.com/RMYC-Lab/dspy-tool/blob/main/LICENSE) | GPL-2.0 license text |

## Good to know

- The README does not say which DJI robots or app versions produce compatible .dsp files, and it reports no tests. Try a decode and re-encode on a copy of your file first.
- `--dc` removes the comments that mark graphical blocks, which start with `#block`.
- `--pc` turns `_xx_xx_xx_` style sequences in a .dsp file back into Chinese characters (UTF-8).
- Since version 0.1.1, the `--std-out` mode returns the decoded text directly so other programs can use it.
- The source install steps say to enter `dji-dsp-tools`, but the clone command creates a folder named `dspy-tool`.
- The license is GPL-2.0. The last recorded repository change was 2024-05-01.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
