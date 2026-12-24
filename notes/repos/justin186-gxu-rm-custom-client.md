# gxu_rm_custom_client: C++/Qt6 operator client, Guangxi University, RoboMaster 2026

<!-- source: https://github.com/Justin186/gxu_rm_custom_client -->
<!-- section: embedded/referee-ui -->
<!-- about: Ubuntu operator client in C++ and Qt6 for RoboMaster 2026 that decodes H.265 video over UDP, draws an overlay, and exchanges match data and controls over MQTT with Protobuf. -->

A desktop client for robot operators in the RoboMaster 2026 season, attributed to Guangxi University. It decodes the H.265 video link received over UDP, draws a custom tactical overlay on it, and exchanges match data and control commands over MQTT with Protobuf. The README does not state how complete or tested it is.

[Repository](https://github.com/Justin186/gxu_rm_custom_client) · C++ · ROBOTZ (Guangxi University) · 2026 · license: not stated · last change 2026-05-21

## What you need

- Ubuntu PC (release not stated)
- Qt6: `qt6-base-dev`, `qt6-tools-dev`, `qt6-tools-dev-tools`
- FFmpeg: `libavcodec-dev`, `libavutil-dev`, `libswscale-dev`
- Mosquitto: `libmosquitto-dev`, `mosquitto`
- Protobuf: `protobuf-compiler`, `libprotobuf-dev`
- Build tools: `cmake`, `g++`, `make`
- Network access to an MQTT broker, default `192.168.12.1:3333`
- H.265 video stream arriving on UDP port 3334

## Build and run

1. Install Qt6: `sudo apt update`, then `sudo apt install -y qt6-base-dev qt6-tools-dev qt6-tools-dev-tools`
2. Install FFmpeg libraries: `sudo apt install -y libavcodec-dev libavutil-dev libswscale-dev`
3. Install MQTT and Protobuf: `sudo apt install -y libmosquitto-dev mosquitto protobuf-compiler libprotobuf-dev`
4. Install build tools: `sudo apt install -y cmake g++ make`
5. Go to the folder that holds the CMake project. The README does not name it; no `CMakeLists.txt` is listed at the top level, so look in `src/` first.
6. Build: `mkdir -p build && cd build`, then `cmake ..` and `make -j16`
7. Make sure the MQTT broker at `192.168.12.1:3333` is reachable and video is being sent to UDP port 3334.
8. Start from the build folder: `./RmCustomClient`

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Justin186/gxu_rm_custom_client/blob/main/README.md) | Features, Ubuntu packages, build commands, video packet header and MQTT notes (Chinese) |
| [`src/`](https://github.com/Justin186/gxu_rm_custom_client/tree/main/src) | The only folder at the top level; presumably holds the client source code |
| [`protocol.md`](https://github.com/Justin186/gxu_rm_custom_client/blob/main/protocol.md) | By its name, protocol notes; contents not reviewed |
| [`official_client.md`](https://github.com/Justin186/gxu_rm_custom_client/blob/main/official_client.md) | By its name, notes on the official client; contents not reviewed |
| [`requirements.txt`](https://github.com/Justin186/gxu_rm_custom_client/blob/main/requirements.txt) | Dependency list by its name; the README does not explain it |

## Good to know

- Each UDP video packet starts with an 8-byte header: bytes 0-1 frame number, bytes 2-3 fragment index, bytes 4-7 total bytes in the frame. Raw H.265 data starts at byte 8. The README does not give the byte order.
- UI drawing, MQTT, UDP reception and FFmpeg decoding run in separate `QThread` threads so that video work does not freeze the interface.
- The interface is custom drawn, with a floating crosshair, status gauges and a clickable minimap.
- Protobuf messages are carried directly as the binary MQTT payload. Messages named in the README include `GameStatus`, `KeyboardMouseControl` and `MapClickInfoNotify`.
- `KeyboardMouseControl` is sent at a rate tied to the refresh rate of the operator's input device, so check the upstream message rate with your own hardware.
- The README says the broker is provided by the robot-side router or a tool such as SharkDataSever (spelled that way). It does not explain how to change the address or set up an offline test.
- No latency, frame rate or packet loss results are given, and no match use is reported.
- Only Ubuntu setup is documented. There are no Windows or macOS instructions.
- No license is stated, so reuse terms are unclear; ask the author before copying code. The last listed change is 2026-05-21.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
