# RCS-Radar-SDR v2.0: 2-GFSK radio link for the RM2026 radar station (team not stated)

<!-- source: https://github.com/Gypsophilazd/RCS-Radar_SDR-Gypsophila -->
<!-- section: vision/radar -->
<!-- about: Python and ADALM-PLUTO software that receives and decodes the opponent's 2-GFSK broadcast and key for the RM2026 radar station, with a test transmitter and 28 hardware-free tests. -->

Python software that receives and decodes the opponent's radio broadcast, including its key, under the RoboMaster 2026 radar station rules. It also has a transmitter that generates test signals. The README describes a two-Pluto bench setup and its expected output, but gives no measured or match results. The author's team is not named.

[Repository](https://github.com/Gypsophilazd/RCS-Radar_SDR-Gypsophila) · Python · 2026 · license: not stated · last change 2026-05-01

## What you need

- ADALM-PLUTO for receive, connected by USB
- Second ADALM-PLUTO for transmit tests
- 433 MHz quarter-wave SMA antenna on each end
- Optional 433 MHz SAW filter at the receive antenna port
- Linux or Windows; the two ends can run different systems
- Python 3.10 or newer, NumPy below 2.0
- On Linux: `libiio0`, `libiio-dev`, `python3-libiio`
- pyqtgraph for the live dashboard
- RTL-SDR only for the legacy script `rx_4fsk_pipeline.py`

## Build and run

1. On Linux, run `sudo apt install libiio0 libiio-dev python3-libiio`, then `pip install -r requirements.txt`.
2. Check the software without hardware: `python3 -m pytest tests/ -v` (28 tests). `python3 main.py --demo` shows the GUI without a radio.
3. Find the Pluto addresses with `python3 setup_devices.py`. Set `pluto_uri` (transmit) and `pluto_rx_uri` (receive) in `config.json`.
4. Set `team_color` in `config.json` to your own color. Red listens to blue at 433.92 MHz; blue listens to red at 433.20 MHz. Keep `phy_mode` at `2gfsk`.
5. Start the test transmitter: `python3 tx_gfsk2_test.py --test-tx-enable --key RM2026 --mode info --attenuation 30`. Add `--uri` or `--freq 433.92` if needed.
6. Start the receiver: `python3 main.py --rx-only --no-gui`. Decoded frames print in the terminal, for example command `0x0A06` with key `RM2026`. Omit `--no-gui` for the dashboard.
7. Tune `rx_gain_db` from 45 dB until the printed IQ RMS is 0.05 to 0.40. Lower it by 5 dB above 0.50; raise it by 5 dB below 0.05.
8. For a separate Windows transmitter, copy all of `phy/`, `packet_decoder.py` and `tx_gfsk2_test.py`; `config.json` is optional.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Gypsophilazd/RCS-Radar_SDR-Gypsophila/blob/main/README.md) | Setup, troubleshooting, signal chain, packet format and frequency table, in Chinese |
| [`main.py`](https://github.com/Gypsophilazd/RCS-Radar_SDR-Gypsophila/blob/main/main.py) | Main entry point: receive only, transmit plus receive, or GUI demo |
| [`config.json`](https://github.com/Gypsophilazd/RCS-Radar_SDR-Gypsophila/blob/main/config.json) | Team color, jammer level, modulation mode, Pluto addresses, gain and attenuation |
| [`config_manager.py`](https://github.com/Gypsophilazd/RCS-Radar_SDR-Gypsophila/blob/main/config_manager.py) | Frequency plan and radio settings; run it alone to print the plan and scan for Plutos |
| [`tx_gfsk2_test.py`](https://github.com/Gypsophilazd/RCS-Radar_SDR-Gypsophila/blob/main/tx_gfsk2_test.py) | Standalone 2-GFSK test transmitter for info and jammer packets |
| [`rx_sdr_driver.py`](https://github.com/Gypsophilazd/RCS-Radar_SDR-Gypsophila/blob/main/rx_sdr_driver.py) | Pluto receive driver |
| [`dsp_processor.py`](https://github.com/Gypsophilazd/RCS-Radar_SDR-Gypsophila/blob/main/dsp_processor.py) | Selects and runs the 2-GFSK or legacy processing chain |
| [`phy/`](https://github.com/Gypsophilazd/RCS-Radar_SDR-Gypsophila/tree/main/phy) | Filters, clock recovery, 2-GFSK modem, access code search, frame reassembly, legacy modem |
| [`packet_decoder.py`](https://github.com/Gypsophilazd/RCS-Radar_SDR-Gypsophila/blob/main/packet_decoder.py) | CRC8 and CRC16 checks and RoboMaster frame parsing |
| [`visual_terminal.py`](https://github.com/Gypsophilazd/RCS-Radar_SDR-Gypsophila/blob/main/visual_terminal.py) | Live pyqtgraph dashboard |
| [`tests/`](https://github.com/Gypsophilazd/RCS-Radar_SDR-Gypsophila/tree/main/tests) | 28 tests that need no hardware, including a 2-GFSK loopback of command 0x0A06 |
| [`rx_pluto_pipeline.py`](https://github.com/Gypsophilazd/RCS-Radar_SDR-Gypsophila/blob/main/rx_pluto_pipeline.py) | Standalone script for the older 4-RRC-FSK mode, with a `--diagnose` option |

## Good to know

- Signal: 1 MSPS, 52 samples per symbol (about 19,231 baud), Gaussian BT 0.35, about 250.8 kHz deviation for the broadcast channels. There is no preamble, error correction or whitening.
- Each air packet is 216 bits: 64-bit access code, 32-bit header and 15-byte payload. Payloads are joined into RoboMaster frames, which are checked by CRC.
- It parses six commands: 0x0A01 positions, 0x0A02 HP, 0x0A03 ammo, 0x0A04 gold, outpost HP and zone state, 0x0A05 buffs, and 0x0A06 the six-character key.
- Info and jammer packets use different access codes. Normal IQ RMS with `frames=0` suggests a mismatch. The README does not explain how to switch the receiver to the jammer code.
- `target_jammer_level` (0 to 3) sets the opponent's jammer level. With `team_color`, it determines the receive frequency, sample rate and whether channel filtering is used.
- Transmit is blocked unless `--test-tx-enable` is given. The sample config sets `tx_attenuation_db` to 0, which is full power, so raise it for bench tests.
- The sample config gives both Plutos the address `ip:192.168.2.1`. Two units on one computer need separate addresses, which the README's single-computer example does not mention.
- The README lists `tx_signal_produce.py`, but the repository has `legacy_tx_signal_produce.py`. Check the imports in `main.py` before using its transmit mode.
- No range, packet error rate or match results are given, and no license is stated. Check the frequencies, access codes and frame format against the current official rules.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
