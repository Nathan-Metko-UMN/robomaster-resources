# DartVision: onboard guided-dart vision on LicheeRV Nano, HIT Weihai HERO, 2026

<!-- source: https://github.com/Ruakker/dart_vision_26 -->
<!-- section: vision/dart-drone-vision -->
<!-- about: C vision program for a guided dart on a LicheeRV Nano: detects the guide light at 83 FPS and sends angles and distance by serial; includes weights and match settings, no training code. -->

C program that runs inside a guided dart, finds the green guide light, and sends yaw, pitch, angular rates and distance to the embedded controller over serial. Written by team HERO (Harbin Institute of Technology, Weihai) and used at their 2026 regional. Flight control and training code are not included.

[Repository](https://github.com/Ruakker/dart_vision_26) · C · HERO (Harbin Institute of Technology, Weihai) · 2026 · license: MIT (some third-party files differ) · last change 2026-11-04

## What you need

- Sipeed LicheeRV-Nano-B (SG2002, 1 GHz RISC-V C906, 1 TOPS INT8 NPU)
- GC4653 MIPI CSI camera with 4 mm M12 lens
- TF card for system image, recordings and logs
- Any embedded controller with UART at 115200 8N1
- Third-party board image from scpcom/LicheeSG-Nano-Build (team used an early 2026 version)
- Linux x86_64 PC for cross-compiling and calibration
- riscv64-unknown-linux-musl-gcc 10.2.0 (Xuantie-900 Toolchain V2.6.1)
- CMake 3.15 or newer (tested 4.4.5) and Ninja 1.13.2
- Python 3.10+ with opencv-python and numpy, for calibration

## Build and run

1. Unpack the musl toolchain linked in the README and set `export COMPILER=/opt/riscv64-linux-musl/bin`.
2. Download the SDK (about 560 MB) from the repository's Release, then run `./scripts/fetch_sdk.sh --tarball <file>` and `./scripts/fetch_sdk.sh --check`.
3. Build with `cmake -S . -B build -G Ninja` and `cmake --build build`. The output is `build/bin/dart_vision`, about 124 KB.
4. Flash the third-party image to the TF card, then copy `assets/files/boot/` to the boot partition and `assets/files/root/` to `/root/`. Put the built program at `/root/dart_vision`.
5. In `/mnt/data/sensor_cfg.ini` on the board, set `name` to `GCORE_GC4653_MIPI_720P_60FPS_10BIT`.
6. Free `/dev/ttyS0`: set `consoledev=null` in `/boot/uEnv.txt` and comment out the matching `getty` line in `/etc/inittab`.
7. Connect by USB-C, SSH in as root (password root), and run `MAIX_SENSOR_FPS=80 /root/dart_vision /root/model/ydd_home3_320_320_cv181x_int8_sym.cvimodel`.
8. Check the live picture with `ffplay rtsp://<board IP>/h264`. For start at power-on, install the `S99dart_vision` script given in `assets/files/Instruction.md`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Ruakker/dart_vision_26/blob/dart_body/README.md) | Setup, configuration keys, serial protocol, thread and data flow with line references (Chinese) |
| `src/main.c` | Startup, camera pipeline setup, thread creation, shutdown |
| `src/tdl.c` | Inference thread: YOLO11n, shape and color checks, angle and distance, tracking |
| `src/kalman.c` | Kalman filter and the confirmed/lost state machine |
| `src/uart.c` | Serial send and receive threads, feedback callback |
| `src/venc.c` | Overlay drawing, H.264 encoding, RTSP stream |
| `src/record_writer.c` | Buffered video recording to the TF card |
| `include/dart_vision/visual_data.h` | Serial packet structures; edit together with the embedded controller code |
| `assets/files/` | Files for the board: match `config.json`, model weights, boot files, `Instruction.md` |
| `scripts/cam_calib/` | Camera calibration: board-side streamer and PC-side solver |
| `scripts/fetch_sdk.sh` | Imports and checks the platform SDK |
| [`THIRD_PARTY_NOTICES.md`](https://github.com/Ruakker/dart_vision_26/blob/dart_body/THIRD_PARTY_NOTICES.md) | Third-party code and licenses |

## Good to know

- Pipeline: YOLO11n runs on the NPU at a very low threshold (0.01 in matches), then the CPU checks aspect ratio and green color in YUV, and a Kalman tracker picks the most continuous target.
- Team-measured: 83 FPS at 320x320 (sensor limit), about 10 ms inference, about 13 ms from frame to serial output. More than 6 candidate boxes can cut it to about 60 FPS. Stable range 15 m, maximum 20 m.
- Match record per the README: 8 guided darts fired at the 2026 regional, 3 hits. The team reports first in the North regional and fourth nationally for total hits on the randomly moving base target.
- The team tested both single methods on this board: full-image classical vision ran below 20 FPS, and the network alone either lost range or gave too many false detections.
- The camera is mounted rotated 90 degrees clockwise for more vertical view. After changing lens or resolution, recalibrate with `scripts/cam_calib/` and replace `/root/config/camera_info.json`; wrong values bias the angles. Distortion is stored but not corrected.
- Code defaults differ from the match `config.json` (exposure 500 vs 1000 us, process noise 0.05 vs 50). Misspelled keys are ignored silently. The README says to retune for each season and venue.
- Serial frames start with 0xAA and carry a CRC8 on the header. The board sends a 21-byte detection packet every frame, even with no target. The 16-byte return packet holds four floats you define.
- No training code or dataset. The README outlines the method: over ten thousand images, salt-and-pepper noise and motion blur added, trained in Ultralytics, then converted with the vendor toolchain.
- MIT license, with third-party parts listed separately. The authors say code and docs were mostly AI-assisted and may have defects. A loose TF card drops recorded frames.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
