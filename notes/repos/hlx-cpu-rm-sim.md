# rm-sim: Windows desktop stress analysis (FEA) for robot parts, by HLX-CPU

<!-- source: https://github.com/HLX-CPU/rm-sim -->
<!-- section: mechanical/design-skills -->
<!-- about: Windows Python program that checks the strength of robot parts and small assemblies from STEP files using CalculiX, with reports in Chinese. -->

A Python desktop program for checking the strength of brackets, plates and small assemblies on any robot. You import a STEP file, click faces to set supports and loads, and it meshes with gmsh, solves with CalculiX and writes stress plots and a Chinese report. Static, assembly and modal analysis are listed as working.

[Repository](https://github.com/HLX-CPU/rm-sim) · Python · license: MIT · last change 2026-11-23

## What you need

- Windows 10 or 11 (the platform the GUI and solver launcher were verified on)
- Python 3.12 or 3.13 (developed on 3.13.3)
- CalculiX 2.22, installed separately
- Python packages from `requirements.txt`; the README credits gmsh, PyVista/VTK, PySide6, meshio, ccx2paraview, NumPy and Matplotlib
- Optional: Project Chrono in a separate Python 3.12 environment, for rigid-body motion
- Optional: SolidWorks on Windows, only for native assembly import

## Build and run

1. Clone: `git clone https://github.com/HLX-CPU/rm-sim.git`, then `cd rm-sim`.
2. Create the environment: `py -3.13 -m venv .venv`, then `.\.venv\Scripts\python.exe -m pip install -r requirements.txt`.
3. Download CalculiX from https://www.dhondt.de/.
4. Run `Copy-Item config.example.json config.json` and set `ccxPath` in `config.json` to your CalculiX executable.
5. Check the setup without opening a window: `$env:QT_QPA_PLATFORM = "offscreen"`, then `.\.venv\Scripts\python.exe main.py --selfcheck`.
6. Clear that variable or open a new shell, then start the GUI: `.\.venv\Scripts\python.exe main.py`. A `.bat` launcher in the top folder does the same.
7. Solve the sample part: `.\.venv\Scripts\python.exe main.py --batch examples\part_beam.json`. For assembly contact use `examples\assembly_contact.json`.
8. Read the output in `examples/part_beam/cases/case_001/`: `results.json`, `report.md`, `mises.png`, `displaced.png` and the raw CalculiX files.

## Where things are

| Path | What is there |
|---|---|
| [`main.py`](https://github.com/HLX-CPU/rm-sim/blob/main/main.py) | Single entry point: GUI, `--selfcheck`, `--batch`, `--smoke` |
| [`config.example.json`](https://github.com/HLX-CPU/rm-sim/blob/main/config.example.json) | Template for the solver path setting |
| [`examples/`](https://github.com/HLX-CPU/rm-sim/tree/main/examples) | Batch job definitions, including a beam part and an assembly contact case |
| [`samples/`](https://github.com/HLX-CPU/rm-sim/tree/main/samples) | STEP sample files |
| `app/ARCHITECTURE.md` | Code layers, folder rules and data flow |
| `app/rm_sim/solver/` | CalculiX input writer, solver control, result parsing, modal analysis, Chrono link |
| `app/rm_sim/gui/` | Main window, 3D viewport, dialogs and panels |
| `app/docs/connections.md` | Physical assumptions and limits of each connection type |
| `app/docs/` | 49 module design notes: reasons, checks done, remaining limits |
| [`verify/`](https://github.com/HLX-CPU/rm-sim/tree/main/verify) | 81 check scripts and the regression runner `run_regression.py` |
| [`tools/`](https://github.com/HLX-CPU/rm-sim/tree/main/tools) | SolidWorks add-ins (C#/VBA) and assembly export helpers |
| [`chrono-environment.yml`](https://github.com/HLX-CPU/rm-sim/blob/main/chrono-environment.yml) | By its name, the environment file for the optional Chrono setup |

## Good to know

- Reports are in Chinese and the README describes a Chinese desktop program. No English interface is mentioned. The full user manual is a Chinese Markdown file in the top folder.
- Internal units are N, mm, MPa, tonne and second: gravity is 9810 mm/s^2 and steel density is 7.85e-9 t/mm^3. STEP files in other units are converted; files with no unit are treated as mm with a warning.
- Assemblies can use bonded (tie), separable contact with friction, bolt and pin connections. The program finds touching faces and drafts connections for you to confirm. Contact is simplified compared with commercial FEA.
- No shell elements and no composite materials, so carbon fiber plate cannot be modeled as a laminate. Large-deformation analysis is off (small strain only).
- Materials are linear elastic, plus a minimal bilinear plasticity case whose parameters were not calibrated by material tests. Damage analysis is not implemented.
- Drop and motion cases pass rigid-body loads one way into a quasi-static solve. There are no stress waves or plasticity, and the README says impact stresses are not trustworthy.
- Meant for small and medium models, with an example of about 20,000 nodes. A memory guard stops the solve when the limit is exceeded. Whole-assembly modes were verified only with bonded connections.
- The author says results were cross-checked against theory and recalculation, but the README gives no error figures. Check scripts default to `E:/rm_sim` paths; override with `RM_SIM_VERIFICATION_ROOT` and `RM_SIM_PYTHON`.
- MIT license. CalculiX is GPL, is not bundled and runs as a separate process. The `tools/` content also has its own repository, HLX-CPU/solidworks-tools. Team and season are not stated.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
