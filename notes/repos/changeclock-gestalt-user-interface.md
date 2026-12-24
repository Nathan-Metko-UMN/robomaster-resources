# Gestalt Custom Client: RoboMaster operator HUD as a Tauri and web app (2026 season)

<!-- source: https://github.com/ChangeClock/Gestalt-User-Interface -->
<!-- section: embedded/referee-ui -->
<!-- about: Custom RoboMaster client that runs the game's Vue HUD as a web or Tauri 2.0 app, using 2026 referee data over MQTT and Protobuf and HEVC video over UDP. -->

A custom operator client that takes the first-person HUD out of the RoboMaster game UI and feeds it from the referee system over MQTT and Protobuf, with HEVC video over UDP. It is meant to replace the official client on PC, tablet and phone. The team is not stated, and no match use or test results are given.

[Repository](https://github.com/ChangeClock/Gestalt-User-Interface) · JavaScript · 2026 · license: MIT · last change 2026-03-12

## What you need

- Node.js 18 or later
- npm 9 or later
- Rust toolchain, only for the native Tauri build
- Tauri 2.0; targets Windows, macOS, Linux, Android and iOS
- Vue 3, TypeScript, Vite, Pinia, Naive UI, vue-i18n
- mqtt.js and protobufjs in the front end; rumqttc in the Rust back end
- WebCodecs with HEVC hardware decoding for video
- RMMock or a real referee system as the live data source

## Build and run

1. Install and start the browser version: `cd client`, `npm install`, `npm run dev`.
2. Open `http://localhost:5174/`. The HUD appears with built-in mock data, so no referee hardware is needed.
3. For live data, start RMMock (`https://github.com/stydxm/RMMock`) or a real referee system.
4. For browser use, enable a WebSocket listener on the MQTT broker (default port 9001).
5. Enter the broker IP and port on the Settings page, then click Connect.
6. To develop with native TCP and UDP, run `npm run tauri:dev` alongside RMMock.
7. To package the native app, install Rust, then run `npm run tauri:build` in `client`.

## Where things are

| Path | What is there |
|---|---|
| `client/src/bridge/` | Data layer: MQTT service, Protobuf handling and attribute mapping |
| `client/src/bridge/protobuf/referee.proto` | Message definitions for the 2026 referee protocol |
| `client/src/bridge/attributeMapper.ts` | Maps attribute IDs for the HUD; add new IDs here |
| `client/src/app/` | App entry, routes, HUD page and settings page |
| `client/src/settings/` | Event mode and connection settings |
| `client/src/compat/` | Stubs that replace the game's external TypeScript types |
| `client/src-tauri/src/mqtt_bridge.rs` | Native MQTT client over TCP |
| `client/src-tauri/src/video_bridge.rs` | Receiver for the HEVC video stream over UDP |
| `UI/src/` | Game UI source: Vue components, assets and composables |
| [`SYNC_GUIDE.md`](https://github.com/ChangeClock/Gestalt-User-Interface/blob/main/SYNC_GUIDE.md) | How to bring in changes when the game UI is updated |
| [`mock/`](https://github.com/ChangeClock/Gestalt-User-Interface/tree/main/mock) | Top-level mock folder; the README does not describe it |

## Good to know

- Built for the RoboMaster 2026 University Series communication protocol V1.2.0. The README says it supports more than 35 message types, including GameStatus, RobotDynamicStatus and Buff. Check the `.proto` file against the protocol version your event uses.
- Native mode uses MQTT over TCP on port 3333 and HEVC video over UDP on port 3334. Browser mode reaches MQTT through WebSocket instead, default port 9001.
- Live video is described as arriving through Tauri's native UDP receiver, so use the Tauri build to test it. Browser mode suits styling and protocol debugging.
- The client detects RMUC, RMUL 3V3 and the RMUL infantry event automatically. The mode can also be locked by hand.
- The HUD reuses the game's own Vue components; the original UE5 WebSocket data layer was replaced. After a game UI update, files must be copied into `UI/src/` and new types or attribute IDs added by hand.
- The README says MIT, but the file list shows no license file and GitHub reports none. The README does not say what terms cover the UI code and assets taken from the game. Ask the author before reusing them.
- The README gives no latency, frame rate or match results, and no tested device list. It also has no separate build steps for Android or iOS.
- The repository was created on 2026-03-11 and last changed on 2026-03-12, so there is no sign of later maintenance.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
