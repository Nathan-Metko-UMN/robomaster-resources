# Code tour: RM2027 custom client backend: MQTT and HEVC video link (Transistor, Beihang, 2027)

<!-- source: https://github.com/BUAA-Transistor-alg/RM2027-CustomTerminal-CommunicationBackend -->
<!-- section: embedded/referee-ui -->
<!-- about: C++17 client, test server with MQTT broker, and HEVC video link code for the RoboMaster 2027 custom client protocol V1.0.0, with C and Python APIs and PyQt5 panels. -->

C++17 client, test server with built-in MQTT broker, and HEVC-over-UDP video code for the RoboMaster 2027 custom client protocol V1.0.0 (32 commands). It runs on a Linux PC, with C and Python APIs and PyQt5 panels. It looks complete, with 11 test groups per the README. It is not compatible with the RM2026 protocol.

[Repository](https://github.com/BUAA-Transistor-alg/RM2027-CustomTerminal-CommunicationBackend) · Transistor (Beihang University) · 2027 · license: MIT · commit `4675761` of 2026-11-24 · [README notes](../repos/buaa-transistor-alg-rm2027-customterminal-communicationbackend.md)

## How it runs

1. Start: `src/client/main.cpp` (`rm_client`) or `python/run_client.py` builds a client with host, port 3333 and a client ID equal to the robot ID. On the field the server is 192.168.12.1 and the custom client is 192.168.12.2.
2. Connect: `Client::start()` in `src/api/client.cpp` returns at once. `connectLoop()` connects through Paho, subscribes to 23 downlink topics at QoS 1 and reconnects after a disconnect. Failed attempts are retried after 1 s, rising to 5 s.
3. Receive: `message_arrived()` in `src/api/client.cpp` looks up the topic with `findMessage()`. `fromWire()` in `src/api/registry.cpp` decodes the protobuf into a plain struct, which goes to the `on<T>` or `onAny` callback.
4. Send: `Client::send()` in `src/api/client.cpp` checks the connection, runs `validateMessage()` from `src/api/validate.cpp`, encodes the struct and publishes at QoS 1. By default it does not wait for the PUBACK.
5. Bench server: `Server` in `src/api/server.cpp` wraps `MqttBroker` in `src/broker/mqtt_broker.cpp`. `src/server/main.cpp` (`rm_server`) can publish a JSON scenario to stand in for the referee system server.
6. Video send: `src/video/main_tx.cpp` draws a test pattern and calls `VideoSender::sendFrame()`. `src/video/hevc_encoder.cpp` scales and encodes BGR to HEVC with x265, then the data goes out in UDP packets of up to 1400 bytes on port 3334.
7. Video receive: `handlePacket()` in `src/video/video_receiver.cpp` reads the 8-byte big-endian header, groups fragments by frame number and queues each complete frame for the decode thread.
8. Decode: `src/video/video_decoder.cpp` runs FFmpeg in low-delay mode and outputs BGR24. `getLatestFrame()` in `src/video/video_receiver.cpp` returns only the newest frame, plus its frame number and keyframe flag.
9. Streams without VPS/SPS/PPS: call `VideoReceiver::startWithParamSets()` instead of `start()`. It loads `assets/param_sets_2026.h265` by default. The `rm_video_rx` tool only calls `start()`.
10. GUI: `src/capi/rm2027_c.cpp` passes commands as JSON strings to `python/rm2027c.py`. `python/gui/bridge.py` moves callbacks to the Qt thread, and `python/gui/main_window.py` shows received data and sends on a 10 ms timer.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/BUAA-Transistor-alg/RM2027-CustomTerminal-CommunicationBackend/blob/46757616c60aba1ec4e448c82b2dbed395767df2/README.md) | Protocol summary, dependencies, build steps, and C++ and C examples. In Chinese. |
| [`proto/rm2027_client_up.proto`](https://github.com/BUAA-Transistor-alg/RM2027-CustomTerminal-CommunicationBackend/blob/46757616c60aba1ec4e448c82b2dbed395767df2/proto/rm2027_client_up.proto) | The 9 uplink commands (custom client to server), such as `KeyboardMouseControl`, `CustomControl` and `DartCommand`. |
| [`proto/rm2027_client_down.proto`](https://github.com/BUAA-Transistor-alg/RM2027-CustomTerminal-CommunicationBackend/blob/46757616c60aba1ec4e448c82b2dbed395767df2/proto/rm2027_client_down.proto) | The 23 downlink messages, such as `GameStatus`, `RobotDynamicStatus` and `RadarInfoToClient`. |
| [`include/rm2027/api/client.h`](https://github.com/BUAA-Transistor-alg/RM2027-CustomTerminal-CommunicationBackend/blob/46757616c60aba1ec4e448c82b2dbed395767df2/include/rm2027/api/client.h) | Public client class: connection options, `send()`, `on<T>()`, `onAny()`. |
| [`include/rm2027/api/server.h`](https://github.com/BUAA-Transistor-alg/RM2027-CustomTerminal-CommunicationBackend/blob/46757616c60aba1ec4e448c82b2dbed395767df2/include/rm2027/api/server.h) | Public server class for bench tests, with client ID callbacks and subscriber counts. |
| [`examples/api_demo.cpp`](https://github.com/BUAA-Transistor-alg/RM2027-CustomTerminal-CommunicationBackend/blob/46757616c60aba1ec4e448c82b2dbed395767df2/examples/api_demo.cpp) | Minimal C++ API example, built as `rm_api_demo`. |
| [`src/api/client.cpp`](https://github.com/BUAA-Transistor-alg/RM2027-CustomTerminal-CommunicationBackend/blob/46757616c60aba1ec4e448c82b2dbed395767df2/src/api/client.cpp) | Paho wrapper: connection thread, resubscription, dispatch, send path. |
| [`src/api/registry.cpp`](https://github.com/BUAA-Transistor-alg/RM2027-CustomTerminal-CommunicationBackend/blob/46757616c60aba1ec4e448c82b2dbed395767df2/src/api/registry.cpp) | Command lookup, binary and JSON conversion, and the choice of radar wire format. |
| [`src/api/messages.cpp`](https://github.com/BUAA-Transistor-alg/RM2027-CustomTerminal-CommunicationBackend/blob/46757616c60aba1ec4e448c82b2dbed395767df2/src/api/messages.cpp) | Table of all 32 commands with encode and decode functions. Generated by `tools/gen_api.py`, so do not edit by hand. |
| [`src/api/validate.cpp`](https://github.com/BUAA-Transistor-alg/RM2027-CustomTerminal-CommunicationBackend/blob/46757616c60aba1ec4e448c82b2dbed395767df2/src/api/validate.cpp) | Length and value checks run before every send. |
| [`src/broker/mqtt_broker.cpp`](https://github.com/BUAA-Transistor-alg/RM2027-CustomTerminal-CommunicationBackend/blob/46757616c60aba1ec4e448c82b2dbed395767df2/src/broker/mqtt_broker.cpp) | Small MQTT 3.1.1 broker on POSIX sockets: sessions, topic matching, retained messages. |
| [`src/video/`](https://github.com/BUAA-Transistor-alg/RM2027-CustomTerminal-CommunicationBackend/tree/46757616c60aba1ec4e448c82b2dbed395767df2/src/video) | HEVC encoder, UDP header, sender, receiver, decoder, and the tools `main_tx.cpp` and `main_rx.cpp`. |
| [`src/capi/rm2027_c.cpp`](https://github.com/BUAA-Transistor-alg/RM2027-CustomTerminal-CommunicationBackend/blob/46757616c60aba1ec4e448c82b2dbed395767df2/src/capi/rm2027_c.cpp) | C interface behind `librm2027c.so`, used by Python through ctypes. |
| [`python/gui/`](https://github.com/BUAA-Transistor-alg/RM2027-CustomTerminal-CommunicationBackend/tree/46757616c60aba1ec4e448c82b2dbed395767df2/python/gui) | PyQt5 panels: one send panel per command, a receive table with log, and a video page. |
| [`tests/`](https://github.com/BUAA-Transistor-alg/RM2027-CustomTerminal-CommunicationBackend/tree/46757616c60aba1ec4e448c82b2dbed395767df2/tests) | `run_all.sh`, JSON scenarios with every command, a raw radar packet probe and a Node.js cross-check. |
| [`docs/`](https://github.com/BUAA-Transistor-alg/RM2027-CustomTerminal-CommunicationBackend/tree/46757616c60aba1ec4e448c82b2dbed395767df2/docs) | Field table and frequency JSON files, `PORTING.md`, and Chinese notes on byte order, version changes, video framing and interoperability. |

## To run it on your robot

- Network: set `Client::Options::host` (default 127.0.0.1) to 192.168.12.1 for the field, or pass `--host` to `rm_client`. The port default 3333 already matches the protocol.
- Robot ID: set `clientId` (default "1", the hero). Red is 1 hero, 3/4/5 infantry, 6 drone, 7 sentry. Blue is red plus 100. IDs 2 and 102 are reserved. `python/run_client.py` defaults to 3.
- Radar format: choose nested or flat with `setRadarWireFormat()` or `--radar-wire-format`. Both ends must match. Nested is the default. Flat follows the literal text of the official PDF, section 2.2.19.
- Video source: `rm_video_tx` sends only a synthetic pattern. To send real images, call `VideoSender::sendFrame()` with BGR24 data, or use the video page of the server panel, which takes a video file.
- Video settings: `rm_video_tx` defaults to 1920x1080, 60 fps, 8000 kbps, keyframe interval 60 and port 3334. Change them with its flags or in `VideoSenderOptions`.
- Build: needs g++ 11, CMake 3.16, Paho MQTT C++ 1.2.0 and FFmpeg. Protobuf must be 3.15 or newer, so the 3.12.4 in Ubuntu 22.04 fails. Run `third_party/fetch_protobuf.sh` (installs 3.21.12), then `build.sh`.
- Operating system: `src/broker/mqtt_broker.cpp` and `src/video/video_receiver.cpp` use POSIX headers, and `src/common/log.cpp` calls `localtime_r`. A Windows build needs changes there and probably in `src/video/video_sender.cpp`.
- New protocol version: update `proto/` (`rm2027_radar_flat.proto` names `tools/gen_v2_proto.py` as its generator), regenerate `src/api/messages.cpp` with `tools/gen_api.py`, and review the hand-written limits in `src/api/validate.cpp`.

## Worth reusing

- `proto/*.proto`: the 32 commands as protobuf files, usable from any language. They need protobuf 3.15 or newer for proto3 `optional`.
- `librm2027c.so` with `python/rm2027c.py`: send and receive commands as Python dicts and video frames as numpy arrays, without writing C++.
- `src/broker/mqtt_broker.cpp`: small MQTT broker for bench tests. It needs only POSIX sockets, threads and the project log module.
- `src/video/video_receiver.cpp` and `video_decoder.cpp`: UDP frame reassembly and low-delay FFmpeg decoding with packet statistics.
- `rm_video_tx` fault flags `--drop-every`, `--dup-every`, `--shuffle` and `--corrupt-total`: stress test for any receiver of the same UDP format.
- `tests/radar_wire_probe.py`: raw MQTT and protobuf parser using only the Python standard library, useful for checking radar packets.

## Watch out

- `client.h` and `server.h` say `onAny` also fires after a specific callback. The code calls it only when no specific callback is set for that command.
- `rm_client --subscribe GameStatus` prints no records for that topic: `src/client/main.cpp` binds an empty callback, which blocks the `onAny` printer. The default `all` works.
- `rm_server` without `--scenario` exits after about 16 s, because the 8000 ms `--linger` wait runs twice. Use `--linger 0` to keep it running.
- `rm_client --publish-scenario` repeats the file until stopped, one command every 100 ms by default. Check the file for commands such as `DartCommand` before connecting to a real server.
- `Client::send()` drops the command and returns false while disconnected. Nothing is queued for later, so check the return value.
- In the GUI, a field that cannot be parsed is sent as 0 or an empty string without a warning (`MessagePanel.data()` in `python/gui/message_panel.py`).
- `validateMessage()` covers only 7 command types, mostly lengths. Other commands go out unchecked. `MapClickCmd.robot_id` must be exactly 7 bytes, so the empty GUI default is rejected.
- `tests/node/crosscheck.js` loads `mqtt` and `protobufjs` from a sibling folder `SharkDataSever/node_modules` that is outside this repository.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
