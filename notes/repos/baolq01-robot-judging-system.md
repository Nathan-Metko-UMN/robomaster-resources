# Campus contest scoring and score display system, HUST, 2026

<!-- source: https://github.com/baolq01/robot-judging-system -->
<!-- section: tools/referee-sim -->
<!-- about: Python and PyQt5 scoring system for a HUST campus RoboMaster contest: a head referee PC sends commands over LAN UDP to red and blue score displays. -->

Three-PC scoring system for the third RoboMaster campus contest at HUST. The head referee's PC sends match time, bonus random numbers and scoring commands over LAN UDP; a red and a blue PC each compute and show their score. The README says it was used in the contest finals.

[Repository](https://github.com/baolq01/robot-judging-system) · TeX · 2026 · license: Apache-2.0 · last change 2026-01-30

## What you need

- 3 computers: head referee, red display, blue display
- A local network connecting all three (UDP)
- Python on the referee PC; the bundled `python311.dll` points to Python 3.11
- Python packages from `requirements.txt`
- PyQt5
- PyInstaller, only to rebuild the display program
- Windows on the display PCs, for the prebuilt `.exe` files

## Build and run

1. Install the libraries: `pip install -r requirements.txt`.
2. Find the LAN IP address of each display PC and enter it at the top of `refsys/send_end.py`.
3. Copy `recv_end-red/` to the red PC and `recv_end-blue/` to the blue PC, including the DLLs and the `platforms` folder.
4. On the head referee's PC, run `python send_end.py` from `refsys/`.
5. On the red PC, run `recv_end-red\recv_end.exe`.
6. On the blue PC, run `recv_end-blue\recv_end.exe`.
7. To rebuild a display, set the team color in `refsys/recv_end.py`, then run `pyinstaller --onefile --collect-all PyQt5 recv_end.py` in `refsys/`.
8. Copy the new `recv_end.exe` to the target PC together with the DLL files PyQt needs.

## Where things are

| Path | What is there |
|---|---|
| `refsys/send_end.py` | Head referee control program; display PC addresses are set at the top |
| `refsys/recv_end.py` | Source of the score display; team color is set here before building |
| `refsys/recv_end.spec` | PyInstaller build specification for the display |
| `refsys/fix_dlls.bat` | Batch file, by its name for DLL problems; the README does not explain it |
| `refsys/dist/` | Build output: display program and its DLLs |
| [`recv_end-red/`](https://github.com/baolq01/robot-judging-system/tree/main/recv_end-red) | Ready-to-run red display with DLLs and images `0.png` to `9.png` |
| [`recv_end-blue/`](https://github.com/baolq01/robot-judging-system/tree/main/recv_end-blue) | Ready-to-run blue display with DLLs and images `0.png` to `9.png` |
| [`refsys-workgraph.png`](https://github.com/baolq01/robot-judging-system/blob/main/refsys-workgraph.png) | By its name, the system block diagram |
| [`requirements.txt`](https://github.com/baolq01/robot-judging-system/blob/main/requirements.txt) | Python package list |

## Good to know

- This is a standalone scoring tool for a campus contest. The README describes no link to the official DJI referee system or to robot hardware; points are entered by the head referee.
- The README does not list the scoring rules or point values. Read `refsys/send_end.py` and `refsys/recv_end.py` before adapting it to another contest.
- Red and blue need separate builds because the team color is set in the source before packaging.
- Each display computes its own score. The author suggests moving all calculation to the sender and using the displays only for output, to cut cross-machine debugging time.
- Side referees have no input of their own. The author proposes iOS/Android apps for them that report to a host program; this is listed as future work.
- The displays also show a QR code with a random number generated on the display PC. The README does not explain how it is used in the match.
- Development was short: started January 26 at 18:00 and finished debugging January 28 at 12:00. The author calls it their first project combining a UI with LAN coordination.
- The README does not say what happens when a UDP message is lost or a display restarts mid-match. Test both before using it in an event.
- License: Apache-2.0. Files prefixed `_old` in `refsys/` appear to be earlier versions.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
