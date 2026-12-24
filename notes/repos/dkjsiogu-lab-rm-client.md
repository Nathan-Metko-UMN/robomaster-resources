# rm-client: browser-based custom client for RoboMaster 2026 (team not stated)

<!-- source: https://github.com/dkjsiogu-lab/rm-client -->
<!-- section: embedded/referee-ui -->
<!-- about: Browser client for RoboMaster 2026 that shows MQTT match data and the UDP video link, using React, Node.js and FFmpeg, based on protocol V1.2.0. -->

Operator client that runs in a web browser and is meant to replace the official Unity client in the 2026 season. A Node.js backend reads match data over MQTT and the UDP video stream, then passes both to a React page. The README gives no team name and no test status.

[Repository](https://github.com/dkjsiogu-lab/rm-client) · JavaScript · 2026 · license: not stated · last change 2026-03-17 · **[Code tour](../code-tours/dkjsiogu-lab-rm-client.md)**

## What you need

- Node.js with npm (version not stated)
- FFmpeg, used to transcode HEVC to H.264
- Web browser with Media Source Extensions (MSE) for the video
- Network access to the match server at 192.168.12.1 (match mode only)
- Frontend: React 18, Zustand, Tailwind CSS, Vite
- Backend: MQTT, Protobuf v3, WebSocket

## Build and run

1. Run `npm install` in the repository root.
2. For local work without a match server, run `DEV_MODE=true npm run dev`. MQTT then connects to 127.0.0.1. This is POSIX shell syntax; in PowerShell set `$env:DEV_MODE='true'` first.
3. For a match, run `npm run dev`. It connects to 192.168.12.1 by default.
4. Open `http://localhost:5173` in the browser.
5. If needed, override the defaults with environment variables: `WS_PORT` (8080), `MQTT_HOST` (192.168.12.1), `MQTT_PORT` (3333), `UDP_PORT` (3334).

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/dkjsiogu-lab/rm-client/blob/master/README.md) | Architecture diagram, start commands and environment variables (Chinese) |
| [`package.json`](https://github.com/dkjsiogu-lab/rm-client/blob/master/package.json) | npm package file; check it for scripts and dependency versions |
| [`server/`](https://github.com/dkjsiogu-lab/rm-client/tree/master/server) | By its name, the Node.js backend; contents not listed |
| [`proto/`](https://github.com/dkjsiogu-lab/rm-client/tree/master/proto) | By its name, the Protobuf message definitions; contents not listed |
| [`src/`](https://github.com/dkjsiogu-lab/rm-client/tree/master/src) | By its name, the React frontend; contents not listed |
| [`tests/`](https://github.com/dkjsiogu-lab/rm-client/tree/master/tests) | Tests; the README does not say what they cover or how to run them |
| [`docs/`](https://github.com/dkjsiogu-lab/rm-client/tree/master/docs) | Documentation; contents not described in the README |
| [`vite.config.js`](https://github.com/dkjsiogu-lab/rm-client/blob/master/vite.config.js) | Vite configuration for the frontend |

## Good to know

- Data path: the backend subscribes to 35 downlink MQTT topics on port 3333, decodes the Protobuf v3 messages and sends them to the browser as JSON over WebSocket.
- Video path: HEVC frames arrive on UDP port 3334 with an 8-byte big-endian header. The backend reassembles them, checks completeness and drops old frames by LRU.
- FFmpeg converts the video to H.264 in fragmented MP4 for the browser. The transcoder has a backpressure queue and restarts with exponential backoff after a failure.
- Commands from the browser are checked against a whitelist before they go upstream.
- Built on RoboMaster 2026 communication protocol V1.2.0. Compare it with the protocol version in force at your event before use.
- The README gives no video latency, CPU load or match results. Transcoding adds work and delay, so measure both on your operator computer.
- The README does not explain FFmpeg installation, a production build, or whether the mock mode supplies test video.
- No license is stated, so reuse terms are unclear. Ask the author before you copy code.
- Created 2026-02-23, last changed 2026-03-17, 0 stars.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
