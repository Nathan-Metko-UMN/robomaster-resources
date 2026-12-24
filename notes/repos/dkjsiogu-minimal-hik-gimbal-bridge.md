# minimal_hik_gimbal_bridge: Hikrobot camera video over the 0x0310 link, season 2026

<!-- source: https://github.com/dkjsiogu/minimal_hik_gimbal_bridge -->
<!-- section: embedded/referee-ui -->
<!-- about: C++17 program without ROS that streams Hikrobot camera video as H264 in 0x0310 frames over 921600 baud serial to the RoboMaster 2026 video link transmitter. -->

C++17 onboard program, independent of ROS, that sends Hikrobot camera video as H264 fragments in official 0x0310 frames to the video link transmitter for the RoboMaster 2026 custom client. Team and robot type are not stated. It covers the sending side plus a Python lab emulator.

[Repository](https://github.com/dkjsiogu/minimal_hik_gimbal_bridge) · C++ · 2026 · license: not stated · last change 2026-06-03

## What you need

- Hikrobot USB camera
- Video link transmitter wired through a USB-TTL adapter, default `/dev/ttyUSB0`, 921600 8N1
- Onboard computer with Ubuntu Linux (version not stated), amd64 or arm64
- CMake 3.16+ and a C++17 compiler
- OpenCV (core, imgproc, highgui)
- System `ffmpeg` (H264 encoding uses libx264)
- Hikrobot MVS runtime with the USB transport layer (e.g. `libMvUsb3vTL.so`), expected in `/opt/MVS/lib/64`
- Hikrobot SDK headers and libraries, included in `third_party/hikrobot`

## Build and run

1. Install packages: `sudo apt install -y build-essential cmake pkg-config libopencv-dev ffmpeg`
2. Install Hikrobot MVS. If it is not in `/opt/MVS/lib/64`, set `SYSTEM_MVS_RUNTIME_PATH` to its library folder before running.
3. Build: `cmake -S . -B build`, then `cmake --build build -j`. For an SDK stored elsewhere, add `-DHIKROBOT_SDK_DIR=/your/hikrobot` to the first command.
4. Plug in only the target camera, run `./scripts/run-bridge.sh --list-cameras`, and copy the serial number to `camera.serial_number` in `config/bridge.yaml`.
5. Set exposure, gain, rotation matrix and crop center in `config/bridge.yaml`, or tune with `--preview`: drag the ROI box and press `S` to save.
6. Start: `./scripts/run-bridge.sh`. Use `--video-serial <path>` if the adapter is not `/dev/ttyUSB0`.
7. Check in order: `frame_seq` rises with the camera attached, `sent` rises with the serial port attached, then the client receives `CustomByteBlock` and decodes the H264.
8. Optional start at boot: `./scripts/install-autostart.sh` (`--skip-build` if already built). Log: `logs/bridge-autostart.log`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/dkjsiogu/minimal_hik_gimbal_bridge/blob/main/README.md) | Setup, options, packet format and troubleshooting, in Chinese |
| `config/bridge.yaml` | Camera serial number, exposure, gain, rotation matrix, crop center |
| `src/main.cpp` | Program entry point |
| `bridge/protocol.hpp` | Protocol header; start here for the frame and fragment format |
| `bridge/hik_camera.cpp` | Hikrobot camera code |
| `bridge/frame_preprocessor.cpp` | Image preprocessing before encoding |
| `bridge/h264_encoder.cpp` | H264 encoding |
| `bridge/serial_port.cpp` | Serial port to the video link transmitter |
| `bridge/options.cpp` | Program options |
| [`scripts/`](https://github.com/dkjsiogu/minimal_hik_gimbal_bridge/tree/main/scripts) | `run-bridge.sh` and `install-autostart.sh` |
| `tools/player_end_emulator.py` | Lab only: turns serial 0x0310 frames into MQTT `CustomByteBlock` messages |
| [`third_party/`](https://github.com/dkjsiogu/minimal_hik_gimbal_bridge/tree/main/third_party) | Bundled Hikrobot SDK (amd64, arm64) and a serial folder |

## Good to know

- The link carries one 300-byte data block every 20 ms (50 Hz): a 3-byte header and 297 bytes of H264. This caps video at about 116 kbit/s, the default bitrate.
- Default video is 300 x 300 pixels at 30 fps, GOP 10. The short GOP speeds recovery after packet loss, since nothing is retransmitted.
- By default everything outside a center circle of 112 px radius is blacked out to save bitrate. Change it with `--center-clear-radius`. If you suspect a preprocessing fault, test with `--no-static-simplify`.
- Encoder slices are kept close to one packet payload so that a lost packet damages fewer H264 units.
- The README advises against 115200 baud because its bandwidth is usually not enough at 50 Hz. It cites 333-byte packets without explaining that size.
- Camera and serial port each retry every 200 ms after a disconnect. With no serial number set, the program opens the first Hikrobot camera it finds.
- The program prints FPS, send count and backlog every second. A brief backlog rise is normal if it falls again and the receiver still decodes.
- The README describes no finished player client. A receiver must take the 300 bytes, parse the 3-byte header and feed the H264 to a decoder. It also gives no measured latency, packet loss or match results.
- No license is stated. The repository also includes the Hikrobot SDK and PDFs of the 2026 rules manual (V1.4.2) and communication protocol (V1.3.0).

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
