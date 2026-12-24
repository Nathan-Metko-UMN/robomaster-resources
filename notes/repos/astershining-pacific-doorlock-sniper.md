# Pacific Doorlock Sniper (no ROS 2): low-bandwidth H.264 sender for Daheng cameras

<!-- source: https://github.com/asterShining/Pacific_doorlock_sniper -->
<!-- section: embedded/referee-ui -->
<!-- about: C++17 program without ROS 2 that crops and encodes Daheng USB3 camera video as H.264 and sends it at a limited rate over USB CDC to the gimbal board. -->

A C++17 program that captures Daheng USB3 camera frames, crops and x264-encodes them, and sends rate-limited H.264 over USB CDC to the gimbal board, which passes it on to the operator's PC. It is a modified version of a ROS 2 project by a team the README calls the Great Lakes joint university. No robot type is named.

[Repository](https://github.com/asterShining/Pacific_doorlock_sniper) · C · The Great Lakes (McMaster University, University of Illinois Urbana-Champaign, Purdue University, Virginia Tech) · 2026 · license: MIT · last change 2026-07-15

## What you need

- Onboard computer: Jetson or x86 industrial PC
- Ubuntu 22.04 or newer
- Daheng Galaxy USB3 Vision camera
- Gimbal board with USB CDC (README names a board from Yuelu embedded)
- Daheng Galaxy SDK, headers and .so files included in the repository
- CMake, pkg-config and a C++17 compiler
- OpenCV and yaml-cpp development packages
- GStreamer 1.0 with the good, ugly and libav plugins

## Build and run

1. Install packages with `sudo apt install`: `build-essential cmake pkg-config libopencv-dev libyaml-cpp-dev libgstreamer1.0-dev libgstreamer-plugins-base1.0-dev`
2. Also install the GStreamer plugins: `gstreamer1.0-plugins-good gstreamer1.0-plugins-ugly gstreamer1.0-libav`
3. Build: `cd standalone && mkdir build && cd build`, then `cmake ..` and `make -j$(nproc)`
4. First use, from the repository root, install the camera udev rule: `sudo cp Galaxy_camera/config/99-galaxy-u3v.rules /etc/udev/rules.d/ && sudo udevadm control --reload`
5. First use, enlarge the USB buffer: `sudo bash Galaxy_camera/SetUSBStack.sh`
6. Test without hardware: `./launch_sniper.sh --fake --display`
7. Run with camera and gimbal board: `./launch_sniper.sh`, or add `--display` for a preview window
8. Change settings in `standalone/config/sniper.yaml` or per run, for example `./launch_sniper.sh --set encoder.output_size=320 --set camera.exposure_time=20000`

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/asterShining/Pacific_doorlock_sniper/blob/main/README.md) | Changes from the original project, build steps, settings and troubleshooting (Chinese) |
| [`launch_sniper.sh`](https://github.com/asterShining/Pacific_doorlock_sniper/blob/main/launch_sniper.sh) | Start script: detects camera and gimbal board, falls back to fake mode |
| [`standalone/`](https://github.com/asterShining/Pacific_doorlock_sniper/tree/main/standalone) | The C++17 program and its CMake build |
| `standalone/config/sniper.yaml` | Camera, encoder and serial settings |
| [`Galaxy_camera/`](https://github.com/asterShining/Pacific_doorlock_sniper/tree/main/Galaxy_camera) | Bundled Daheng Galaxy SDK, udev rule and USB buffer script |
| [`NOTICE.md`](https://github.com/asterShining/Pacific_doorlock_sniper/blob/main/NOTICE.md) | Copy of the original project's README |
| [`LICENSE`](https://github.com/asterShining/Pacific_doorlock_sniper/blob/main/LICENSE) | MIT license text |

## Good to know

- Before encoding, the program crops to a region of interest, detects motion, turns the background gray and keeps color in the center. The output is a raw H.264 Annex-B stream.
- `serial.transport_mode` selects `raw_h264`, for a gimbal board that bridges custom images, or `legacy_chunk_v1`, the older 300-byte packet format with CRC16.
- A sliding window limits the send rate, with a configurable KB/s cap and maximum delay. After a serial dropout it reconnects and drops the backlog up to an Annex-B start code.
- The README gives no measured latency, bitrate, frame rate or image quality, and no match results.
- The README does not describe gimbal board firmware or a receiver program for the operator's PC, and neither is visible in the top-level file list. Plan to supply both.
- Fake mode encodes a synthetic moving target and decodes the H.264 again as a check. The launch script switches to it when it finds no hardware, so seeing that target can mean the camera or board was not detected.
- The original at github.com/wele0612/Pacific_doorlock_sniper uses ROS 2 Humble and Hikrobot cameras, and has a decoder package. Compare it first if you use that hardware.
- If `libgxiapi.so` is not found, add `Galaxy_camera/lib/x86_64` to `LD_LIBRARY_PATH`. The README gives only this x86 path, so check that ARM libraries are present before choosing a Jetson.
- MIT license. The repository was created and last changed on 2026-07-15, has 0 stars, and does not name the modifying team.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
