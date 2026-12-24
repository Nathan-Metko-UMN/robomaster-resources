# Code tour: rm-client: RoboMaster 2026 custom client in the browser (React + Node.js), team not known

<!-- source: https://github.com/dkjsiogu-lab/rm-client -->
<!-- section: embedded/referee-ui -->
<!-- about: Browser-based RoboMaster 2026 custom client: a Node.js backend bridges match-server MQTT data and HEVC video to a React page and sends operator commands back. -->

A web replacement for the official Unity client. A Node.js backend bridges match-server MQTT and UDP video to a React page over WebSocket. All backend code was readable, and two unit test files cover parts of it. The UI components, `src/App.jsx` and `package.json` were not visible for this tour.

[Repository](https://github.com/dkjsiogu-lab/rm-client) · 2026 · license: not stated · commit `6c42c99` of 2026-03-18 · [README notes](../repos/dkjsiogu-lab-rm-client.md)

## How it runs

1. `server/index.js`: environment variables are read at load. `main()` then calls `loadProto()`, starts the WebSocket server, registers callbacks, and starts the MQTT client, UDP receiver and FFmpeg transcoder in that order.
2. `server/proto-handler.js`: `loadProto()` parses `proto/messages.proto` and maps each topic name to the message type of the same name: 11 in `UPLINK_TOPICS`, 24 in `DOWNLINK_TOPICS`.
3. `server/mqtt-client.js`: `createMqttClient()` connects to `192.168.12.1:3333` by default, subscribes to the 24 downlink topics at QoS 1, and passes each payload through `decode()` to get snake_case objects.
4. `server/udp-receiver.js`: `ingestPacket()` reads an 8-byte big-endian header (frame ID u16, slice ID u16, total bytes u32) on port 3334. `tryAssembleFrame()` joins the slices once the byte count matches.
5. `server/video-transcoder.js`: `writeFrame()` pipes HEVC frames into FFmpeg, which outputs fragmented MP4 (H.264 baseline, 1500 kbit/s). If FFmpeg is busy or down, up to 240 frames or 32 MiB are queued, then the oldest are dropped.
6. `server/ws-server.js`: `broadcastData()` sends JSON `{type:'data', topic, data}`. `broadcastVideo()` sends binary packets starting with byte `0x01`. New clients first get the MP4 init segment saved by `server/mp4-init-segment-cache.js`.
7. `src/hooks/useWebSocket.js`: connects to port 8080, passes binary video to the `onVideoData` callback and JSON to the store. It reconnects with a delay that doubles from 1 s to 30 s.
8. `src/stores/gameStore.js`: `handleMessage()` writes each topic that has a handler into Zustand state. It smooths radar positions (`RADAR_EMA_ALPHA` 0.3), keeps the last 100 events, and shows a 3 s toast for `SentryCtrlResult`.
9. Commands go back from `sendCommand()` in `src/hooks/useWebSocket.js` to `validateCommandPayload()` in `server/ws-server.js`, then `publishCommand()` in `server/mqtt-client.js`, which encodes and publishes at QoS 1.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/dkjsiogu-lab/rm-client/blob/6c42c999bbe3a5a70383182945b6fdc0312d2f93/README.md) | Architecture diagram, start commands and the five main environment variables (Chinese) |
| [`proto/messages.proto`](https://github.com/dkjsiogu-lab/rm-client/blob/6c42c999bbe3a5a70383182945b6fdc0312d2f93/proto/messages.proto) | All 35 messages of protocol V1.2.0 (20260209). Chinese comments give send rates and the meaning of most numeric codes |
| [`server/index.js`](https://github.com/dkjsiogu-lab/rm-client/blob/6c42c999bbe3a5a70383182945b6fdc0312d2f93/server/index.js) | Backend entry point: configuration, wiring, shutdown, and status broadcast (every 2000 ms and on every module status event, including each video frame) |
| [`server/proto-handler.js`](https://github.com/dkjsiogu-lab/rm-client/blob/6c42c999bbe3a5a70383182945b6fdc0312d2f93/server/proto-handler.js) | Topic lists, Protobuf `encode()` and `decode()`, key conversion between snake_case and camelCase |
| [`server/mqtt-client.js`](https://github.com/dkjsiogu-lab/rm-client/blob/6c42c999bbe3a5a70383182945b6fdc0312d2f93/server/mqtt-client.js) | MQTT connection, subscriptions, reconnect every 3000 ms, `publishCommand()` |
| [`server/udp-receiver.js`](https://github.com/dkjsiogu-lab/rm-client/blob/6c42c999bbe3a5a70383182945b6fdc0312d2f93/server/udp-receiver.js) | UDP video slice reassembly, source IP filter, frame timeout and eviction limits |
| [`server/video-transcoder.js`](https://github.com/dkjsiogu-lab/rm-client/blob/6c42c999bbe3a5a70383182945b6fdc0312d2f93/server/video-transcoder.js) | FFmpeg process, encoder arguments, input queue, restart with increasing delay |
| [`server/ws-server.js`](https://github.com/dkjsiogu-lab/rm-client/blob/6c42c999bbe3a5a70383182945b6fdc0312d2f93/server/ws-server.js) | WebSocket server, uplink topic whitelist, JSON and video broadcast |
| [`server/mp4-init-segment-cache.js`](https://github.com/dkjsiogu-lab/rm-client/blob/6c42c999bbe3a5a70383182945b6fdc0312d2f93/server/mp4-init-segment-cache.js) | Saves the MP4 bytes before the first `moof` box so late clients can start decoding |
| [`src/hooks/useWebSocket.js`](https://github.com/dkjsiogu-lab/rm-client/blob/6c42c999bbe3a5a70383182945b6fdc0312d2f93/src/hooks/useWebSocket.js) | Browser side of the WebSocket link and `sendCommand()` |
| [`src/stores/gameStore.js`](https://github.com/dkjsiogu-lab/rm-client/blob/6c42c999bbe3a5a70383182945b6fdc0312d2f93/src/stores/gameStore.js) | Zustand store: game, robot, radar station, sentry and dart state, plus toasts |
| [`src/App.jsx`](https://github.com/dkjsiogu-lab/rm-client/blob/6c42c999bbe3a5a70383182945b6fdc0312d2f93/src/App.jsx) | React root component (content not visible for this tour) |
| [`src/components/`](https://github.com/dkjsiogu-lab/rm-client/tree/6c42c999bbe3a5a70383182945b6fdc0312d2f93/src/components) | Nine UI components, including `VideoPlayer.jsx`, `MiniMap.jsx`, `ControlPanel.jsx` and `RobotPanel.jsx` (content not visible) |
| [`tests/server/`](https://github.com/dkjsiogu-lab/rm-client/tree/6c42c999bbe3a5a70383182945b6fdc0312d2f93/tests/server) | Node test-runner tests for the init segment cache and the Protobuf encode/decode |
| [`docs/`](https://github.com/dkjsiogu-lab/rm-client/tree/6c42c999bbe3a5a70383182945b6fdc0312d2f93/docs) | One Chinese Markdown file, a functional requirements checklist (content not visible) |
| [`vite.config.js`](https://github.com/dkjsiogu-lab/rm-client/blob/6c42c999bbe3a5a70383182945b6fdc0312d2f93/vite.config.js) | Dev server on port 5173 and a `/ws` proxy to port 8080, which `useWebSocket.js` does not use |

## To run it on your robot

- Server address: set `MQTT_HOST` and `MQTT_PORT`. The video source filter is separate: change `allowedSource: '192.168.12.1'` in `server/index.js`, which overrides `UDP_ALLOWED_SOURCE`. Packets from other IPs are dropped.
- MQTT client ID: fixed in `server/index.js` as `rm_custom_client`, or `rm_custom_client_dev` in dev mode. The `CLIENT_ID` variable is overridden there. Check which ID your match server expects.
- WebSocket port: `WS_PORT` changes only the backend. Also edit `WS_URL` in `src/hooks/useWebSocket.js`, which has port 8080 written in. That hook does not use the `/ws` proxy in `vite.config.js`.
- Protocol update: edit `proto/messages.proto`, the topic lists in `server/proto-handler.js`, and the handlers and default state in `src/stores/gameStore.js`. Topic and message names must be identical.
- Video quality and delay: edit the FFmpeg `args` in `server/video-transcoder.js`: bitrate 1500k, max 2000k, level 3.1, keyframe every 30 frames, 100 ms fragments. No scaling filter, so output keeps the input resolution.
- Robot custom data: `CustomByteBlock` (robot to client) reaches the browser as a base64 string. `CustomControl` (client to robot) is raw bytes, 30 max, not checked in code. Add your packing and a store handler for `CustomByteBlock`.
- Buffer limits: set by environment variables such as `UDP_FRAME_TIMEOUT_MS` (2000), `UDP_MAX_BUFFERED_FRAMES` (64) and `FFMPEG_MAX_QUEUE_FRAMES` (240). The README does not list them.
- UI language: toast text and sentry command names in `src/stores/gameStore.js` are Chinese (`SENTRY_CMD_NAMES`). So are the backend logs and the WebSocket error messages.

## Worth reusing

- `proto/messages.proto`: a full V1.2.0 message definition for a client in any language. Check it against the official protocol first.
- `server/udp-receiver.js`: video frame reassembly with timeouts and size limits. Uses only Node's `dgram`.
- `server/proto-handler.js`: topic-based encode and decode. Needs `protobufjs` and `proto/messages.proto`.
- `server/mp4-init-segment-cache.js`: small init segment cache for live fragmented MP4. No dependencies, and it has tests.
- `server/video-transcoder.js`: low-latency HEVC to H.264 pipe with queue and restart. Needs `@ffmpeg-installer/ffmpeg`.
- `server/mqtt-client.js`: MQTT bridge with status reports and clean shutdown. Needs `mqtt` and `server/proto-handler.js`.

## Watch out

- No mock server is in the file tree. `DEV_MODE=true` only points MQTT at 127.0.0.1, changes the client ID and turns off the UDP source filter. You must supply your own MQTT broker and HEVC sender.
- The WebSocket server has no login or origin check and sets no bind address. Any device that can reach port 8080 can send commands such as `DartCommand` or `CommonCommand`.
- `proto/messages.proto` lists command rates (1 Hz, 10 Hz max, 75 Hz), but neither the backend nor `sendCommand()` limits them. `sendCommand()` also drops commands silently while disconnected.
- The README says 35 downlink topics. The code subscribes to 24; the other 11 are uplink. `RobotPathPlanInfo` and `CustomByteBlock` reach the browser, but `gameStore.js` has no handler and drops them.
- `useWebSocket.js` ignores `type: 'error'` replies, so the operator gets no message from it when a command is rejected or MQTT is down.
- In `useWebSocket.js`, cleanup closes the socket but leaves `onclose` active, which schedules a reconnect. If `onVideoData` is not a stable callback, this can create extra connections.
- Video can break: `safeSend()` skips MP4 chunks when a client has over 2 MiB waiting, late clients may start in the middle of a fragment, and the saved init segment is not reset when FFmpeg restarts. Test these before a match.
- No license is stated, so ask the author before reusing code. Also, any uncaught exception or unhandled rejection shuts down the whole backend, and no auto-restart is visible.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
