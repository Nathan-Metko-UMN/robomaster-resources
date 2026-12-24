# 3se_radar: SDR receiver for radar station info and jamming waves, 3SE team, 2026 protocol

<!-- source: https://github.com/3SE-Competitive-Robotics-Team/se3_radar -->
<!-- section: vision/radar -->
<!-- about: Python and GNU Radio code from team 3SE that receives and decodes the radar station's info and jamming waves on NanoSDR boards, with test transmitters and a web debug console. -->

Python and GNU Radio software by the 3SE Competitive Robotics Team that lets a radar station receive and decode the RoboMaster info wave and jamming wave. It also includes simulated transmitters and a web debug console. The README describes a first stage aimed at lab tests, not match use.

[Repository](https://github.com/3SE-Competitive-Robotics-Team/se3_radar) · Python · 3SE (Southeast University) · license: not stated · last change 2026-10-24

## What you need

- NanoSDR boards (Zynq-7010 + AD9363, Pluto compatible); the full lab setup uses 4: 2 transmit, 2 receive
- Ubuntu for matches; WSL2 with Ubuntu 24.04 for development
- GNU Radio 3.10 from apt, with gr-iio and gr-zeromq
- Python 3 (CI runs 3.10 and 3.12)
- apt packages: python3-zmq, python3-yaml, python3-numpy, python3-pytest, libiio-utils
- Web browser for the debug console

## Build and run

1. Install: `sudo apt install gnuradio python3-zmq python3-yaml python3-numpy python3-pytest libiio-utils`
2. Optional: `bash scripts/fetch_tcr_samples.sh` downloads IQ recordings made at a match venue by team TCR, used by some tests.
3. Run the tests with `python3 -m pytest`. Without GNU Radio, use `pip install -e .[dev]`; the flowgraph tests are then skipped.
4. Enter the IP address of each board in `config/boards.yaml`.
5. Start the console and all boards with `python3 scripts/radar.py`, or double-click `start_radar.bat` on Windows (runs through WSL).
6. Open `http://127.0.0.1:8800` and set team color, jamming level, jamming key, transmit attenuation and receive gain. Ctrl-C stops everything.
7. Without boards: `python3 scripts/radar.py --sim data/sim` loops recordings named `data/sim/<board name>.c64` through the receivers.
8. To run one board by hand: `python3 scripts/run_board.py rx_jam --show`. For a view-only console: `python3 scripts/webui.py`.

## Where things are

| Path | What is there |
|---|---|
| [`config/`](https://github.com/3SE-Competitive-Robotics-Team/se3_radar/tree/main/config) | Board IP addresses, roles and ports; edit `boards.yaml` first |
| [`scripts/`](https://github.com/3SE-Competitive-Robotics-Team/se3_radar/tree/main/scripts) | Entry points: `radar.py`, `run_board.py`, `webui.py`, `replay_iq.py` for offline IQ files |
| `rmwave/protocol/` | 2026 protocol: CRC, 0xA5 frames, commands 0x0A01 to 0x0A06, 27-byte air packets, access codes |
| `rmwave/phy.py` | Radio parameters: frequencies, bandwidth, sensitivity, samples per symbol |
| `rmwave/dsp.py` | numpy modulator and receive front end matched to GNU Radio, for loopback tests and replay |
| `rmwave/rx/` | Receive chain: access code sync, bit decisions, frame decoding, automatic frequency correction (AFC) |
| `rmwave/tx/` | Simulated info wave and jamming wave source |
| `rmwave/flowgraphs/` | GNU Radio transmit and receive flowgraphs written in Python, with their own README |
| `rmwave/webui/` | Debug console: telemetry, fault diagnosis, process control |
| `docs/rules_info_wave.md` | Excerpts of the rules, build specification and protocol on the info wave |
| `docs/research_open_source.md` | Survey of 2026 open-source solutions, radio parameters, design decisions; section 6 has the acceptance criteria |
| [`tests/`](https://github.com/3SE-Competitive-Robotics-Team/se3_radar/tree/main/tests) | pytest suite |

## Good to know

- Written for the 2026 communication protocol V2.0.0. The team plans to update `rmwave/protocol/` when the 2027 protocol is released, so check the version before use.
- GNU Radio handles only the radio side and frequency demodulation. Sync, packet decoding and frame parsing are in Python, linked over ZMQ, so most of the code can be tested without GNU Radio or boards.
- The console shows where reception fails, step by step: process, samples, level, in-band signal, access code, air packet, referee frame, result. It marks the first failing step in red and suggests a fix.
- The console also plots spectrum, waterfall, eye diagram, 120 s of frequency offset and access code bit errors. Crashed board processes restart after 1, 2, 5, 10, then 30 s.
- Transmit attenuation defaults to 70 dB; start high at short range. The README cites build specification S23: the match machine must not transmit.
- The console listens only on the local machine by default. With `--host 0.0.0.0`, anyone on the same network can also control the boards.
- Team color and jamming level are set by hand in this stage. The README gives no measured range, error rate or match results.
- The README does not cover antenna choice, NanoSDR firmware setup, or passing decoded data to the rest of a radar station.
- No license is stated, so reuse terms are unknown; ask the team. The linked documents appear to be in Chinese, but only the README was read for this note.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
