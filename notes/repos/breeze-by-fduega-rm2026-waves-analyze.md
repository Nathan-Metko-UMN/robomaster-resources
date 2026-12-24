# RM2026 dual-Pluto radar station radio wave decoder, Xingyun EGA (Fudan University)

<!-- source: https://github.com/Breeze-by/FDUEGA_RM2026_Waves_Analyze -->
<!-- section: vision/radar -->
<!-- about: MATLAB and Python software that decodes RM2026 radar station broadcast and jamming signals with two Pluto-compatible SDRs and forwards results to the referee system and robots. -->

Receives and decodes the RoboMaster 2026 radar station radio signals (enemy-data broadcast and level 1 and 2 jamming keys) with two Pluto-compatible SDRs, then sends results to the referee system and to the team's own robots. Built by Fudan University's Xingyun EGA team and used in matches, including the 2026 national finals.

[Repository](https://github.com/Breeze-by/FDUEGA_RM2026_Waves_Analyze) · MATLAB · EGA (Fudan University) · 2026 · license: MIT · last change 2026-08-23 · **[Code tour](../code-tours/breeze-by-fduega-rm2026-waves-analyze.md)**

## What you need

- Two SDRs with Pluto-compatible firmware, reachable by libiio and MATLAB; team used MicroPhase E310 boards, ADALM-Pluto also works
- RoboMaster referee system serial port (115200 baud by default)
- Linux computer: Ubuntu 22.04/24.04 or compatible
- Python 3.10 or later, plus packages in `requirements.txt`
- MATLAB with Communications Toolbox
- Communications Toolbox Support Package for Analog Devices ADALM-Pluto Radio
- `libiio-utils`, `iproute2`, `iputils-ping`

## Build and run

1. Install packages: `sudo apt install -y python3 python3-pip libiio-utils iproute2 iputils-ping`, then `python3 -m pip install --user -r requirements.txt`.
2. In MATLAB run `supportPackageInstaller` and install the PlutoSDR support package.
3. Connect one SDR at a time and edit `config.txt` in its firmware: broadcast board `ipaddr` 192.168.2.1, jamming board 192.168.3.1. Eject safely and power cycle. The PC needs an address in each /24 subnet.
4. Run `chmod +x start.sh run_tests.sh run_pluto_wave_web_diagnostic.sh scripts/*.sh`, then check both boards with `./scripts/check_pluto_links.sh`. On first setup also run `sudo ./scripts/apply_pluto_stability.sh`.
5. Copy `config/wave.env.example` to `config/wave.env` and set radio addresses, referee port, UDP ports and sample rates. Add your user to the `dialout` group with `sudo usermod -aG dialout "$USER"` and log in again.
6. Run `./run_tests.sh` for the Python, MATLAB and shell tests. For a simulation without hardware, run `project_setup;` in MATLAB, then `FSK_RRC_Sim('SourceName','red_broadcast','ShowPlots',false)`.
7. Check live signals with `./run_pluto_wave_web_diagnostic.sh` and open `http://127.0.0.1:8766`. It shows spectrum, waterfall, SNR, frequency offset and valid packets, and sends no match data.
8. Start match mode with `./start.sh` and watch it with `python3 monitor_status.py`. Logs are in `.runtime/logs/`. Ctrl-C stops everything and releases the SDRs.

## Where things are

| Path | What is there |
|---|---|
| `docs/decoding_algorithm.md` | Demodulation parameters, frame structure and continuous decoding |
| `docs/communication_and_usage.md` | How decoded data is used and sent to the referee system and robots |
| `docs/linux_deployment.md` | Linux deployment guide |
| [`start.sh`](https://github.com/Breeze-by/FDUEGA_RM2026_Waves_Analyze/blob/main/start.sh) | Match entry point; starts the Python service, snapshot relay and two MATLAB receivers |
| `config/wave.env.example` | Template for radio addresses, ports, sample rates and decode windows |
| [`core/`](https://github.com/Breeze-by/FDUEGA_RM2026_Waves_Analyze/tree/main/core) | GFSK source settings (frequency, bandwidth, modulation), discriminator, symbol stream decoding |
| [`protocol/`](https://github.com/Breeze-by/FDUEGA_RM2026_Waves_Analyze/tree/main/protocol) | Access code, 27-byte over-the-air packets, and parsing of commands 0x0A01 to 0x0A06 |
| [`FSK_RRC_AutoMatchUdp.m`](https://github.com/Breeze-by/FDUEGA_RM2026_Waves_Analyze/blob/main/FSK_RRC_AutoMatchUdp.m) | Match state machine, takeover between the two boards, result return |
| [`InfoWaveContinuousReceiver.m`](https://github.com/Breeze-by/FDUEGA_RM2026_Waves_Analyze/blob/main/InfoWaveContinuousReceiver.m) | Continuous broadcast capture, ring buffer and decode workers |
| [`wave_runtime/`](https://github.com/Breeze-by/FDUEGA_RM2026_Waves_Analyze/tree/main/wave_runtime) | Python referee frames and CRC, serial reconnect, match state, send scheduling |
| [`tool/`](https://github.com/Breeze-by/FDUEGA_RM2026_Waves_Analyze/tree/main/tool) | Web pages: live dual-SDR diagnostics, and general simulation, transmit and receive |
| [`tests/`](https://github.com/Breeze-by/FDUEGA_RM2026_Waves_Analyze/tree/main/tests) | Regression tests for the protocol and state machine |

## Good to know

- Signal chain: frequency offset correction, resampling, low-pass filter, GFSK demodulation, symbol sync, access code search, then CRC8 and CRC16 checks. MATLAB does the radio work; Python handles match state, UDP and referee serial.
- One SDR normally handles the broadcast and the other the jamming signal. If a receiver fails, the software hands its role over automatically.
- Broadcast defaults: 1 MHz sample rate, 0.25 s decode window every 0.10 s, 1.0 s ring buffer, 2 workers, 3.0 s freshness limit. The jamming receiver samples at 2 MHz.
- Team-reported national finals results: 2303.7 s average enemy vulnerability per round and 46.13% sentry hit rate, both listed as first in the country.
- Decoded state goes to the sentry in message 0x0233 so it can skip invincible or unattackable targets. Other outputs use 0x0305, 0x0301/0x0121, 0x02AA and 0x02AB.
- Match mode decodes only jamming levels 1 and 2. Level 0 selects no source, and a reported level of 3 or higher means the jamming stage is over. Level 3 signals are supported only for manual transmit and web page tests.
- If a broadcast signal is visible but no data is valid, check center frequency, ADC clipping, access code count, the `00 0F 00 0F` packet header, CRC results, team color, and that `game_progress` is 4.
- Each board uses one receive channel. The E310 has 2 transmit and 2 receive channels, but MIMO reception is not implemented. The README gives no computer specification, antenna details, reception range or MATLAB version.
- MIT license. The README is in Chinese. Protocol and source settings target the 2026 season, so check them against the current rules before reuse. Last changed on 2026-08-23.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
