# Radar_2027: Python radar station software moving to the RoboMaster 2027 protocol

<!-- source: https://github.com/YJsnz/Radar_2027 -->
<!-- section: vision/radar -->
<!-- about: Python and ROS2 radar station for RoboMaster 2027 with vision, software-radio receive, referee serial and dashboard; tested in software, not yet with a live referee system. -->

Radar station software for the 2027 University Championship: camera detection and tracking, software-radio receive, fusion, referee serial and a web dashboard. Published by YJsnz, team not named. Protocol code is mostly migrated and tested in software, but no live referee test is recorded.

[Repository](https://github.com/YJsnz/Radar_2027) · Python · 2027 · license: MIT · last change 2026-12-20

## What you need

- Linux (the repository relies on symbolic links and shell scripts)
- ROS2 with `colcon` (distribution not stated in the text read)
- MindVision MV-SUA133GC-T camera, SDK 2.1.0.37 tested; Hikvision and USB inputs kept for compatibility
- Two USB Pluto software radios, RX1 for the information wave and RX2 for the jamming wave; RTL-SDR also supported for receive
- NVIDIA GPU; timings were taken on an RTX 4060 Laptop
- TensorRT 11.1 used for the candidate FP16 armor plate engine
- Python with Qt and OpenCV; VTK for the 3D landmark tool
- Optional: CV-CUDA for GPU image preprocessing
- Referee system serial link

## Build and run

1. Clone with Git on Linux with `core.symlinks=true`, and deploy the whole project folder, because old entry points are relative symbolic links.
2. Separately copy your machine's `tool/data/`, `vision/calibration-2027/` and verified device settings; the README says these are migrated by hand.
3. Build the ROS package: `colcon build --packages-select rm_radio_ros --symlink-install`.
4. Check `vision/map_runtime.yaml` (2027 map, mask and calibration paths) and `vision/intrinsic_runtime.yaml` (camera intrinsics).
5. Calibrate your own camera intrinsics, then the red and blue map points, with the tools under `tool/calibration/`.
6. Debug offline first: `bash start_match.sh --dry-run`. Use `--help` to list options.
7. Start for a match: `bash start_match.sh`.
8. Transmit experiments are separate: `bash start_tx.sh`. Check the bench conditions first.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/YJsnz/Radar_2027/blob/main/README.md) | Main task list with acceptance criteria, test results and dated progress notes |
| `docs/2027-adaptation/00-overview.md` | Entry to the 2026 to 2027 rule, protocol and code analysis |
| `docs/2027-adaptation/protocol2027_compliance_audit.md` | Check of the code against the official 2027 protocol, with open problems |
| [`vision/`](https://github.com/YJsnz/Radar_2027/tree/main/vision) | Qt interface, camera, detection, localization, tracking, models and recording |
| [`radio/`](https://github.com/YJsnz/Radar_2027/tree/main/radio) | Match receive, ROS2 nodes, fusion, referee serial and dashboard |
| `radio/src/rm_radio_ros/test` | Tests for the ROS radio package |
| [`tool/`](https://github.com/YJsnz/Radar_2027/tree/main/tool) | Calibration, map processing, PnP, model export and armor hit simulator |
| `tool/calibration/intrinsics/INTRINSIC_CALIBRATION.md` | Camera intrinsic calibration guide |
| `docs/2027-adaptation/radio_dual_pluto_setup.md` | Two-Pluto setup and first reception measurements |
| [`experiments/`](https://github.com/YJsnz/Radar_2027/tree/main/experiments) | Vision timing records, radio bench scripts and projection comparisons |
| [`archive/`](https://github.com/YJsnz/Radar_2027/tree/main/archive) | 2026 manuals, maps, calibration and old logs |
| [`start_match.sh`](https://github.com/YJsnz/Radar_2027/blob/main/start_match.sh) | Match launcher, with a dry-run mode |

## Good to know

- Protocol work covers the 13-byte 0x0121 radar command, 8-byte 0x020E, 47-byte 0x0A05 and 48-byte 0x0305 map data. Valid robot slots are 1, 3, 4 and 7; slots 2 and 6 are reserved and sent as zero.
- Tests are software only: a full run of 486 passed on the RX1 port branch `codex/rx1-rm2027-identical`. An earlier note also lists 13 failures in old serial tests that existed before that change.
- First Pluto bench test received 0x0A01 to 0x0A05. At 32 dB: 352 frames in 30.012 s with many CRC failures. At 60 dB: 466 frames in 10.014 s with no new CRC failures. Dual reception is not accepted yet.
- Adaptive armor fortification has center selection, replay and a dashboard view, but no real hit events: the V1.0.0 protocol does not define the message for the attacking side. Automatic requests are off by default.
- Localization defaults to two flat map layers chosen by a mask. In a synthetic CAD test, 95th percentile error was 264 to 270 map pixels, against 4.7 for 3D mesh ray casting. The launcher also offers a 3D PnP mode, not yet validated on the 2027 field.
- No real 2027 camera-to-field calibration exists yet. The intrinsic candidate (1280x1024, 27 images, 0.4754 px RMS) has not been checked independently. Another team must redo both calibrations.
- The detection models have not been retrained for 2027 robots, and there is no labeled 2027 test set. Detection is two-stage YOLOv5: vehicle first, then armor plate.
- The camera ran at 91.21 FPS over 10.01 s at 11 ms exposure. With the optional fused CUDA preprocessing, one single-robot test rose from 38.54 to 44.95 FPS, without drawing, ROS or recording.
- MIT license. The top folder includes the V1.0.0 rule manual and protocol PDFs. The README text read was cut near the end and gave no full dependency install steps, so check the `vision/` and `radio/` READMEs.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
