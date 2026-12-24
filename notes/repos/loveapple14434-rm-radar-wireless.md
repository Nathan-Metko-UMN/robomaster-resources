# RM_radar_wireless: PlutoSDR transmitter and receiver for the RoboMaster 2026 radar signal

<!-- source: https://github.com/LoveApple14434/RM_radar_wireless -->
<!-- section: vision/radar -->
<!-- about: Python and PlutoSDR tools that imitate the RoboMaster 2026 radar broadcast and jamming signals, then receive and decode positions, HP, ammo, economy, buffs and jamming keys. -->

Python tools for the 2026 University Championship radar station. One script imitates the field's official 2-GFSK broadcast or jamming source; the other receives, demodulates and decodes it. Decoding was checked on one official field recording. The authoring team is not named.

[Repository](https://github.com/LoveApple14434/RM_radar_wireless) · Python · 2026 · license: not stated · last change 2026-12-18 · **[Code tour](../code-tours/loveapple14434-rm-radar-wireless.md)**

## What you need

- PlutoSDR radio, default address `ip:192.168.2.1`; a USB URI also works
- Python 3
- `numpy`
- `pyadi-iio`
- `pylibiio>=0.25,<1` when the system libiio is 0.x
- Attenuator or shielded connection for bench tests
- No radio needed for offline decoding or `tests/test_roundtrip.py`

## Build and run

1. Create an environment and install: `python3 -m venv .venv`, then `.venv/bin/pip install -r requirements.txt`.
2. If importing `adi` reports `libiio version 1.x required, found version 0`, run `.venv/bin/pip install --force-reinstall "pylibiio==0.25"`.
3. Test without a radio: `.venv/bin/python tests/test_roundtrip.py`.
4. Test the radio in digital loopback, with nothing sent to the antenna: `.venv/bin/python tests/loopback_selftest.py --uri ip:192.168.2.1`.
5. Transmit the red-base broadcast at 433.2 MHz: `.venv/bin/python referee_tx.py --side red --mode info --uri ip:192.168.2.1`. Edit `sample_state.json` to change the content.
6. Receive it: `.venv/bin/python info_rx.py --side red --mode info --uri ip:192.168.2.1 --rx-gain-db 35`. Add `--verbose` for each frame or `--json-out` for a JSON Lines log.
7. Jamming: send with `referee_tx.py --side blue --mode jam --level 3 --key a1B2c3`; receive with `info_rx.py --side blue --mode jam` and the same `--level`.
8. Decode a recording: `info_rx.py --iq-in FILE --sample-rate 2083333 --mode info --side blue --verbose`. Takes `.c64` or `.npy`; set the rate to match your file.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/LoveApple14434/RM_radar_wireless/blob/main/README.md) | Signal parameters, commands, demodulation steps and known limits (Chinese) |
| [`info_rx.py`](https://github.com/LoveApple14434/RM_radar_wireless/blob/main/info_rx.py) | Receiver: live PlutoSDR input or recorded IQ files, frame decoding and logging |
| [`referee_tx.py`](https://github.com/LoveApple14434/RM_radar_wireless/blob/main/referee_tx.py) | Transmitter that imitates the field broadcast and jamming sources |
| [`rm_wireless/`](https://github.com/LoveApple14434/RM_radar_wireless/tree/main/rm_wireless) | Shared Python package; `modem.py` holds demodulation code |
| [`sample_state.json`](https://github.com/LoveApple14434/RM_radar_wireless/blob/main/sample_state.json) | Editable example state (positions, HP, economy, buffs) that the transmitter loads by default |
| [`requirements.txt`](https://github.com/LoveApple14434/RM_radar_wireless/blob/main/requirements.txt) | Python dependencies, including the `pylibiio` version limit |
| [`tests/`](https://github.com/LoveApple14434/RM_radar_wireless/tree/main/tests) | `test_roundtrip.py` (offline) and `loopback_selftest.py` (PlutoSDR digital loopback) |

## Good to know

- Signal settings cited from the 2026 rules: 1 MS/s, 52 samples per symbol, Gaussian BT 0.35. The red base broadcasts at 433.2 MHz and the blue base at 433.92 MHz. The red base carries blue team information.
- Decodes 0x0A01 positions, 0x0A02 HP, 0x0A03 remaining ammo, 0x0A04 economy and occupation, 0x0A05 buffs and sentry posture, plus the 6-character jamming key in 0x0A06.
- The README says positions, HP, ammo, economy, buffs and sentry posture from one official recording matched an existing decoder. It gives no range, packet loss or error rate figures.
- The receiver uses a 260 kHz low-pass cutoff to suppress level 3 jamming, which sits only 400 kHz away. It also tries inverted bits in case I and Q are swapped.
- Access Code matching is exact, with no tolerance for 1 to 2 bit errors. Lost information frames are recovered only by waiting for the next repeat, at about 10 Hz.
- Jamming keys are read only from complete 0x0A06 frames, with no voting across windows or partial-frame recovery. Live receive buffers are processed separately, so short gaps between them are possible.
- The transmitter loops one block, by default 8 rounds or about 0.8 s, so content and sequence numbers repeat. Actual rate is about 9.89 rounds/s. Changing data needs your own code calling `build_info_waveform()`.
- `--tx-gain-db` is chip gain, not antenna dBm. Defaults: -60 dB for information, which may be too weak on the bench and can be raised, and -10 dB for jamming. Use an attenuator or shielding to avoid receiver overload and interference.
- README commands use the author's local paths, and the field recording is not in the file list. No license is stated. No link to the rest of a radar station's software is described.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
