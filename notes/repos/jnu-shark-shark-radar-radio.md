# SHARK Radar Radio: radar station radio receiver, Jiangnan University SHARK, 2026

<!-- source: https://github.com/JNU-SHARK/shark-radar-radio -->
<!-- section: vision/radar -->
<!-- about: ROS 2 and GNU Radio receiver that decodes enemy base broadcasts for the 2026 radar station, fuses them with vision and reports to the referee system. -->

Decodes the enemy base's radio broadcasts (robot positions, HP, ammo, economy, buffs, jamming key), merges them with vision radar positions and reports to the referee system. Has a web dashboard, match recorder and lab transmitter. Built by SHARK (Jiangnan University, Xiake Bay Campus) for RM2026.

[Repository](https://github.com/JNU-SHARK/shark-radar-radio) · Python · SHARK (Jiangnan University, Xiake Bay Campus) · 2026 · license: MIT · last change 2026-08-13

## What you need

- ANTSDR E310 (AD9361) with two receive channels; other AD9361 boards work, Ethernet and separate power advised
- Six-element Yagi antenna, vertical polarization, for the information broadcast (RX1)
- Fiberglass omnidirectional antenna for the jamming broadcast (RX2)
- USB serial adapter to the referee system (example udev rule uses ID 1a86:7523)
- Ubuntu 22.04 LTS, ROS 2 Humble, Python 3.10
- GNU Radio 3.10.7 with gr-iio, libiio, libad9361
- colcon, zstd, flock, Chrome or Chromium
- Lab only: two ADALM-Pluto SDRs as transmitters
- Optional: external disk with at least 15 GB free for raw IQ recordings

## Build and run

1. Install ROS 2 Humble, then `sudo apt install -y gnuradio gr-iio libiio-utils libiio-dev libad9361-dev python3-colcon-common-extensions zstd flock`.
2. Check GNU Radio with `python3 apps/common/check_gnuradio_runtime.py`.
3. Build: `source /opt/ros/humble/setup.bash`, `colcon build --symlink-install`, `source install/setup.bash`.
4. Give the PC a static address on the SDR subnet and test it, for example `iio_info -u ip:192.168.9.110`. Set the SDR URIs in `apps/match_rx/config.yaml`.
5. Add a udev rule that names the referee serial port `shark-referee`, using the vendor and product ID of your own adapter.
6. Run the self-check `./apps/match_rx/doctor.sh`, then try the software without hardware: `./apps/match_rx/start.sh --dry-run`.
7. Start match reception with `./apps/match_rx/start.sh`; the dashboard opens at `http://127.0.0.1:8765`.
8. For lab transmission run `./apps/lab_tx/start.sh` (`http://127.0.0.1:8780`) and tick the RF safety confirmation. For a test with no SDR: `ros2 run rm_radio_ros rm_virtual_link_test`.

## Where things are

| Path | What is there |
|---|---|
| `apps/match_rx/` | Match receiver: `config.yaml`, `start.sh`, `doctor.sh` and the web dashboard |
| `apps/lab_tx/` | Lab transmitter console and scripts for IQ replay, gain sweep, demodulator comparison and TX mute |
| `src/rm_radio_ros/rm_radio_ros/core/rm_protocol.py` | Frame sync, CRC16 and parsing of commands 0x0A01 to 0x0A06 |
| `src/rm_radio_ros/rm_radio_ros/core/rx_autotune.py` | Search over frequency offset, low-pass and samples per symbol |
| `src/rm_radio_ros/rm_radio_ros/core/radio_config.py` | Center frequencies by team color and jamming level |
| `src/rm_radio_ros/rm_radio_ros/core/radar_integration.py` | Fusion of radio and vision positions |
| `src/rm_radio_ros/rm_radio_ros/core/double_vulnerability.py` | Rules for triggering double vulnerability |
| `src/rm_radio_ros/rm_radio_ros/nodes/` | ROS nodes: flowgraph wrapper, referee serial, fusion, recorder, password, IQ replay |
| `src/rm_radio_ros/flowgraphs/` | GNU Radio flowgraphs for GFSK reception and the jamming source |
| `src/rm_radio_ros/test/` | 19 pytest files, most of which need no hardware, plus a ROS smoke test |
| [`docs/`](https://github.com/JNU-SHARK/shark-radar-radio/tree/master/docs) | Preview images of the double vulnerability trigger zones |

## Good to know

- Signal: GFSK at 1 MS/s, 47 samples per symbol, BT 0.35, received at 2 MS/s. Information broadcast: 433.200 MHz (red), 433.920 MHz (blue). Jamming: 432.200 to 432.800 MHz (red), 434.320 to 434.920 MHz (blue), by level.
- RX1 uses fixed 32 dB gain and a 260 kHz low-pass. AGC is avoided because the nearby jamming signal makes gain and decoding drift; the launcher reads the gain back to confirm it. RX2 uses `fast_attack`.
- The authors say wrong antenna polarization can cost over 10 dB. They aim the Yagi by turning it while watching the valid frame count on the dashboard.
- They advise against USB 2.0-only SDR boards in matches: they cite dropped samples, disconnects and reports from other schools of burned Pluto boards.
- Radio is the main source for enemy positions, with vision as fallback; own-robot positions come only from vision. Radio data older than 1.0 s is not sent. This repository is the `radio/` submodule of `JNU-SHARK/shark-radar-system` but also works alone.
- The match app cannot transmit. Lab transmission needs a confirmation each session, and the README asks users to follow local radio regulations and not bypass the safety steps.
- To reuse it, change SDR addresses, serial port ID and recording paths, and check the trigger-zone mask and the custom 0x0234 message sent to your own robots. Protocol and frequencies follow the RM2026 rules.
- The README gives no measured range or decoding success rate, and says its dashboard screenshots use simulated data. Protocol, demodulation, RF and fusion documents are still unchecked to-do items.
- MIT license. The repository also holds PDFs of the RM2026 rules manual V2.0.1 and communication protocol V2.0.0; file names are in Chinese.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
