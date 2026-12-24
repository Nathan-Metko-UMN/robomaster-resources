# AlwaysLC² Radar: radar station software overview, VGD (Chang'an University), RM2026

<!-- source: https://github.com/AlwaysLC/AlwaysLC -->
<!-- section: vision/radar -->
<!-- about: README-level design of VGD's RM2026 radar station: robot localization, PlutoSDR radio decoding and an anti-drone gimbal; the source code is not included. -->

README for the RM2026 radar station of team VGD, Chang'an University. It describes three subsystems: robot detection and field localization, PlutoSDR radio reception, and a camera-guided anti-drone gimbal. The repository holds only the README and a docs folder; the source code it describes is not there.

[Repository](https://github.com/AlwaysLC/AlwaysLC) · VGD (Chang'an University) · 2026 · license: Custom terms: team permission needed for commercial use or for entering contests under a non-VGD name · last change 2026-10-08

## What you need

- Ubuntu, Python 3.10 or newer, C++17
- CUDA, TensorRT, OpenCV
- PyTorch, YOLO, MobileNet, ByteTrack, PyQt5 (robot detection)
- GNU Radio and ZMQ (radio)
- 2x HikRobot MV-CS060-10UC-PRO cameras
- 1x PlutoSDR
- 1x two-axis gimbal with LINGKONG MS6015 motors
- CH341 USB serial adapter for the referee system link
- Laser module

## Build and run

1. These commands need the subsystem folders, which are not in this repository.
2. Robot detection: `conda activate HKR`, `cd ~/HKR_RACE`, then `python main.py --config config/params.yaml --device_config config/device.yaml`
3. Radio: in `~/PinyRadio-simulation` run `bash start_radio.sh`; add `both` for dual mode, or prefix `FACTION=blue` to set the team color.
4. Anti-drone: in `~/LaserTracking-2026-main` run `bash run.sh`; use `--no-show` for no GUI or `--test` for simulation.
5. Simulation, virtual serial pair: `socat -d -d pty,raw,echo=0,mode=666 pty,raw,echo=0,mode=666`, then note the two `/dev/pts/` names it prints.
6. Simulated referee system: `python3 ~/HKR_RACE/test_referee_sim.py /dev/pts/Y --faction red`
7. Simulated radio: `python3 ~/PinyRadio-simulation/test_radio_sim.py`

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/AlwaysLC/AlwaysLC/blob/main/README.md) | Architecture diagrams, module tables, start commands, hardware list and roadmap for all three subsystems |
| [`docs/`](https://github.com/AlwaysLC/AlwaysLC/tree/main/docs) | Contents not listed here. The README plans architecture, protocol, deployment and per-subsystem documents in it, and says documentation is still being moved there |

## Good to know

- The top level has only `README.md` and `docs/`. The folders `HKR_RACE`, `PinyRadio-simulation` and `LaserTracking-2026-main`, and the startup command file the README cites, are absent, so nothing can be built or run from here.
- `HKR_RACE` is the main radar program. The README lists armor plate and robot detection, number classification, vehicle tracking, field localization, referee system communication, radio data input and a match status display.
- Radio data path: PlutoSDR, GFSK demodulation, frame parser, ZMQ publisher, then a RadioBridge in the main radar program. The README describes a custom GNU Radio module, `gr-gr_roboframe`.
- Anti-drone detection has two stages: a full-frame pass finds a region of interest, then a local pass finds the target position. The gimbal controller is labeled P + FF + D and sends commands over UART.
- The README gives no accuracy, frame rate, latency or range figures, and no model weights, datasets, library versions or install steps.
- The roadmap marks all three subsystems and basic simulation as done. Unified configuration, one-command deployment, automated tests, full offline simulation and shared logging are still open.
- Radio frequencies, access codes and keys are treated as sensitive. The README advises keeping them in local files such as `config/secret.yaml` that are not committed.
- No standard license. Without permission from the author and team, the README forbids commercial use of core source, entering related competitions under a non-VGD name, and sharing versions with sensitive settings or keys.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
