# rm_serial_monitor: serial telemetry monitor for auto-aim, Shark (Jiangnan University)

<!-- source: https://github.com/JNU-SHARK/serial_vision -->
<!-- section: tools/debugging -->
<!-- about: Python tool that forwards auto-aim serial frames from a Jetson over UDP to a Windows plotting GUI, with recording, offline decoding, tracking analysis and a demo mode. -->

Python tool that launches a team's auto-aim program on a Jetson or Linux computer, forwards its raw serial frames over UDP, and plots them live on a Windows PC. It also records and decodes `.bin` logs, and estimates tracking error, step response and delay. A demo mode needs no robot.

[Repository](https://github.com/JNU-SHARK/serial_vision) · Python · SHARK (Jiangnan University, Xiake Bay Campus) · license: not stated · last change 2026-12-21

## What you need

- Jetson or other Linux onboard computer running the auto-aim program (sender)
- Windows PC for the plotting GUI (receiver)
- Python 3.11 for the GUI; the README says PyQt5 and PyQtWebEngine wheels do not work on Python 3.13
- PyQt5 and PyQtWebEngine, installed through the `gui` extra
- Network link between both computers; UDP port 9871 for serial frames, 9870 for EKF data in the examples
- An auto-aim project with a vision executable; the example uses `standard_mpc`

## Build and run

1. Try it without a robot. On Windows, in the repository folder, install with `py -3.11 -m pip install -e ".[gui]"`, then run `py -3.11 -m serial_monitor --demo`.
2. For live data, start the Windows GUI with `py -3.11 -m serial_monitor --port 9871 --ekf-port 9870`, or double-click `scripts\start_gui.bat`.
3. On the Jetson, copy `configs/connection.example.yaml` to `configs/connection.yaml` and fill in your settings, or pass them as arguments in the next step.
4. On the Jetson, run `./scripts/start_linux.sh --project <path> --config configs/balance1.yaml --binary standard_mpc --target <windows-ip> --port 9871`. This replaces your usual auto-aim start command.
5. To decode a recording, run `py -3.11 -m serial_monitor decode <file.bin> -o out/ --plot`, or open the offline GUI with `py -3.11 -m serial_monitor offline`.
6. Without the GUI packages, install the core with `py -3 -m pip install -e .` and use browser mode: `py -3 -m serial_monitor --server --demo`.
7. Run the tests with `py -3.11 -m unittest discover -s tests` or `scripts\run_tests.bat`.

## Where things are

| Path | What is there |
|---|---|
| `docs/protocol.md` | Protocol document; read first to compare with your own serial frames |
| `docs/installation.md` | Installation guide |
| `docs/usage.md` | Usage guide |
| `docs/architecture.md` | Architecture description |
| `configs/connection.example.yaml` | Template for the connection settings |
| [`scripts/`](https://github.com/JNU-SHARK/serial_vision/tree/main/scripts) | `install.bat`, `start_gui.bat` and `start_linux.sh` |
| `src/serial_monitor/core/` | SP protocol, CRC16 check and in-memory data store |
| `src/serial_monitor/communication/` | UDP receiver, live stream processing and EKF diagnostics receiver |
| `src/serial_monitor/integration/` | Launcher that wraps the vision program on Linux or Jetson (`aim_bridge`) |
| `src/serial_monitor/analysis/` | Tracking error, step response and delay estimation |
| `src/serial_monitor/storage/` | Recording and replay of `.bin` files, plus the offline decoder |
| `src/serial_monitor/gui/` | QtWebEngine window, PyQtGraph oscilloscope and offline dialogs |

## Good to know

- The frame decoder is built around the SP protocol with CRC16. A robot with a different serial frame format will probably need changes in `src/serial_monitor/core/`.
- `start_linux.sh` starts the auto-aim program itself, so use it in place of the normal launch command, not next to it.
- The example points to a project called `visual_inspection_B` with `configs/balance1.yaml`. The README does not link that project, so replace the path, config and binary name with your own.
- There are three ways to view data: the default desktop waveform window, the classic PyQtGraph oscilloscope (`--classic`), and an HTTP server for a browser (`--server`).
- The README does not list the fields in a frame, or explain what the vision program must send for the EKF view. Check `docs/protocol.md` and `docs/usage.md`.
- The README gives no measured results, such as added delay, packet loss or maximum frame rate.
- Recordings in `records/`, logs in `logs/` and your local `configs/connection.yaml` are ignored by Git, so back them up separately.
- No license is stated, so the terms for reuse are unclear. Ask the team before you copy or publish the code.
- The repository was created on 2026-12-18 and last changed on 2026-12-21. This note is based on the README and top-level file list; the code and `docs/` were not read.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
