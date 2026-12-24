# Code tour: ZHUXI Client Lab: RoboMaster operator and radar desktop client (ZHUXI, 2026)

<!-- source: https://github.com/RM-ZHUXI/ZHUXI-Client-lab -->
<!-- section: embedded/referee-ui -->
<!-- about: Desktop client for RoboMaster operators and radar stations: 2026 MQTT match data, keyboard and mouse control, H.265 video link and an XML-configured HUD, in Rust and Vue 3. -->

Desktop client (Tauri 2, Rust, Vue 3) that shows match data from MQTT, sends keyboard and mouse input, and displays the UDP video link under a HUD. The README lists Windows x64 as the verified setup. The 2026 links work in local tests; telemetry is mock data and some commands are TODO.

[Repository](https://github.com/RM-ZHUXI/ZHUXI-Client-lab) · zhuxi (Xiangtan University) · 2026 · license: GPL-3.0 · commit `c123f80` of 2026-10-25 · [README notes](../repos/rm-zhuxi-zhuxi-client-lab.md)

## How it runs

1. Start: `src-tauri/src/main.rs` calls `run()` in `src-tauri/src/lib.rs`, which sets up logging, registers all commands and opens a fullscreen window. The window shows on the `frontend-ready` event or after 2 s.
2. Frontend: `src/main.ts` copies console output into `src/store/log.ts`, loads `src/api-shim.ts` (which sets `window.api`), mounts Vue with Pinia, then emits `frontend-ready`.
3. Defaults: `src/protocol/season2026.ts` holds the broker `mqtt://192.168.12.1:3333`, 26 topics and UDP bind `0.0.0.0:3334`. `src/components/Dashboard/constants.ts` passes them to the dashboard.
4. MQTT in: `mqtt_connect` in `src-tauri/src/mqtt_client.rs` subscribes on each connect and emits `mqtt-message-batch` every 16 ms or at 64 messages.
5. Decode: `createMqttMessageQueue` in `src/api-shim.ts` feeds `src/mqtt/mqttDecoder.worker.ts`. `src/mqtt/mqttPayloadDecoder.ts` looks up the Protobuf type by topic name and falls back to JSON.
6. State: decoded messages go to the Pinia stores in `src/store/modules/`, then to the HUD components (store code not reviewed). `resources/MessageMQTTConfig.yaml` defines which value changes raise pop-ups.
7. Control out: per the README, input passes `ControlIntent` and `SafetyPolicy` (`src/domain/control/`, not reviewed) at 75 Hz and is zeroed on focus loss. `encodeKeyboardMouseControlPayload` in `src/api-shim.ts` encodes it for `mqtt_publish`.
8. Video in: `src-tauri/src/udp_bridge.rs` (not reviewed) receives fragments with an 8-byte big-endian header. `udp_bridge/assembly.rs` rebuilds each frame and `udp_bridge/codec_detect.rs` labels it JPEG, H.264 or H.265.
9. Video out: JPEG frames pass through. H.265 is decoded by `video_decoder/native.rs` (libde265, CPU) or `video_decoder/gpu.rs` (external FFmpeg). `udp_bridge/mjpeg.rs` then serves MJPEG at `http://127.0.0.1:<random port>/udp.mjpg`.
10. Optional AI: `scripts/detection_pipe_server.py`, started by hand, runs armor plate and car detection. `src-tauri/src/shm_bridge.rs` (not reviewed) handles the client side of the named pipe or Unix socket.

## Read in this order

| File | What is there |
|---|---|
| [`docs/recovery-baseline.md`](https://github.com/RM-ZHUXI/ZHUXI-Client-lab/blob/c123f805f189c56d28a46deb6344c69c184577ac/docs/recovery-baseline.md) | Current status and test limits; the README names it as the authority over older audit reports (content not reviewed) |
| [`src/protocol/season2026.ts`](https://github.com/RM-ZHUXI/ZHUXI-Client-lab/blob/c123f805f189c56d28a46deb6344c69c184577ac/src/protocol/season2026.ts) | Broker address, UDP port, the 26 topics and the map from message name to internal type; its interface is in `SeasonProtocolProfile.ts` |
| [`UDP-MQTT Server/proto/messages.proto`](https://github.com/RM-ZHUXI/ZHUXI-Client-lab/blob/c123f805f189c56d28a46deb6344c69c184577ac/UDP-MQTT%20Server/proto/messages.proto) | Frozen 2026 Protobuf source; `src/generated/mqtt-proto.json` is generated from it |
| [`src/utils/mqtt_protocol.ts`](https://github.com/RM-ZHUXI/ZHUXI-Client-lab/blob/c123f805f189c56d28a46deb6344c69c184577ac/src/utils/mqtt_protocol.ts) | TypeScript types and enums for the 2026 messages, `parseTopicType`, `convertProtobufData` and deprecated older types |
| [`src-tauri/src/lib.rs`](https://github.com/RM-ZHUXI/ZHUXI-Client-lab/blob/c123f805f189c56d28a46deb6344c69c184577ac/src-tauri/src/lib.rs) | Rust entry point: window creation, shared state and the full list of commands the frontend can call |
| [`src/api-shim.ts`](https://github.com/RM-ZHUXI/ZHUXI-Client-lab/blob/c123f805f189c56d28a46deb6344c69c184577ac/src/api-shim.ts) | `window.api`: wraps Rust commands and events, encodes outgoing MQTT, queues incoming MQTT; also shows which calls are empty stubs |
| [`src-tauri/src/mqtt_client.rs`](https://github.com/RM-ZHUXI/ZHUXI-Client-lab/blob/c123f805f189c56d28a46deb6344c69c184577ac/src-tauri/src/mqtt_client.rs) | MQTT connection, reconnect backoff, batching, publish, subscribe and counters; `mqtt_client/local_broker.rs` is only a stub |
| [`src/mqtt/`](https://github.com/RM-ZHUXI/ZHUXI-Client-lab/tree/c123f805f189c56d28a46deb6344c69c184577ac/src/mqtt) | Web Worker and Protobuf decoder for incoming messages |
| [`src-tauri/src/udp_bridge/`](https://github.com/RM-ZHUXI/ZHUXI-Client-lab/tree/c123f805f189c56d28a46deb6344c69c184577ac/src-tauri/src/udp_bridge) | Frame assembly, codec detection, MJPEG server and lock-free statistics for the video link |
| [`src-tauri/src/video_decoder/`](https://github.com/RM-ZHUXI/ZHUXI-Client-lab/tree/c123f805f189c56d28a46deb6344c69c184577ac/src-tauri/src/video_decoder) | `native.rs` is the libde265 CPU decoder; `gpu.rs` runs FFmpeg as a child process with hardware decoding |
| [`src-tauri/src/config.rs`](https://github.com/RM-ZHUXI/ZHUXI-Client-lab/blob/c123f805f189c56d28a46deb6344c69c184577ac/src-tauri/src/config.rs) | Finds the `resources` folder; reads and writes settings, dashboard layouts, HUD templates and graphics |
| [`src/domain/`](https://github.com/RM-ZHUXI/ZHUXI-Client-lab/tree/c123f805f189c56d28a46deb6344c69c184577ac/src/domain) | Season boundaries for control, field and robot identity, with tests; only `robot/RobotIdentity.ts` was reviewed |
| [`src/components/Dashboard/`](https://github.com/RM-ZHUXI/ZHUXI-Client-lab/tree/c123f805f189c56d28a46deb6344c69c184577ac/src/components/Dashboard) | Dashboard parts, plus `constants.ts` (defaults and presets) and `types.ts` |
| [`resources/`](https://github.com/RM-ZHUXI/ZHUXI-Client-lab/tree/c123f805f189c56d28a46deb6344c69c184577ac/resources) | Robot IDs, pop-up rules, HUD panel XML, dashboard layouts, map, vehicle physics and custom data formats |
| [`scripts/`](https://github.com/RM-ZHUXI/ZHUXI-Client-lab/tree/c123f805f189c56d28a46deb6344c69c184577ac/scripts) | Protocol generation and checks, MQTT and video acceptance tests, FFmpeg build, packaging, AI pipe server |
| [`src-tauri/build.rs`](https://github.com/RM-ZHUXI/ZHUXI-Client-lab/blob/c123f805f189c56d28a46deb6344c69c184577ac/src-tauri/build.rs) | Compiles the bundled libde265 C++ code; links static FFmpeg only with the `internal-ffmpeg` feature |

## To run it on your robot

- Network: change `brokerUrl`, `port` and the UDP `bindHost` and `port` in `src/protocol/season2026.ts`, or set them in the client (MQTT settings reset on restart). `src/protocol/__tests__/season2026.spec.ts` pins the current values.
- Robot IDs: `resources/RobotConfig.yaml` maps robot names to IDs, red 1 to 99 and blue 101 to 199. The keys are Chinese display names linked to `RoboSelect.yaml`, so translate both files together.
- Client ID: `DEFAULT_MQTT_CONFIG.clientId` in `src/components/Dashboard/constants.ts` is empty. If no ID is passed, `mqtt_client.rs` uses `shark_client_<unix seconds>`. Check what your server expects.
- Custom robot data: edit the files in `resources/CustomByteBlockConfigs/` to match your embedded controller. The hero, engineer, drone, balancing infantry and radar station files hold example fields such as `gimbal_pitch`.
- New season: add a profile beside `src/protocol/season2026.ts`, update `messages.proto`, run `npm run generate:mqtt-proto`, and extend `src/utils/mqtt_protocol.ts`. The last part of each topic name must equal its Protobuf message name.
- Build paths: the README setup uses `D:` folders, the Rust GNU toolchain and `CFLAGS=-g0` for MinGW gcc 8.1. Set your own `CARGO_HOME`, `CARGO_TARGET_DIR` and `TEMP`; see `docs/local-setup.md`.
- GPU video: set `SHARK_FFMPEG_PATH` to an FFmpeg binary; `video_decoder/gpu.rs` also searches nearby folders and PATH. The README does not claim hardware testing for it. The built-in libde265 CPU decoder needs no setup.
- AI: set `SHARK_AI_ROOT` to a folder that holds the Python server code, `model/armor.onnx` and `model/car.onnx`. On Windows, `scripts/detection_pipe_server.py` also needs `pywin32`.

## Worth reusing

- `src/protocol/season2026.ts` and `src/utils/mqtt_protocol.ts`: English-named 2026 client messages, topics and enums in plain TypeScript, based on `messages.proto` V1.0.0 (20251127).
- `src-tauri/src/udp_bridge/assembly.rs`: rebuilds fragmented video frames with buffer reuse and stale-frame removal. Needs the Rust standard library and `stats.rs`, which uses `serde`.
- `src-tauri/src/udp_bridge/codec_detect.rs`: detects JPEG, H.264 and H.265 and finds keyframes. Needs only the small `FrameInfo` struct from the parent module.
- `src-tauri/src/udp_bridge/mjpeg.rs`: local MJPEG server for up to 4 viewers. Uses the Rust standard library and `tracing`.
- `BoundedStdinWriter` in `src-tauri/src/video_decoder/gpu.rs`: 1000 ms limit on writes to a child process, so a stuck FFmpeg cannot block the app. Standard library only, tested. Kill the child before `shutdown`.
- `src-tauri/src/video_decoder/native.rs` with `build.rs`: H.265 to YUV420P decoder in Rust. Depends on the bundled libde265 source, `YuvFrame` and `tracing`.

## Watch out

- Wrong pop-up: `outpost_destroyed` in `resources/MessageMQTTConfig.yaml` fires on status 2, but `OutpostStatus` in `mqtt_protocol.ts` defines 2 as `ALIVE_STOPPED`. Destroyed is 3 or 4.
- If the first MQTT connection fails, `mqtt_connect` stops and does not retry. Automatic reconnect (1 s, doubling to 30 s) starts only after one successful connection.
- MQTT settings are not saved, so defaults return after a restart. The built-in broker commands are stubs; you need a separate broker for testing.
- Unfinished: telemetry uses mock data; respawn, remote ammo purchase, robot-specific commands and some HUD editing are TODO. No 2027 features exist. H.264 video is not supported.
- `ImageBlock` comments claim 128 bytes, but its five `fixed32` fields take 4 bytes each plus tags. A full block fills about 150 bytes, the whole `CustomByteBlock` limit, leaving no room for other fields.
- `encodeCustomDataBlock` in `src/utils/protobuf.ts` cuts integers to 32 bits, and `writeVarint` mishandles negative inputs, so large signed or packed values can be encoded wrongly. Test before use.
- Robot numbers disagree: `RobotConfig.yaml` has drone 6 and sentry 7, while the deprecated `getRobotTypeName` in `mqtt_protocol.ts` has sentry 6 and drone 7. Use the YAML file.
- License is GPL-3.0, based on JNU-SHARK/SharkClient v1.0.0. Work on branch `season-2027`; `main` is the upstream code. The AI source package needs Git LFS, and model files are not in the client's Git history.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
