# RM2026 Wireless Link: SDR receiver and decoder for the radar station, PnX, season 2026

<!-- source: https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Wireless -->
<!-- section: vision/radar -->
<!-- about: Python and GNU Radio module that receives and decodes the RM2026 radar station jamming and info signals with an ANTSDR E200, live or from `.c64` recordings. -->

Python module for the radar station by PnX (HKUST Guangzhou). It receives the official over-the-air jamming and info signals, decodes jamming keys and robot data, and uploads keys through the referee system. It covers live reception and offline parsing of `.c64` IQ recordings.

[Repository](https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Wireless) · Python · PnX (Hong Kong University of Science and Technology, Guangzhou) · 2026 · license: not stated · last change 2026-05-31

## What you need

- ANTSDR E200 software-defined radio (Pluto-compatible IIO device) for live reception
- Yagi antenna for the 430-440 MHz band
- Referee system serial port, to read the jamming level and upload keys
- Ubuntu 22.04 computer with system Python at `/usr/bin/python3`
- GNU Radio 3.10 or newer
- pyadi-iio / libiio, for live reception only
- pyserial, for referee system communication
- numpy, for offline parsing

## Build and run

1. Install GNU Radio 3.10+, pyadi-iio / libiio, pyserial and numpy for the system Python. The README gives no install commands.
2. Start every script from the repository root with `env -u PYTHONHOME -u PYTHONPATH /usr/bin/python3 ...` so Conda does not break the GNU Radio library paths.
3. Live: run `tools/sequential_single_freq_rx.py --team blue --rx-uri ip:192.168.2.10 --referee-port /dev/ttyACM0 --status-out runtime/wireless_status.json`. Set `--team` to your own color.
4. Without a referee serial port: run `tools/sequential_single_freq_rx.py --team blue --no-referee --manual-stage jam2 --loops 1`.
5. To save raw IQ during live reception, add `--record-iq-dir recordings/manual/wireless`.
6. Offline jamming file: `tools/field_recording_parse.py --iq-in <file.c64> --mode jam --team blue --jam-level 1 --sample-rate 2083333`.
7. Offline info file: `tools/field_recording_parse.py --iq-in <file.c64> --mode info --team blue --jam-level 3 --sample-rate 2083333 --rx-preprocess dc_block`.
8. For JSON output from the offline parser, add `--json-out runtime/info_decode.json`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Wireless/blob/main/README.md) | Setup, commands, decoded fields and design notes (Chinese) |
| [`config.yaml`](https://github.com/PnX-HKUSTGZ/RoboMaster-2026-Radar-Wireless/blob/main/config.yaml) | Default settings for running the module on its own |
| `tools/sequential_single_freq_rx.py` | Entry point for live match reception |
| `tools/field_recording_parse.py` | Offline parser for one IQ recording |
| `tools/field_recording_regression.py` | Regression test on recordings |
| `tools/wireless_status_dashboard.py` | Terminal dashboard for the link status |
| `tools/replay_iq_tx.py` | IQ replay and transmit tool for debugging |
| `wireless_link/protocol.py` | Over-the-air and referee frame formats |
| `wireless_link/decoder.py` | Bit stream scan, partial frame recovery, info field extraction |
| `wireless_link/pluto_rx.py` | GNU Radio flowgraph for live SDR reception |
| `wireless_link/referee_link.py` | Referee system serial communication and packet sending |
| `wireless_link/sequential_receiver.py` | Match state machine that switches between jamming and info reception by referee level |

## Good to know

- Reception runs in order: jamming level 1, jamming level 2, then the info signal once level 3 is reached. Example windows are 1.5 s for jamming (`--window-s`) and 0.75 s for info (`--info-window-s`).
- Decoded commands: `0x0A01` positions in cm, `0x0A02` HP, `0x0A03` remaining ammo, `0x0A04` economy and occupation status, `0x0A05` buffs, cooling and sentry posture, `0x0A06` jamming key.
- The live status file is written continuously. Fields include `strict_key`, `recovered_key`, `info_positions_cm`, `info_economics`, `info_remaining_bullets`, `frame_counts` and `partial_frame_counts`.
- `recovered_key` is only diagnostic by default. It is uploaded only with `--allow-recovered-key-upload`.
- Default bit order is `msb_all`. Transmit CRC8 is `reflected`; receive CRC8 is detected automatically so older recordings still parse.
- The README advises `--rx-preprocess dc_block` for offline info parsing, because DC offset harms GFSK demodulation.
- In matches, a higher-level `radar_competition` program normally generates the parameters that override `config.yaml`. It is not in the file list, so integration with your own radar station is up to you.
- The README gives no decode rate, range or wiring details. Its examples use 2026-05-30 files under `recordings/data/`; the listing does not show the folder contents, so check that they are included.
- No license is stated, so ask the team before reusing the code. The repository was created and last changed on 2026-05-31.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
