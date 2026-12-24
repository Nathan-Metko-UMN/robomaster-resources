# Code tour: RM2026 radar station wave decoder, two Pluto SDRs (Xingyun EGA, Fudan University)

<!-- source: https://github.com/Breeze-by/FDUEGA_RM2026_Waves_Analyze -->
<!-- section: vision/radar -->
<!-- about: MATLAB and Python code that decodes the RM2026 enemy-data broadcast and level 1 and 2 jamming keys with two Pluto SDRs and sends the results over the referee link. -->

Receives the RM2026 enemy-data broadcast and the level 1 and 2 jamming waves, decodes them in MATLAB, and sends the results to the referee system and teammates from Python. Runs on a Linux PC with two Pluto-type SDRs. Looks complete: the README reports use at the 2026 finals, and tests are included.

[Repository](https://github.com/Breeze-by/FDUEGA_RM2026_Waves_Analyze) · EGA (Fudan University) · 2026 · license: MIT · commit `2674314` of 2026-08-23 · [README notes](../repos/breeze-by-fduega-rm2026-waves-analyze.md)

## How it runs

1. `start.sh` is the match entry point named in the README (its text is not shown here). `wave_service.py` calls `main` in `wave_runtime/service.py`, which binds UDP port 5007 and opens the referee serial port.
2. `wave_runtime/state.py` reads referee frames `0x0001`, `0x0201` and `0x020E`. `wave_runtime/service.py` then sends a 3-byte `StatusPacket` at 10 Hz to UDP ports 5006 (jamming side) and 5008 (broadcast side).
3. `FSK_RRC_AutoMatchUdp.m` receives the status and starts the matching reception. Defaults: broadcast on `ip:192.168.2.1`, jamming wave on `ip:192.168.3.1`. Its source selection and failover code is cut from the source shown.
4. `InfoWaveContinuousReceiver.m` samples the broadcast at 1 MHz and queues 0.25 s IQ windows every 0.10 s in `/dev/shm`. Two `FSK_RRC_InfoDecodeWorker.m` processes decode them and return results by local UDP.
5. `FSK_RRC_Recv.m` demodulates both wave types: channel low-pass, frequency discriminator, Gaussian filter (jamming waves only), zero-crossing symbol sync. In matches a jamming capture lasts 1.5 s at 2 MHz.
6. `core/decode_gfsk_symbol_stream.m` finds the 8-byte access code, cuts 27-byte OTA packets, joins their 15-byte payloads and passes them to `protocol/extract_valid_protocol_frames.m`, which keeps only valid frames.
7. `core/filter_info_wave_updates.m` drops repeated frames and late windows. `info_wave_udp_relay.py` takes 102-byte `InfoMsgBag` v3 snapshots on ports 5010 (primary) and 5012 (failover) and forwards one at 10 Hz to port 5007.
8. `wave_runtime/state.py` caches the five broadcast payloads and checks the 7-byte key packet. It ignores both unless `game_progress` is 4, and `reset_match` clears the cache when a match starts.
9. `wave_runtime/service.py` shares 28 slots per second between the key (`0x0121`), engineer data (`0x02AA`), sentry flags (`0x0233`) and teammate data (`0x02AB`). It sends enemy positions (`0x0305`) at 5 Hz.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/Breeze-by/FDUEGA_RM2026_Waves_Analyze/blob/2674314584147ea1eabca563c22c3929a3dd0000/README.md) | Data flow diagram, device roles, folder list, install steps and Pluto network setup (Chinese) |
| [`docs/`](https://github.com/Breeze-by/FDUEGA_RM2026_Waves_Analyze/tree/2674314584147ea1eabca563c22c3929a3dd0000/docs) | Decoding algorithm, message use, Linux deployment and match results (text not shown here) |
| [`core/get_gfsk_source_config.m`](https://github.com/Breeze-by/FDUEGA_RM2026_Waves_Analyze/blob/2674314584147ea1eabca563c22c3929a3dd0000/core/get_gfsk_source_config.m) | Center frequency, bandwidth and GFSK settings of all eight wave sources |
| [`protocol/get_protocol_constants.m`](https://github.com/Breeze-by/FDUEGA_RM2026_Waves_Analyze/blob/2674314584147ea1eabca563c22c3929a3dd0000/protocol/get_protocol_constants.m) | Access codes, packet lengths, CRC start values and valid command IDs |
| [`FSK_RRC_ProjectConfig.m`](https://github.com/Breeze-by/FDUEGA_RM2026_Waves_Analyze/blob/2674314584147ea1eabca563c22c3929a3dd0000/FSK_RRC_ProjectConfig.m) | Default settings for simulation, transmit and receive |
| [`FSK_RRC_Sim.m`](https://github.com/Breeze-by/FDUEGA_RM2026_Waves_Analyze/blob/2674314584147ea1eabca563c22c3929a3dd0000/FSK_RRC_Sim.m) | Simulation without hardware: noise, multipath and fading; a compact view of the whole demodulation chain |
| [`FSK_RRC_Recv.m`](https://github.com/Breeze-by/FDUEGA_RM2026_Waves_Analyze/blob/2674314584147ea1eabca563c22c3929a3dd0000/FSK_RRC_Recv.m) | One capture or recorded IQ window through the full demodulator |
| [`core/decode_gfsk_symbol_stream.m`](https://github.com/Breeze-by/FDUEGA_RM2026_Waves_Analyze/blob/2674314584147ea1eabca563c22c3929a3dd0000/core/decode_gfsk_symbol_stream.m) | Symbols to bits, OTA packets and protocol frames |
| [`InfoWaveContinuousReceiver.m`](https://github.com/Breeze-by/FDUEGA_RM2026_Waves_Analyze/blob/2674314584147ea1eabca563c22c3929a3dd0000/InfoWaveContinuousReceiver.m) | Continuous broadcast capture, ring buffer, window queue and worker processes |
| [`FSK_RRC_AutoMatchUdp.m`](https://github.com/Breeze-by/FDUEGA_RM2026_Waves_Analyze/blob/2674314584147ea1eabca563c22c3929a3dd0000/FSK_RRC_AutoMatchUdp.m) | MATLAB match state machine, board failover and result output |
| [`info_wave_udp_relay.py`](https://github.com/Breeze-by/FDUEGA_RM2026_Waves_Analyze/blob/2674314584147ea1eabca563c22c3929a3dd0000/info_wave_udp_relay.py) | `RelayEngine`: picks the primary or failover snapshot and sends it at a fixed 10 Hz |
| [`wave_runtime/state.py`](https://github.com/Breeze-by/FDUEGA_RM2026_Waves_Analyze/blob/2674314584147ea1eabca563c22c3929a3dd0000/wave_runtime/state.py) | `WaveBusinessState`: match reset, key life cycle, payload cache and message contents |
| [`wave_runtime/service.py`](https://github.com/Breeze-by/FDUEGA_RM2026_Waves_Analyze/blob/2674314584147ea1eabca563c22c3929a3dd0000/wave_runtime/service.py) | `WaveRuntimeService`: single-thread event loop and send schedule |
| [`wave_runtime/protocol.py`](https://github.com/Breeze-by/FDUEGA_RM2026_Waves_Analyze/blob/2674314584147ea1eabca563c22c3929a3dd0000/wave_runtime/protocol.py) | `StatusPacket`, `InfoSnapshot`, referee frame packing and `RefereeStreamDecoder` |
| [`tool/`](https://github.com/Breeze-by/FDUEGA_RM2026_Waves_Analyze/tree/2674314584147ea1eabca563c22c3929a3dd0000/tool) | `live_wave_debugger` (live spectrum of two Plutos, port 8766) and `web_debugger` (simulation, transmit, receive, port 8765) |
| [`tests/`](https://github.com/Breeze-by/FDUEGA_RM2026_Waves_Analyze/tree/2674314584147ea1eabca563c22c3929a3dd0000/tests) | Python unit tests and `run_matlab_tests.m`; none need hardware |

## To run it on your robot

- SDR addresses: set a different subnet in each board's `config.txt`. Defaults are `InfoRxRadioID` and `JammerRxRadioID` in `FSK_RRC_AutoMatchUdp.m`, plus `FSK_RRC_ProjectConfig.m`, `trans.m` and `utils/resolve_pluto_radio_id.m`.
- Referee serial port: set `REFEREE_PORT` and `REFEREE_BAUDRATE` (defaults `auto` and 115200), read in `wave_runtime/service.py`. A `/dev/referee` link is tried first by `wave_runtime/serial_io.py`.
- Teammate robots: their firmware must parse `0x02AA` (engineer, 4 bytes), `0x0233` (sentry, 1 byte) and `0x02AB` (robots 1, 3 and 4, 30 bytes). Layouts are in `wave_runtime/state.py`, receiver IDs in `state.py` and `protocol.py`.
- New season: check frequencies and bandwidths in `core/get_gfsk_source_config.m`, and access codes and command IDs in `protocol/get_protocol_constants.m`.
- Payload lengths (24, 12, 10, 8, 41 bytes) repeat in `protocol.py`, `FSK_RRC_DecodeInfoWindow.m`, `filter_info_wave_updates.m` and `FSK_RRC_WebDiagnosticWorker.m`; the 102-byte total in `state.py` and `info_wave_udp_relay.py`. Change all together.
- Reception: `FSK_RRC_ProjectConfig.m` sets fast AGC and 50000 samples per frame; `RxGain_dB` (20) applies only with AGC off. `INFO_CAPTURE_SAMPLE_RATE_HZ` overrides the 1 MHz broadcast rate; values below 540 kHz are ignored.
- PC setup: Linux with MATLAB, Communications Toolbox, the ADALM-Pluto support package and `libiio-utils`. `InfoWaveContinuousReceiver.m` starts its workers with the plain command `matlab`, so it must be on the PATH.

## Worth reusing

- `wave_runtime/protocol.py` with `crc.py`: referee frame packing and a stream decoder that recovers from split frames and CRC errors. Python standard library only.
- `wave_runtime/serial_io.py`: `SerialEndpoint` finds the port, skips Pluto virtual ports and reconnects. Needs `pyserial`.
- `info_wave_udp_relay.py`: `RelayEngine` does primary and failover selection without sockets, so it is easy to test. Tied to the 102-byte `InfoMsgBag` v3 format.
- `core/build_gfsk_tx_waveform.m` with the rest of `core/`, `protocol/`, `CRC/` and `math/`: makes test waveforms for all eight sources, for checking your own receiver. Needs MATLAB.
- `FSK_RRC_Recv.m` with `InputSamples`: decodes recorded IQ without an SDR. Assumes 1 MHz unless you set `CaptureSampleRateHz`. Needs the project's MATLAB folders and Communications Toolbox.
- `utils/reusable_pluto_rx.m` and `utils/apply_pluto_rx_rf_bandwidth.m`: keep a Pluto open between captures, and set and read back its bandwidth. Need the Pluto support package and `iio_attr`.

## Watch out

- Level 3 jamming waves are not used in matches. `_accept_key` in `wave_runtime/state.py` accepts keys only at levels 1 and 2; level 3 settings exist for tests with your own transmitter.
- The header comment in `FSK_RRC_AutoMatchUdp.m` says byte 0 of the key packet defaults to 0. `wave_runtime/state.py` rejects any key packet whose first byte is not 2.
- Without fresh `0x0A05` data, `build_sentry_flags` returns `0xFD`: every enemy except the engineer is marked as a valid target. The sentry gets no separate sign that the data is old.
- `0x02AA` and `0x02AB` check only the valid mask, not the fresh mask, so old cached health, ammo and coin values can still be sent. Only positions (0.25 s limit) and sentry flags (3 s limit) check age.
- `trans.m` transmits near 433 MHz until stopped, because `TxTimeSec` defaults to `inf`. It uses `ip:192.168.2.1`, the same address as the broadcast receiver. Check local radio rules before you transmit.
- Nothing is sent to the referee system unless the robot ID is 9 or 109 and `game_progress` is 4. For bench tests use `--manual-robot-id` and `--manual-game-progress`; `--no-serial` runs without the serial port.
- `tool/web_debugger/server.py` has no login and runs the program named in the request field `matlabBin`. It listens on 127.0.0.1 by default; do not open it to a network with `--host`.
- `radar_map_coordinates` in `wave_runtime/state.py` fills `0x0305` with 12 enemy coordinate values; the 12 values for your own robots are always 0. If another radar program also sends `0x0305`, merge the two.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
