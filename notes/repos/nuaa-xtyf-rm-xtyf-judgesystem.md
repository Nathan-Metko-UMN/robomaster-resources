# RM-XTYF-JudgeSystem: referee serial simulator, XTYF (NUAA), season 2027

<!-- source: https://github.com/NUAA-XTYF/RM-XTYF-JudgeSystem -->
<!-- section: tools/referee-sim -->
<!-- about: Windows app that sends 16 simulated RoboMaster 2027 V1.0.0 referee message types over UART to test a robot's main controller, with JSON scenarios and JSONL or BIN export. -->

Windows desktop app by team XTYF (NUAA) that imitates the on-robot referee system and sends 16 regular UART message types to a robot's main controller. It is for testing parsers, state logic and navigation. Version 0.2.0; output is checked in software, not yet proven with a real main controller.

[Repository](https://github.com/NUAA-XTYF/RM-XTYF-JudgeSystem) · Python · XTYF (Nanjing University of Aeronautics and Astronautics) · 2027 · license: not stated · last change 2026-11-06

## What you need

- Windows x64
- Python 3.11 or newer
- PySide6 6.11.2
- pySerial 3.5
- PyInstaller 6.22.3 (for packaging)
- A COM port connected to the robot's main controller, 115200 baud, 8N1, no flow control (only for hardware tests)

## Build and run

1. Create the environment in the repository root: `py -3.11 -m venv .venv`
2. Install dependencies: `.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt`
3. Start the app: `.\.venv\Scripts\python.exe -m rm_judge_sim`. It opens in preview mode as red sentry 7, RMUL 3V3, with the serial port closed.
4. Edit a message and send it once, or tick periodic messages and start periodic sending. You can also load a JSON file from `scenarios/` and start, pause, reset or loop it.
5. For hardware, read `docs/connection.md`, select the COM port, connect, then press send. Connecting alone sends nothing.
6. Export up to the latest 5000 frames as JSONL (fields and hex) or BIN (raw frames joined together).
7. Run the tests: `.\.venv\Scripts\python.exe -m unittest discover -s tests -v`. The app also accepts `--self-check --report result.json` and, for an offscreen GUI check, `--smoke-test --report gui.json`.
8. Build the Windows program with `powershell -ExecutionPolicy Bypass -File scripts\build.ps1`, then package it with `.\.venv\Scripts\python.exe scripts\package.py`

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/NUAA-XTYF/RM-XTYF-JudgeSystem/blob/main/README.md) | Usage, 2027 message changes, scenario format and build commands (Chinese) |
| `docs/connection.md` | How to connect the simulator to a main controller |
| `docs/protocol-2027-audit.md` | Record of the check against the 2027 protocol |
| `docs/architecture.md` | Interface description |
| `docs/validation.md` | Software acceptance record |
| [`rm_judge_sim/`](https://github.com/NUAA-XTYF/RM-XTYF-JudgeSystem/tree/main/rm_judge_sim) | Python package of the app, run with `-m rm_judge_sim` |
| `scenarios/navigation_supply.json` | Match stage, position, map overlay, damage, shooting, supply zone and match result |
| `scenarios/infantry_damage_shoot.json` | Hit sequence and coordinates, health, shooting, penalties and supply |
| `scenarios/sentry_posture.json` | Blue sentry posture, enhancement flags, timers and target switching |
| [`scripts/`](https://github.com/NUAA-XTYF/RM-XTYF-JudgeSystem/tree/main/scripts) | Build and packaging scripts: `build.ps1` and `package.py` |
| [`tests/`](https://github.com/NUAA-XTYF/RM-XTYF-JudgeSystem/tree/main/tests) | Unit tests |
| [`requirements-dev.txt`](https://github.com/NUAA-XTYF/RM-XTYF-JudgeSystem/blob/main/requirements-dev.txt) | Dependencies to install for development |

## Good to know

- The protocol is fixed to RoboMaster 2027 V1.0.0 (20261029). Scenario files must state year and version; 2026 files are rejected and not migrated.
- 2027 sizes in bytes: 0x0003 health 24, 0x0101 field 8, 0x0204 buffs 7, 0x0206 damage 7, 0x0209 RFID 6. 0x020B drops engineer coordinates for those of a "heavy" unit (likely a robot type; check the official protocol) plus reserved bits.
- RFID bit 19 no longer means the supply zone in 2027. Changing only the version string in an old scenario therefore gives wrong data.
- It is not a match simulator: health loss, cooling and countdowns are not calculated. Set these values by hand or in the timeline. Scenario values are demonstrations, not official level parameters.
- The hit sequence number is a separate u16, unrelated to the frame sequence number. Increase it for each new hit, by hand or in the timeline.
- Pausing a timeline does not stop periodic sending, and the last state keeps being sent after a scenario ends. Use the stop button to end all output.
- Triggering map message 0x0303 sends it at once, repeats it 4 times at 100 ms intervals, then holds the latest content at 1 Hz. Minimum operator interval is 0.5 s, or 3 s in semi-automatic mode.
- The README points to ready-made zip files in `dist/`, but the repository has no `dist` folder. Run from source or build it yourself.
- No license is stated, so ask the team before reusing code. The official protocol PDF is not included.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
