# SharkDataServer: RM2026 match server simulator for custom clients (Jiangnan University)

<!-- source: https://github.com/JNU-SHARK/SharkDataSever -->
<!-- section: tools/referee-sim -->
<!-- about: Node.js mock server for testing RM2026 custom clients: Protobuf messages over MQTT with a web page, plus looped H.265 video over UDP; supply your own video. -->

Node.js mock server for developing a RoboMaster 2026 custom client without match hardware. It exchanges Protobuf messages over MQTT, with a web page to edit and send them, and loops H.265 video over UDP. Made by MeroT at Jiangnan University, Xiakewan Campus. README lists v2.0.0 (2025-11-30).

[Repository](https://github.com/JNU-SHARK/SharkDataSever) · JavaScript · MeroT (Jiangnan University, Xiake Bay Campus) · 2026 · license: ISC (stated in README, no LICENSE file) · last change 2026-04-08

## What you need

- Node.js 14.0.0 or newer, with npm
- Windows, Linux or macOS computer
- Web browser for the MQTT page
- Your own video file for the UDP service (none in the file list)
- Free local ports 3333 (MQTT), 2026 (web page) and 3334 (UDP video)

## Build and run

1. Clone the repository: `git clone https://github.com/JNU-SHARK/SharkDataSever.git`, then `cd SharkDataSever`.
2. Easy way: run `runner.bat` (Windows) or `./runner.sh` (Linux/macOS). It checks Node.js, installs dependencies and shows a menu: 1 MQTT with web page, 2 UDP video, 3 random MQTT data, 4 MQTT with web page plus UDP video.
3. Manual way: run `npm install`, then `npm run mqtt-visual` for MQTT with the web page, or `npm run udp` for video. `npm start` also starts the UDP service.
4. Open `http://127.0.0.1:2026`, pick a message type, fill in the fields, then send once or turn on automatic sending at a rate in Hz.
5. Connect your client to `mqtt://127.0.0.1:3333` and subscribe to topics such as `GameStatus`. Each topic has the same name as its Protobuf message.
6. For video, create a `VideoSource/` folder, put a video file in it, and restart the UDP service. Your client should listen on `127.0.0.1:3334`.
7. If you change the message definitions or encoding fails, run `npm run proto` to regenerate `proto/messages.js` and `proto/messages.d.ts`.

## Where things are

| Path | What is there |
|---|---|
| `docs/Protocol.md` | Full MQTT protocol description: fields, enum values, rates and QoS |
| `proto/messages.proto` | Protobuf definitions, usable for generating code in your own client |
| `js/mqtt-server-visual.js` | Main MQTT server and web page; default rates are in `messageDefaultFrequencies` |
| `js/UDPserver.js` | Main UDP service that splits and loops the video |
| `js/mqtt-server.js` | MQTT server that sends random data, for load testing |
| `js/test-visual-mqtt-client.js` | MQTT test client |
| `js/README.md` | Notes on the source files |
| [`scripts/`](https://github.com/JNU-SHARK/SharkDataSever/tree/main/scripts) | Quick start scripts and MQTT and UDP test scripts, with a README |
| [`runner.bat`](https://github.com/JNU-SHARK/SharkDataSever/blob/main/runner.bat) | Windows launcher with menu |
| [`runner.sh`](https://github.com/JNU-SHARK/SharkDataSever/blob/main/runner.sh) | Linux and macOS launcher |
| [`package.json`](https://github.com/JNU-SHARK/SharkDataSever/blob/main/package.json) | Dependencies and npm commands |

## Good to know

- UDP packet: 8-byte big-endian header (uint16 frame number, uint16 slice index, uint32 total bytes in the frame), then up to 1024 bytes of HEVC data. A full packet is 1032 bytes.
- Listed client-to-server rates: `RemoteControl` 75 Hz, `CustomByteBlock` 50 Hz, most commands 1 Hz. Server-to-client: `RobotDynamicStatus` 10 Hz, `GameStatus` 5 Hz, most others 1 Hz. Messages mainly use QoS 1.
- The README shows `VideoSource/shark.h265`, but that folder is not in the repository's file list. Without a video file, the UDP service has nothing to send.
- The README says common video formats are detected and converted to HEVC, but does not say which converter is used or whether it must be installed separately.
- The web page service and the random data service both use port 3333, so they cannot run together unless you change one port.
- The README describes a message and video simulator. It does not mention simulated match rules or robot physics, or a finished custom client; you write the client.
- The README sample for receiving video reassembles frames but does not handle lost or duplicate packets or discard incomplete frames. Add this in a real client.
- The README states the ISC License, but no LICENSE file is in the file list and GitHub shows no license. Ask the authors before reusing the code.
- The README's clone link points to another account, `tearncolour/SharkDataSever`. The repository last changed on 2026-04-08, so check the protocol against DJI's current documents.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
