# Code tour: RM_radar_wireless: PlutoSDR transmitter and receiver for the RM2026 radar broadcast

<!-- source: https://github.com/LoveApple14434/RM_radar_wireless -->
<!-- section: vision/radar -->
<!-- about: Python tools for PlutoSDR that emulate the RM2026 radar information and jamming waves, then receive and decode positions, HP, ammo, economy, buffs and jam keys. -->

Python command line tools for a computer with a PlutoSDR radio. `referee_tx.py` emulates the field's 2-GFSK information and jamming waves; `info_rx.py` receives and decodes them, live or from a recording. Both ends and their tests are present, but there is no link to a radar station program.

[Repository](https://github.com/LoveApple14434/RM_radar_wireless) · 2026 · license: not stated · commit `00d852d` of 2026-12-18 · [README notes](../repos/loveapple14434-rm-radar-wireless.md)

## How it runs

1. Transmit setup: `referee_tx.py` parses `--side`, `--mode`, `--level` and `--key`, gets the radio settings from `profile_for()`, and loads the simulated state with `load_state()` (default file `sample_state.json`).
2. Frame building: in `rm_wireless/protocol.py`, `build_information_round()` packs frames 0x0A01 to 0x0A05 into 135 bytes. `build_jamming_round()` packs one 15-byte 0x0A06 key frame plus 120 random bytes.
3. Air packets: `build_info_air_bits()` and `build_jam_air_bits()` in `rm_wireless/protocol.py` turn the stream into 27-byte packets: 8-byte access code, 4-byte header, 15-byte payload, sent MSB first.
4. Modulation: `gfsk_modulate()` in `rm_wireless/modem.py` applies the Gaussian filter and integrates phase. `_phase_continuous_loop()` crops the middle of three periods so the block repeats without a phase jump.
5. Transmission: `referee_tx.py` scales the samples by `TX_INT16_SCALE` (16384), then sends them through `adi.Pluto` with a cyclic buffer until Ctrl+C or `--duration`. `--save-waveform` writes a `.npy` file instead.
6. Reception: `info_rx.py` uses `run_live()` for the PlutoSDR (1 MS/s, 262144-sample buffers, about 0.26 s) or `run_offline()` for a `.c64` or `.npy` recording given with `--iq-in`.
7. Demodulation: `decode_iq_chunk()` in `rm_wireless/modem.py` removes DC, low-pass filters (260 kHz cutoff for info), resamples to 1 MS/s if needed, and runs `fm_discriminate()`.
8. Synchronization: `decode_iq_chunk()` tries all 52 sampling phases. `extract_air_packets()` searches 8 bit alignments for the access code and header; the phase with the most packets wins. Inverted bits are tried only if none are found.
9. Frame decoding: `scan_referee_frames()` in `rm_wireless/protocol.py` scans the joined payloads for 0xA5 and checks CRC8 and CRC16. `decode_payload()` turns each frame into named fields.
10. Output: `StatePrinter` in `info_rx.py` keeps the latest frame per command ID and prints a summary at most every 0.5 s. `--verbose` prints every frame; `--json-out` appends JSON Lines.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/LoveApple14434/RM_radar_wireless/blob/00d852dac122f400c3d3214eda9215d95e95565e/README.md) | Chinese guide: radio parameters from the rule manual, install notes, example commands, demodulation steps, known limits |
| [`rm_wireless/protocol.py`](https://github.com/LoveApple14434/RM_radar_wireless/blob/00d852dac122f400c3d3214eda9215d95e95565e/rm_wireless/protocol.py) | Radio constants, access codes, jammer profiles, CRC8 and CRC16, frame build and parse, payload layouts for 0x0A01 to 0x0A06, default state |
| [`rm_wireless/modem.py`](https://github.com/LoveApple14434/RM_radar_wireless/blob/00d852dac122f400c3d3214eda9215d95e95565e/rm_wireless/modem.py) | 2-GFSK modulator, loop phase correction, channel filter, FM discriminator, packet search, `decode_iq_chunk()` and `decode_iq_stream()` |
| [`info_rx.py`](https://github.com/LoveApple14434/RM_radar_wireless/blob/00d852dac122f400c3d3214eda9215d95e95565e/info_rx.py) | Receiver program: live PlutoSDR or offline recording, console summary, JSON Lines output |
| [`referee_tx.py`](https://github.com/LoveApple14434/RM_radar_wireless/blob/00d852dac122f400c3d3214eda9215d95e95565e/referee_tx.py) | Transmitter program: emulates the information source or a level 1 to 3 jammer, or saves the waveform to a file |
| [`sample_state.json`](https://github.com/LoveApple14434/RM_radar_wireless/blob/00d852dac122f400c3d3214eda9215d95e95565e/sample_state.json) | Editable simulated state that the transmitter loads by default; its contents were not shown for this tour |
| [`tests/test_roundtrip.py`](https://github.com/LoveApple14434/RM_radar_wireless/blob/00d852dac122f400c3d3214eda9215d95e95565e/tests/test_roundtrip.py) | Offline unit tests: CRC8 variant, round size, frame round trip, clean and noisy info wave, level 1 jammer key; no radio needed |
| [`tests/loopback_selftest.py`](https://github.com/LoveApple14434/RM_radar_wireless/blob/00d852dac122f400c3d3214eda9215d95e95565e/tests/loopback_selftest.py) | PlutoSDR self test using the AD9361 digital loopback; resets `loopback` to 0 on exit |
| [`rm_wireless/__init__.py`](https://github.com/LoveApple14434/RM_radar_wireless/blob/00d852dac122f400c3d3214eda9215d95e95565e/rm_wireless/__init__.py) | Re-exports the main protocol constants and functions |
| [`requirements.txt`](https://github.com/LoveApple14434/RM_radar_wireless/blob/00d852dac122f400c3d3214eda9215d95e95565e/requirements.txt) | Python dependencies; the README says it includes `pylibiio>=0.25,<1` to match a libiio 0.x system library |

## To run it on your robot

- Radio address: `--uri` defaults to `ip:192.168.2.1` in `referee_tx.py`, `info_rx.py` and `tests/loopback_selftest.py`. The README says USB addresses such as `usb:1.8.5` also work.
- Side: `--side` names the radar base that holds the source, not the team described. `red` means 433.2 MHz and carries blue team data; `blue` means 433.92 MHz and carries red team data.
- Receive gain: `info_rx.py` defaults to manual gain at 35 dB. Tune `--rx-gain-db` or change `--gain-mode` for your antenna and distance.
- Transmit gain: `referee_tx.py` defaults to -60 dB for info and -10 dB for jamming. These are AD9361 chip settings, not antenna power in dBm, so measure and adjust `--tx-gain-db`.
- Another radio: replace the `adi.Pluto` setup in `run_live()` of `info_rx.py` and in `main()` of `referee_tx.py`. `decode_iq_chunk()` only needs a complex sample array and its sample rate.
- Recordings: pass the true rate with `--sample-rate`, because the default is 1 MS/s. The README example uses 2083333. A `.c64` file must hold raw complex64 samples.
- Rule changes: frequencies, bandwidths, sensitivities, access codes, field orders and `ROUND_BYTES` are constants in `rm_wireless/protocol.py`; the channel filter cutoffs are in `channel_filter()` in `rm_wireless/modem.py`.
- Radar station link: the only outputs are console text and `--json-out`. To feed your own program, use the `frames` returned by `decode_iq_chunk()` with `decode_payload()`.

## Worth reusing

- `rm_wireless/protocol.py`: frame builder, parser and field layouts for 0x0A01 to 0x0A06; third-party dependency is numpy only.
- `crc8_dji_reflected()`, `crc8_dji()` and `crc16_dji()` in `rm_wireless/protocol.py`: plain Python checksums with no dependencies beyond a small bit-reversal helper.
- `decode_iq_chunk()` in `rm_wireless/modem.py`: complete receive chain from complex samples to checked frames; needs numpy and `rm_wireless/protocol.py`.
- `build_info_waveform()` and `build_jam_waveform()` in `rm_wireless/modem.py`: test signals for checking any receiver without a radio; need numpy and `rm_wireless/protocol.py`.
- `_phase_continuous_loop()` in `rm_wireless/modem.py`: makes a waveform repeat cleanly in a cyclic transmit buffer; needs numpy and three identical input periods.

## Watch out

- `referee_tx.py` transmits as soon as it runs, unless `--no-transmit` or `--save-waveform` is given. The README advises an attenuator or shielded connection on the bench to avoid receiver overload and interference.
- Each live buffer is decoded separately in `info_rx.py`, so a frame split across two buffers is lost. The README also notes possible short capture gaps and relies on the 10 Hz repeats.
- The access code must match exactly, with no bit error tolerance. Payloads are joined without checking for missing packets, so one lost packet can break the frames that cross it.
- `StatePrinter` never expires old values. After a signal loss, a summary can mix new and old fields and still say `state=complete`. JSON Lines records have no timestamp.
- The jam key is only printed or logged; nothing sends it to the referee system. Key recovery needs a full valid 0x0A06 frame, with no voting or partial recovery.
- The README reports a check against an official field recording, but that recording is not in the file tree. The included jammer test covers level 1 only, not levels 2 and 3.
- README commands use the author's own `/home/harry/...` folders and virtual environment. Create a new environment and run from your own copy.
- No license is stated, so reuse terms are unknown. Part of `rm_wireless/protocol.py` (about 1900 characters, near `profile_for()` and the packet builder) was not visible for this tour.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
