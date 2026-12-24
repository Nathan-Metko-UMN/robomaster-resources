# RMLive: browser live room for RoboMaster matches, SCUT RobotLab, season 2026

<!-- source: https://github.com/scutrobotlab/rmlive -->
<!-- section: tools/other -->
<!-- about: Vue 3 web app by SCUT RobotLab for watching RoboMaster streams with multiple views, replays, schedule, rankings, robot data and live chat, embeddable by iframe. -->

Unofficial web app by SCUT RobotLab (South China University of Technology) for watching RoboMaster match streams, with replays, schedule, groups, rankings, robot data and live chat. It is viewer software and does not run on a robot. The repository includes build, test and deployment scripts.

[Repository](https://github.com/scutrobotlab/rmlive) · TypeScript · SouthChinaTiger (South China University of Technology) · 2026 · license: GPL-3.0 · last change 2026-08-04

## What you need

- Node.js 22 or newer
- pnpm 10.32.1 or newer
- Vue 3, TypeScript and Vite, with Pinia, PrimeVue and Tailwind CSS
- Artplayer and hls.js for HLS video playback
- LeanCloud app ID and key, required for live chat
- LeanCloud room ID, required for team support and reactions
- Tencent Cloud COS/CDN account, only for the included deployment workflow

## Build and run

1. Install dependencies with `pnpm install`.
2. Copy `.env.example` to `.env` and fill in what you need. The proxy, iframe and tracking variables are optional.
3. For chat, set `VITE_CHATROOM_APP_ID` and `VITE_CHATROOM_APP_KEY`. For reactions, also set `VITE_ENGAGEMENT_CHATROOM_ID`.
4. Start the development server with `pnpm dev`, or use `pnpm dev:mock` to work from local mock data instead of the remote live JSON.
5. Run tests and the main app build with `pnpm check`.
6. Build the app and the iframe script with `pnpm build:all`, then view the production build with `pnpm preview`.
7. To embed it elsewhere, set `VITE_IFRAME_APP_URL` to your deployment and run `pnpm build:iframe`, which creates `dist/iframe-inject.js`.
8. To deploy with the included workflow, add the Tencent Cloud and `VITE_*` settings in GitHub, then push to the `release` branch.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/scutrobotlab/rmlive/blob/master/README.md) | Setup, environment variables, scripts and deployment, in Chinese |
| [`.env.example`](https://github.com/scutrobotlab/rmlive/blob/master/.env.example) | Template for the environment variables |
| `src/api/` | Remote data requests and polling |
| `src/components/` | Vue components and the live room interface |
| `src/danmu/` | Live chat and reactions client |
| `src/workers/` | Web Workers for live data and messaging |
| `src/stores/` | Pinia state stores |
| `src/utils/` | Data normalization and URL helpers |
| `src/sw.ts` | Custom Service Worker: app shell cache, match notifications, version updates |
| `src/iframe-inject.ts` | Source of the script that embeds the app in other pages |
| [`mock/`](https://github.com/scutrobotlab/rmlive/tree/master/mock) | Mock files; the README describes a mock mode for local development |
| [`TRACK.md`](https://github.com/scutrobotlab/rmlive/blob/master/TRACK.md) | Details on usage tracking |

## Good to know

- The player switches quality and camera view in place and has recovery handling for stalls, network errors and HLS faults. The README gives no latency or load figures.
- Usage tracking is on by default in production builds. Set `VITE_TRACKING_ENABLED` to `0` to turn it off; see `TRACK.md`.
- The iframe script loads `https://rmlive.scutbot.cn` by default. Change `VITE_IFRAME_APP_URL` if you host your own copy.
- Live data, HLS streams and real-time API calls must not be cached by the Service Worker, or viewers may get outdated data during a match.
- Proxy variables need a complete base URL, because the app does not append `/static`. With `VITE_LIVEJSON_PROXY` empty, development uses the Vite proxy and production falls back to a default static source set in the code.
- The included deployment targets Tencent Cloud COS/CDN only. Another host needs its own upload step and no-cache rules for `index.html`, `sw.js`, `manifest.webmanifest` and `iframe-inject.js`.
- The README does not say whether the streams or match data are reachable from outside China, or whether they work between events.
- Licensed under GPL-3.0: if you distribute a modified version, its source must be offered under the same license.
- Created 2026-03-21, last changed 2026-08-04, 3 GitHub stars at the time of indexing.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
