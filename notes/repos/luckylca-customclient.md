# customClient: RoboMaster 2026 custom operator client in Electron and Vue 3

<!-- source: https://github.com/luckylca/customClient -->
<!-- section: embedded/referee-ui -->
<!-- about: Electron and Vue 3 operator client for RoboMaster 2026 with MQTT/Protobuf data, UDP H.264/H.265 video, an editable HUD and a demo mode; only the hero view is adapted. -->

Desktop operator client for the RoboMaster 2026 season. It reads match data over MQTT and Protobuf, decodes UDP H.264/H.265 video and draws an editable HUD. The operator can switch between views per robot type, but only the hero view is adapted so far. The author's team is not stated.

[Repository](https://github.com/luckylca/customClient) · JavaScript · 2026 · license: not stated · last change 2026-06-10 · **[Code tour](../code-tours/luckylca-customclient.md)**

## What you need

- Node.js v18 or newer (v20 or v22 recommended)
- npm
- Electron
- Vite
- Vue 3 with Pinia
- Vuetify (Material Design 3)
- MQTT and Protobuf data source for live use
- UDP H.264/H.265 video source for live use

## Build and run

1. Install dependencies with `npm install --legacy-peer-deps`.
2. Start development with `npm run dev`; it launches the Vite server and Electron together.
3. Restart `npm run dev` after editing `vite.config.ts`, `src/background.ts` or other Electron main-process code.
4. Without match hardware, use demo mode, which feeds changing simulated data to the HUD.
5. For live debugging, turn demo mode off first, then check the health or robot overview panel for real values to confirm MQTT works.
6. Then press `1` to show the custom video link control information and inspect the CustomByBlock fields.
7. Build a packaged release with `npm run build`; output goes to `release/`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/luckylca/customClient/blob/master/README.md) | Features, setup commands, folder layout and the CustomByBlock byte tables (Chinese) |
| [`RM2026_PROTOCOL_API.md`](https://github.com/luckylca/customClient/blob/master/RM2026_PROTOCOL_API.md) | Protocol API notes for the 2026 season, judging by the file name |
| [`HUD_SYSTEM_DOCS.md`](https://github.com/luckylca/customClient/blob/master/HUD_SYSTEM_DOCS.md) | HUD editing, layout saving, CSS variables and theme definitions |
| `docs/HUD_COMPONENT_TEMPLATE.md` | Template for adding a new HUD component |
| `src/background.ts` | Electron main process entry; starts MQTT and the UDP video link |
| `src/services/` | MQTT, automatic tasks, keyboard and mouse capture, video reassembly |
| `src/proto/` | `rm.proto` and the generated Protobuf code |
| `src/types/` | TypeScript interfaces for the protocol messages |
| `src/stores/` | Pinia state such as robotData, globalData and videoStats |
| `src/components/hud/` | HUD widgets such as status bars and energy rings |
| `src/views/` | Views per robot type: hero, infantry, engineer, drone |
| `src/workers/` | Web Workers for video frame processing; the README names `customVideoParser.worker.ts` |

## Good to know

- Only the hero view is adapted. Infantry, engineer and drone have view folders, but expect to finish those yourself.
- CustomByBlock is a 300-byte layout: bytes 0-1 header `0xA8 0xA7`, 2-3 sequence number (uint16 LE), 4-294 a 291-byte H.264 stream slice, 295-299 embedded control data (`LobShotReservedPack`).
- Bytes 295-296 are bit flags: online state of 8 chassis, joint and gimbal motors, online state of 5 friction wheel and feeder motors, and 3 mode switches for friction wheel, vision and supercapacitor.
- Byte 297 packs four 2-bit fields: jointMode, chassisMode, bulletSpeed and reserved1. Bytes 298-299 hold the gimbal angle relative to the chassis as uint16 LE; its unit is not given.
- The CustomByBlock layout is the author's own format. Another robot must send the same bytes or the parser must be changed. The README does not mention the embedded sender code.
- HUD components can be dragged, scaled and made transparent, and the layout is saved. Keys can be remapped, for example to buy projectiles with one key.
- The README describes the video link as low latency but gives no latency, frame rate or resolution measurements.
- The README does not give the MQTT broker address, UDP port, network setup or supported operating systems.
- No license is stated, so reuse terms are unclear; ask the author. The repository includes the V1.3.0 protocol PDF, dated 2026-03-27, with a Chinese title.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
