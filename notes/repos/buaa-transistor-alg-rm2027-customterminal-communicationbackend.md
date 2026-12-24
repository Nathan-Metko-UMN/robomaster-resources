# RM2027 custom client protocol backend (C++), Transistor, Beihang University, season 2027

<!-- source: https://github.com/BUAA-Transistor-alg/RM2027-CustomTerminal-CommunicationBackend -->
<!-- section: embedded/referee-ui -->
<!-- about: C++17 server and client for all 32 RM2027 custom client commands (protocol V1.0.0), with built-in MQTT broker, HEVC video link, C and Python APIs and PyQt5 panels. -->

C++17 server and client for the RoboMaster 2027 custom client protocol V1.0.0, by Beihang University's Transistor team. It covers all 32 commands (9 uplink, 23 downlink), includes its own MQTT broker for bench testing, and sends and receives the HEVC video link. C, Python and PyQt5 front ends are included.

[Repository](https://github.com/BUAA-Transistor-alg/RM2027-CustomTerminal-CommunicationBackend) · C++ · Transistor (Beihang University) · 2027 · license: MIT · last change 2026-11-23 · **[Code tour](../code-tours/buaa-transistor-alg-rm2027-customterminal-communicationbackend.md)**

## What you need

- Debian or Ubuntu Linux (install steps use `apt`; Ubuntu 22.04 is mentioned)
- g++ 11 or newer with C++17
- CMake 3.16 or newer, plus make
- protobuf 3.15 or newer (project uses 3.21.12; the 3.12.4 in Ubuntu 22.04 is too old)
- Paho MQTT C++ 1.2.0 (client only)
- FFmpeg development libraries: libavcodec, libavformat, libavutil, libswscale
- Python 3, PyQt5 5.15+ and numpy (only for control panels and Python video)
- For the real referee system: broker at 192.168.12.1:3333, custom client IP 192.168.12.2, video on UDP 3334

## Build and run

1. Install the `apt` packages: `build-essential cmake pkg-config libpaho-mqtt-dev libpaho-mqttpp-dev libavcodec-dev libavformat-dev libavutil-dev libswscale-dev python3-pyqt5 python3-numpy`.
2. Clone the repository and run `bash third_party/fetch_protobuf.sh` once. It downloads, checks and builds protobuf locally without sudo. Skip it if the system has 3.15 or newer.
3. Run `bash build.sh` (or `bash build.sh -j4`). Programs and `librm2027c.so` land in `build/`. Delete an old `build/` made with Ninja first.
4. Start the server panel, which stands in for the referee system: `python3 python/run_server.py --host 127.0.0.1 --port 3333`.
5. Start the client panel: `python3 python/run_client.py --host 127.0.0.1 --port 3333 --client-id 3`. The client ID is the robot ID; blue robots are the red number plus 100.
6. Without a GUI: `./build/rm_server --host 127.0.0.1 --port 3333 --scenario tests/scenarios/all_down.json` and `./build/rm_client --host 127.0.0.1 --port 3333 --client-id 3 --subscribe all`.
7. To use it in your own CMake project, call `add_subdirectory` on the repository and link `rm2027_api_client`, `rm2027_api_server` or `rm2027_video`.
8. Run `bash tests/run_all.sh` for the full set of 11 checks.

## Where things are

| Path | What is there |
|---|---|
| `examples/api_demo.cpp` | Smallest example of the C++ API |
| `include/rm2027/api/` | Public C++ headers: messages, client, server, radar wire format, validation |
| `include/rm2027/capi/rm2027_c.h` | C interface; command contents pass as JSON strings |
| `python/rm2027c.py` | Python wrapper (ctypes); messages are dicts, video frames are numpy arrays |
| `python/gui/` | PyQt5 server and client panels |
| [`proto/`](https://github.com/BUAA-Transistor-alg/RM2027-CustomTerminal-CommunicationBackend/tree/main/proto) | Protobuf definitions of the 32 commands |
| [`src/`](https://github.com/BUAA-Transistor-alg/RM2027-CustomTerminal-CommunicationBackend/tree/main/src) | Implementation and command line programs |
| `assets/param_sets_2026.h265` | 94-byte captured HEVC parameter sets for joining a video stream late |
| [`tests/`](https://github.com/BUAA-Transistor-alg/RM2027-CustomTerminal-CommunicationBackend/tree/main/tests) | Test scripts and JSON scenarios; start with `run_all.sh` |
| `docs/PORTING.md` | How it was ported from the RM2026 SDK, name mapping, regenerating protocol data |
| `docs/README-full.md` | Archived older README with implementation details and issue notes |
| `third_party/fetch_protobuf.sh` | Downloads and builds protobuf 3.21.12 |

## Good to know

- Supports only RM2027 protocol V1.0.0 (dated 2026-10-29). It is not compatible with the RM2026 protocol; a file in `docs/` lists the differences from RM2026 V2.0.0.
- The official `RadarInfoToClient` definition is ambiguous. Default is `nested` (80 bytes for 8 targets); `flat` is 42 bytes. They cannot parse each other, so match what the real server sends. Switch both ends with `--radar-wire-format flat` or the API.
- The video stream sends its VPS/SPS/PPS parameter sets only once, at stream start. A receiver opened later cannot decode, so start it with `start_with_param_sets()`. Capture new sets if resolution or encoder settings change.
- Video is HEVC, 1920x1080 at 60 fps over UDP without retransmission. Packets are at most 1400 bytes with an 8-byte big-endian header. The sender can simulate lost, duplicated and reordered packets.
- Messages are checked before sending and rejected with a reason, for example `CustomControl` data over 60 bytes or `CustomByteBlock` data over 300 bytes. Received messages are not checked.
- The client reconnects by itself with a 1 s to 5 s backoff and subscribes again. Callbacks run on C++ worker threads, so Qt code must pass data to the main thread through signals.
- The README reports interoperability tests with other teams' code against the 2026 protocol. It does not mention a test on a real 2027 referee system.
- The project's own code is MIT. Dependencies keep their own terms: PyQt5 is GPL-3.0 or commercial, which matters if you distribute the panels, and FFmpeg is LGPL or GPL depending on the build.
- The README is in Chinese, and most linked docs have Chinese titles. Only Debian/Ubuntu install steps are given; Windows and macOS are not covered.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
