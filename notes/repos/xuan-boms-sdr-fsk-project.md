# SDR_FSK_Project: SDR receiver for the RoboMaster 2026 radar information wave

<!-- source: https://github.com/Xuan-BOMS/SDR_FSK_Project -->
<!-- section: vision/radar -->
<!-- about: Python SDR receiver that demodulates the RoboMaster 2026 radar information wave and decodes opponent positions, HP, ammo, buffs and jamming key. -->

Python program for the radar station that receives the 2026 radar information wave with a software-defined radio, demodulates FSK from the broadcast and jammer sources at once, and prints decoded opponent data to the console. The author's team is not named, and no test results are given.

[Repository](https://github.com/Xuan-BOMS/SDR_FSK_Project) · Python · 2026 · license: not stated · last change 2026-02-01

## What you need

- SDR receiver supported by SoapySDR; the README names SDRPlay, HackRF and RTL-SDR
- SoapySDR plus the driver module for your SDR hardware
- Python 3.8 or newer
- Python libraries `numpy` and `scipy` (see `requirements.txt`)

## Build and run

1. Install SoapySDR and the driver for your SDR hardware. The README gives no install commands for these.
2. Install the Python libraries listed in `requirements.txt`.
3. In `config.json`, under `game_settings`, set `my_team` to your own color and `target_jammer_level` to the jamming level to receive (0 to 3).
4. In `config.json`, under `device`, set the SDR driver name, for example `sdrplay` or `rtlsdr`.
5. Run `python main.py --config config.json`. It calculates the frequencies, connects to the SDR and prints decoded packets to the console.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Xuan-BOMS/SDR_FSK_Project/blob/main/README.md) | Architecture, frequency plan, packet list and usage, in Chinese |
| [`config.json`](https://github.com/Xuan-BOMS/SDR_FSK_Project/blob/main/config.json) | Team color, jamming level and SDR device settings |
| [`main.py`](https://github.com/Xuan-BOMS/SDR_FSK_Project/blob/main/main.py) | Entry point that connects the modules |
| [`sdr_driver.py`](https://github.com/Xuan-BOMS/SDR_FSK_Project/blob/main/sdr_driver.py) | SDR hardware wrapper: sample rate, gain, center frequency and raw IQ stream |
| [`dsp_processor.py`](https://github.com/Xuan-BOMS/SDR_FSK_Project/blob/main/dsp_processor.py) | Frequency shift, filtering and FSK demodulation for both channels |
| [`packet_decoder.py`](https://github.com/Xuan-BOMS/SDR_FSK_Project/blob/main/packet_decoder.py) | Frame header search, CRC8 and CRC16 checks, and parsing by command ID |
| [`utils.py`](https://github.com/Xuan-BOMS/SDR_FSK_Project/blob/main/utils.py) | Logging and other shared helpers |
| [`requirements.txt`](https://github.com/Xuan-BOMS/SDR_FSK_Project/blob/main/requirements.txt) | Python library list |
| [`record/`](https://github.com/Xuan-BOMS/SDR_FSK_Project/tree/main/record) | Folder not explained in the README |
| [`FONT_FIX.md`](https://github.com/Xuan-BOMS/SDR_FSK_Project/blob/main/FONT_FIX.md) | Separate note not mentioned in the README; the name suggests a font problem |

## Good to know

- The SDR is tuned midway between the broadcast and jammer frequencies, then each signal is shifted to baseband in software. The SDR bandwidth must therefore cover both signals.
- It listens to the opposing side: a red team receives the blue frequencies and a blue team the red ones. A wrong `my_team` value selects the wrong frequency table.
- Radio packets 0x0A01 to 0x0A03 carry opponent robot positions (X, Y), HP and remaining projectile allowance.
- Packets 0x0A04 to 0x0A06 carry opponent coins and buff zone occupation, per-robot buffs with sentry posture, and the 6-byte ASCII jamming key.
- The decoder also lists referee system serial packets 0x0001, 0x0003, 0x020B and 0x020E. The README does not explain how to connect a serial port.
- Packet formats follow the RoboMaster 2026 protocol V1.1.0. Check IDs and field layouts against the current protocol before use.
- The README gives no sample rate, gain, frequency values, reception range, error rate or match results. Check `config.json` for the settings and test with your own hardware.
- The only output described is console text. The README documents no output to a radar station map, ROS or the referee system.
- No license is stated. The repository has 0 stars, and its dates span only 2026-01-30 to 2026-02-01.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
