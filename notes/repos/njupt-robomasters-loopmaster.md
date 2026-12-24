# LoopMaster: live variable scope for ARM Cortex-M over SWD, NJUPT RoboMaster team

<!-- source: https://github.com/njupt-robomasters/LoopMaster -->
<!-- section: tools/debugging -->
<!-- about: Python GUI and command-line tool that plots live variables from a running ARM Cortex-M chip over SWD with a CMSIS-DAP/DAPLink probe, at presets up to 1000 Hz. -->

PC tool that reads variables from a running ARM Cortex-M chip through a debug probe and plots them live, without adding code to the firmware. From the RoboMaster team of Nanjing University of Posts and Telecommunications. Not tied to one robot type. Archived, no stated release or test results.

[Repository](https://github.com/njupt-robomasters/LoopMaster) · Batchfile · PoTenTial (Nanjing University of Posts and Telecommunications) · license: not stated · last change 2026-05-03

## What you need

- CMSIS-DAP or DAPLink debug probe (detected automatically)
- ARM Cortex-M target with SWD access
- Wiring: SWCLK, SWDIO and GND
- ELF or AXF file of the firmware running on the chip
- Python (version not stated)
- pyocd >= 0.36
- pyside6 >= 6.6, pyqtgraph >= 0.13, numpy >= 1.24
- rich >= 3.0, PyYAML >= 6.0, openpyxl >= 3.0

## Build and run

1. From the repository folder, activate a Python virtual environment (the README uses `.venv\Scripts\activate`) and run `pip install -r requirements.txt`.
2. Start the GUI with `python main.py scope`, or pass the firmware file directly: `python main.py scope path/to/firmware.elf`.
3. To name the chip and its CMSIS-Pack, add options such as `--pack path/to/STM32G0xx.pack --target stm32g0b1retx`.
4. If no file was passed, click `Import ELF/AXF`. Then use Probe > Scan Probes and Connect. The status dot turns green when connected.
5. Tick variables in the left tree. Expand a struct to tick single members.
6. Pick a rate preset (1, 10, 50, 100, 200, 500 or 1000 Hz) or enter your own, then press START. Use STOP to end and `Export CSV` to save the time series.
7. Without the GUI, inspect firmware with `python main.py info`, `symbols`, `variables` or `struct`, each followed by the ELF path. Example: `python main.py variables fw.elf --filter gimbal`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/njupt-robomasters/LoopMaster/blob/main/README.md) | Chinese usage guide: install, GUI steps, command-line examples, configuration |
| [`main.py`](https://github.com/njupt-robomasters/LoopMaster/blob/main/main.py) | Entry point for the GUI and the command-line tools |
| `config/settings.yaml` | SWD clock, default sample rate, buffer length, type depth, output format |
| `src/core/` | Data models, sampling engine and SWD backend |
| `src/parser/` | ELF/DWARF parsing, variable list and struct layout |
| `src/ui/` | Command-line interface and GUI |
| `src/utils/` | Exporters for CSV, JSON, Excel and terminal tables |
| [`requirements.txt`](https://github.com/njupt-robomasters/LoopMaster/blob/main/requirements.txt) | Python dependencies |
| [`install.cmd`](https://github.com/njupt-robomasters/LoopMaster/blob/main/install.cmd) | Windows command script, not explained in the README |

## Good to know

- Variables are found from the symbols and DWARF type data in the ELF/AXF file, so firmware built without debug information will probably lack types and struct members.
- Defaults in `config/settings.yaml`: 4 MHz SWD clock, 100 Hz sampling, 10 s buffer, type expansion up to 10 levels deep.
- 1000 Hz is the highest preset, not a measured result. The README gives no benchmark or limit on the number of variables. The status bar shows the rate actually reached.
- The README covers reading and plotting only. It does not mention writing variables or tuning parameters live.
- Only CMSIS-DAP/DAPLink probes are listed. ST-Link and J-Link are not mentioned.
- The command-line tools can export symbol and variable lists, for example to CSV, JSON or Excel. The GUI exports sampled data as CSV.
- The example firmware is `Gimbal_G0B1.elf` with an STM32G0B1 target. The `input_files/` folder shown in the README is not in the top-level file list, so supply your own ELF.
- The README install steps use Windows paths. Linux and macOS are not mentioned.
- No license is stated. The repository is archived, and its creation and last change are both dated 2026-05-03, so do not expect fixes.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
