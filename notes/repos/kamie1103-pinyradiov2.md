# PinyRadioV2: GNU Radio TX/RX chain for the RM2026 radar station, PIONEER (SCNU)

<!-- source: https://github.com/Kamie1103/PinyRadioV2 -->
<!-- section: vision/radar -->
<!-- about: GNU Radio transmit and receive software that decodes the RM2026 radar station information and jamming waves, using a USRP B210 and PlutoSDR, with GUIs, a ROS 2 bridge and a simulation mode. -->

GNU Radio 3.10 module and match applications for the RoboMaster 2026 radar station radio link, by team PIONEER (South China Normal University). It sends and decodes the information and jamming waves, checks the referee frames and passes results to an embedded controller. Includes GUIs, a match launcher and simulation.

[Repository](https://github.com/Kamie1103/PinyRadioV2) · Python · PIONEER (South China Normal University) · 2026 · license: GPL-3.0-or-later · last change 2026-06-07

## What you need

- Ubuntu 22.04, or Ubuntu under WSL2
- GNU Radio 3.10
- CMake 3.8+ and build-essential
- Python 3, NumPy, PyQt5, python3-zmq
- Receive: USRP B210 mini with uhd-host
- Transmit: ADALM-Pluto (PlutoSDR) with libiio-utils
- Optional: ROS 2 and the rm_serial_driver package for the link to the embedded controller
- No radio hardware needed for simulation mode

## Build and run

1. Install packages: `sudo apt install -y git cmake build-essential pkg-config gnuradio python3-numpy python3-pyqt5 python3-sip python3-zmq python3-packaging libiio-utils usbutils uhd-host`
2. Build from the repository root: `cmake -S . -B build -DCMAKE_BUILD_TYPE=Release`, then `cmake --build build -j"$(nproc)"`. Test with `ctest --test-dir build --output-on-failure`.
3. Use the build without installing: `export PYTHONPATH="$PWD/build/test_modules${PYTHONPATH:+:$PYTHONPATH}"`. To install system-wide: `sudo cmake --install build`.
4. Check settings without a radio: `/usr/bin/python3 applications/roboframe_match_rx.py --team blue --level 3 --mode sim --dry-run`
5. Run the simulated link: `python3 examples/radar_v2/RadarV2.py`, or `MODE=sim ./applications/SCRIPTS/roboframe_match_rx_oneclick.sh random`
6. Check the radios: `iio_info -s` for the PlutoSDR, `uhd_find_devices` for the USRP, then `python3 applications/SCRIPTS/rf_hardware_diag.py --preflight-only`
7. Start the GUIs with `./applications/SCRIPTS/roboframe_match_tx_gui_oneclick.sh` and `./applications/SCRIPTS/roboframe_match_rx_gui_oneclick.sh`. Both build and install first, so expect a sudo prompt.
8. For a match, run `./rx_match_runtime.sh` (GUI) or add `--headless` for systemd or SSH. It uses ROS 2 topics `/Radio` and `/RadioFeedback`. It does not rebuild by default; add `--build` after code changes.

## Where things are

| Path | What is there |
|---|---|
| [`rx_match_runtime.sh`](https://github.com/Kamie1103/PinyRadioV2/blob/main/rx_match_runtime.sh) | Single entry point for match receiving: ROS 2 setup, wait for the USRP, GUI or headless start |
| [`applications/`](https://github.com/Kamie1103/PinyRadioV2/tree/main/applications) | Transmit and receive command-line programs, GUIs, protocol bridge |
| `applications/README.hardware.md` | Hardware bring-up guide; read before connecting radios |
| `applications/COMM/` | Control parsing, frequency plan, radio packets, ROS 2 bridge to the embedded controller |
| `applications/SCRIPTS/` | One-click launchers, hardware diagnosis, data analysis, WSL2 PlutoSDR attach script |
| `modules/gnuradio/python/roboframeV2/` | Python signal processing blocks and their tests |
| `modules/gnuradio/grc/` | Block definitions for GNU Radio Companion |
| `examples/radar_v2/RadarV2.py` | Runnable simulated flowgraph |
| `resources/docs/ALGORITHM_AND_ARCHITECTURE.md` | Detailed algorithm and architecture description |
| `resources/docs/TEST_AND_RECORDS.md` | Test and run records |
| [`deploy/`](https://github.com/Kamie1103/PinyRadioV2/tree/main/deploy) | Sample systemd and autostart files with notes |
| [`logs/`](https://github.com/Kamie1103/PinyRadioV2/tree/main/logs) | Runtime output: decoded frames, receive diagnostics, optional IQ captures |

## Good to know

- Modulation is 2-GFSK at 19.230769 ksym/s (1e6 / 52), 52 samples per symbol, Gaussian BT 0.35 truncated to 4 symbol periods. Deviation = signal bandwidth / 2 - sample rate / 52.
- Signal bandwidth is 0.54 MHz for the information wave and 0.94, 0.86 and 0.25 MHz for jamming levels 1, 2 and 3. Frequencies and filters are set from team color and jamming level.
- Receive chain per wave: frequency-shifting FIR, AGC, quadrature demodulation, offset compensation, Gaussian filter, symbol sync, bit decision, access code search.
- After the access code, the `00 0F 00 0F` physical header is removed and fragments are reassembled. Frames start with 0xA5, use CRC8 on the header and CRC16 on the whole frame, and carry commands 0x0A01 to 0x0A06.
- The receiver sends only decoded facts: 0xC5 (jamming key) and 0xD5 (combined information wave state). Referee system decisions, rate limiting and UART forwarding are left to the embedded controller.
- If receive diagnostics show clipping above about 1%, lower `USRP_RX_GAIN` or add an attenuator.
- The index entry calls decoding weak under level 2-3 jamming. The README itself gives no decode rate, range or error figures; look in the test records document.
- The README states GPL-3.0-or-later, while GitHub does not recognize the license (NOASSERTION). Read `LICENSE` before reusing code.
- The README links `OPEN_SOURCE_REPORT.md`, which is not in the top-level file list. Radio recordings shared by others from the southern and eastern regionals are on Baidu Netdisk (code 2026), linked at the end of the README.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
