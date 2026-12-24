# Code tour: customClient: RoboMaster 2026 operator client in Electron and Vue 3 (team not stated)

<!-- source: https://github.com/luckylca/customClient -->
<!-- section: embedded/referee-ui -->
<!-- about: RoboMaster 2026 operator client in Electron and Vue 3 with MQTT data, UDP and custom H.264 video, an editable HUD and key scripts; only the hero view is adapted. -->

Desktop operator client for RoboMaster 2026. It reads match data over MQTT and Protobuf, shows video and a drag-and-drop HUD, and sends mouse, keyboard and purchase commands. The README says only the hero view is adapted. The `.vue` files were not shown for this tour.

[Repository](https://github.com/luckylca/customClient) · 2026 · license: not stated · commit `4e7d2d5` of 2026-06-10 · [README notes](../repos/luckylca-customclient.md)

## How it runs

1. `npm run dev` starts Vite. `plugins/vite.electron.dev.ts` bundles `src/background.ts` to `dist/background.cjs`, starts Electron with the dev URL, and restarts it when `src/background*` or `src/services/` changes.
2. `src/background.ts` opens a full-screen window and creates `VideoHandler` and `MqttService`. MQTT connects only after the window sends `start-mqtt-service` with a `clientId`.
3. `src/services/VideoHandler.ts` listens on UDP 3334. Each packet has an 8-byte big-endian header: frame number, slice number, total size. Complete frames go to the window as `video-frame`; frames idle over 1 s are dropped.
4. `src/services/MqttService.ts` connects to `192.168.12.1:3333`, subscribes to 30 topics at QoS 1, and decodes each payload with the `rm_pb.js` type of the same name as the topic.
5. `src/background.ts` forwards decoded messages as `mqtt-message`. `CustomByteBlock` skips the Protobuf decode and goes out on its own channel, `custom-byte-block-stream`.
6. `src/stores/globalData.ts` stores match, base and economy data. `src/stores/robotData.ts` stores the robot's own state plus buff, radar, sentry, dart and power rune data. The HUD components in `src/components/hud/` are the display layer.
7. `src/workers/customVideoParser.worker.ts` joins the 291-byte H.264 pieces from 300-byte `A8 A7` frames, splits NAL units, and posts `codec` and `au` messages for a decoder on the main thread. A sequence gap drops video until the next keyframe.
8. `src/services/InputHandler.ts` reads mouse and keys and sends `send-remote-control` and `send-custom-control` at 75 Hz. An open overlay or loss of window focus resets the inputs to zero.
9. `src/stores/setting.ts` maps keys to scripts in `triggerScript`. `src/services/AutoTaskServices.ts` turns them into ammo purchase, respawn and hero deploy requests.
10. `src/background.ts` checks that MQTT is connected, then publishes `KeyboardMouseControl`, `CustomControl`, `CommonCommand`, `HeroDeployModeEventCommand` or `RobotPerformanceSelectionCommand` at QoS 0.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/luckylca/customClient/blob/4e7d2d5236385ad4ecbc40a473676efc37d78b1b/README.md) | Setup commands, folder list, and the layout of the team's custom 300-byte video frame |
| [`src/background.ts`](https://github.com/luckylca/customClient/blob/4e7d2d5236385ad4ecbc40a473676efc37d78b1b/src/background.ts) | Electron main process: window, MQTT and video start-up, and every handler that publishes a command |
| [`src/proto/rm.proto`](https://github.com/luckylca/customClient/blob/4e7d2d5236385ad4ecbc40a473676efc37d78b1b/src/proto/rm.proto) | Protobuf messages. `rm_pb.js` and `rm_pb.d.ts` beside it are the generated code |
| [`src/types/rmType.ts`](https://github.com/luckylca/customClient/blob/4e7d2d5236385ad4ecbc40a473676efc37d78b1b/src/types/rmType.ts) | TypeScript types for protocol V1.3.0. The comments explain each field and its enum values, in Chinese |
| [`src/services/MqttService.ts`](https://github.com/luckylca/customClient/blob/4e7d2d5236385ad4ecbc40a473676efc37d78b1b/src/services/MqttService.ts) | Broker address, client ID retries, topic list, decode, publish, debug logging and H.264 dump |
| [`src/services/VideoHandler.ts`](https://github.com/luckylca/customClient/blob/4e7d2d5236385ad4ecbc40a473676efc37d78b1b/src/services/VideoHandler.ts) | UDP receiver that rebuilds video frames from slices |
| [`src/services/InputHandler.ts`](https://github.com/luckylca/customClient/blob/4e7d2d5236385ad4ecbc40a473676efc37d78b1b/src/services/InputHandler.ts) | Mouse and keyboard capture, 16-bit key mask, 75 Hz send loop |
| [`src/services/AutoTaskServices.ts`](https://github.com/luckylca/customClient/blob/4e7d2d5236385ad4ecbc40a473676efc37d78b1b/src/services/AutoTaskServices.ts) | Helpers for ammo purchase, respawn, hero deploy mode and performance selection |
| [`src/stores/robotData.ts`](https://github.com/luckylca/customClient/blob/4e7d2d5236385ad4ecbc40a473676efc37d78b1b/src/stores/robotData.ts) | Robot state, custom frame parser, and `parseLobShotReservedPack` for the 5 status bytes |
| [`src/stores/globalData.ts`](https://github.com/luckylca/customClient/blob/4e7d2d5236385ad4ecbc40a473676efc37d78b1b/src/stores/globalData.ts) | Match state. Turns the `robot_health` array into named robots for both sides |
| [`src/stores/setting.ts`](https://github.com/luckylca/customClient/blob/4e7d2d5236385ad4ecbc40a473676efc37d78b1b/src/stores/setting.ts) | Key scripts and notifications, plus app settings and key bindings saved in `localStorage` |
| [`src/workers/customVideoParser.worker.ts`](https://github.com/luckylca/customClient/blob/4e7d2d5236385ad4ecbc40a473676efc37d78b1b/src/workers/customVideoParser.worker.ts) | H.264 stream parser for video carried inside `CustomByteBlock` |
| [`src/components/hud/`](https://github.com/luckylca/customClient/tree/4e7d2d5236385ad4ecbc40a473676efc37d78b1b/src/components/hud) | HUD widgets, `HUDContainer.vue`, layout storage in `hudStorage.ts`, demo timer in `useHudDemo.ts` |
| [`src/views/`](https://github.com/luckylca/customClient/tree/4e7d2d5236385ad4ecbc40a473676efc37d78b1b/src/views) | One page per robot: hero, engineer, drone and three infantry, plus the layout and settings pages |
| HUD_SYSTEM_DOCS.md and docs/ | HUD guide, widget template and infantry UI demo notes |
| [`plugins/`](https://github.com/luckylca/customClient/tree/4e7d2d5236385ad4ecbc40a473676efc37d78b1b/plugins) | Vite plugins that build and start Electron and package the release |

## To run it on your robot

- Network: `host` (`192.168.12.1`) and `port` (3333) are constants in `src/services/MqttService.ts`. Give the PC the address `192.168.12.2`, or set `MQTT_LOCAL_ADDRESS`.
- Client ID: `start-mqtt-service` supplies it. `buildClientIdCandidates` in `src/services/MqttService.ts` also tries hex and decimal forms. `MQTT_CLIENT_IDS` overrides the list.
- Video input: set `VIDEO_UDP_PORT` (default 3334) and `VIDEO_UDP_BIND` (default `0.0.0.0`), which `src/services/VideoHandler.ts` reads.
- Custom video frame: your robot must send `A8 A7`, a 2-byte little-endian sequence number, 291 video bytes and 5 status bytes. The sizes are repeated in `MqttService.ts`, `robotData.ts` and `customVideoParser.worker.ts`.
- Status bytes: `parseLobShotReservedPack` in `src/stores/robotData.ts` assumes this team's hero: 13 motors, joint and chassis modes, and four muzzle speed labels. Rewrite it for your robot.
- Uplink data: `startSending` in `src/services/InputHandler.ts` sends 2 bytes in `CustomControl`: `0xA3` and the hero deploy state. The type comments give a 30-byte maximum.
- Keys: change `DEFAULT_KEY_BINDINGS` and `triggerScript` in `src/stores/setting.ts`. The bit order in `updateKeyboardValue` (`InputHandler.ts`) follows the protocol, so leave it alone.
- Other robots: the pages in `src/views/` exist, but the README says only the hero is adapted. Dart, sentry, drone, power rune and assembly commands need new handlers in `src/background.ts`.

## Worth reusing

- `src/proto/rm.proto`: the client messages as one Protobuf file. Works with any language that has a Protobuf compiler. Check it against the current official protocol.
- `src/services/VideoHandler.ts`: UDP slice reassembly with duplicate removal and timeout. Needs Node `dgram`; Electron is used only to send the finished frame.
- `src/workers/customVideoParser.worker.ts`: turns a raw H.264 byte stream into access units with keyframe recovery. No imports; needs a decoder on the main thread.
- `src/services/MqttService.ts`: MQTT client with client ID retries and network interface fallback. Needs the `mqtt` package, `rm_pb.js` and `rmType.ts`.
- `src/services/InputHandler.ts`: key mask and fixed-rate sender. Depends on Electron IPC and three Pinia stores.
- `src/components/hud/hudStorage.ts`: saves, loads, exports and imports a HUD layout as JSON. Needs only browser `localStorage`.

## Watch out

- A purchase can look successful when it was not sent. `sendCommonCommand` returns true once IPC exists, and `purchaseAmmo` then raises the local ammo count, but `src/background.ts` drops the command if MQTT is not connected.
- Mouse motion can be lost. `onMouseMove` in `InputHandler.ts` overwrites `mouseX` and `mouseY` instead of adding them up, so if several events arrive between two 75 Hz sends, only the last one counts.
- Check mouse signs. `rmType.ts` says negative `mouse_y` means down and negative `mouse_z` means scroll back. `InputHandler.ts` sends browser `movementY` and `deltaY` with the sign unchanged, where positive means down.
- Status bytes 3 and 4 (counting from 0) differ between sources. The README calls them one angle. `parseLobShotReservedPack` reads 7 bits of supercapacitor energy and 9 bits of angle.
- Do not run `update_types.js`. It overwrites `src/types/rmType.ts` with a shorter version that lacks `LobShotReservedPack` and `CustomByteBlockStreamEvent`, which other files import.
- Sentry data may not reach the HUD. `rm.proto` defines `SentryStatusSync` and `SentryCtrlResult`, but the visible part of `robotData.ts` handles `SentinelStatusSync` and `GuardCtrlResult`.
- The `aim_assist` script only shows a notification; it sends no command. By default B opens the purchase panel, so that key press normally does not reach the robot.
- The window runs with `nodeIntegration: true`, `contextIsolation: false` and `webSecurity: false`, so load only trusted pages. No license is stated, so ask the author before reusing code.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
