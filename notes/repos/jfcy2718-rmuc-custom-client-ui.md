# rmuc-custom-client-ui: RMUC 2026 Windows operator client (React, Tauri), team unknown

<!-- source: https://github.com/JFCY2718/rmuc-custom-client-ui -->
<!-- section: embedded/referee-ui -->
<!-- about: Windows operator client for RMUC 2026 with telemetry, map and HEVC video, plus a local MQTT simulator; not yet tested on real referee system hardware. -->

Desktop operator client for the RoboMaster 2026 University Championship, showing match state, robot telemetry, a tactical map and the video link. It works end to end against a bundled local simulator, but has not been tested with real referee system hardware, and the match network connection is locked.

[Repository](https://github.com/JFCY2718/rmuc-custom-client-ui) · TypeScript · 2026 · license: MIT · last change 2026-09-13

## What you need

- Windows 10/11 x64 (recommended)
- Node.js 22.12+ with npm
- Rust stable with the MSVC toolchain
- Visual Studio Build Tools: Desktop development with C++, plus Windows SDK
- Microsoft Edge WebView2 Runtime with working HEVC decoding
- Python 3.10+ for the video simulator only, no pip packages
- Git
- Playwright, installed separately, only for the desktop smoke test

## Build and run

1. Clone the repository, enter its root folder and run `npm ci`.
2. Terminal A: run `npm run simulator` and wait for `READY mqtt://127.0.0.1:1883`. The MQTT broker is built in.
3. Terminal B: run `npm run tauri:dev`. The first Rust build is slow, and the app opens in demo mode.
4. In the app, open settings, then the local MQTT section. Keep port 1883, red side, hero, and connect. Expect red base 1450, blue base 1234, hero HP 480.
5. To simulate another robot, disconnect, stop the simulator, run `npm run simulator -- --port 1884 --team blue --robot 7`, then set the same port, side and robot (7 is sentry) in the client.
6. Video: click the local video link button in the app, then run `py -3 simulator/video_sender.py --loops 100`. A 320x180 color bar clip should play near 60 FPS.
7. Command test: with MQTT connected, open the command test panel, pick a sentry command, send and confirm. The simulator prints the command and returns a result.
8. Build with `npm run tauri:build`. Output is `src-tauri/target/release/rmuc-custom-client-ui.exe`, with no installer.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/JFCY2718/rmuc-custom-client-ui/blob/main/README.md) | Current setup, test and troubleshooting guide (Chinese) |
| [`ARCHITECTURE.md`](https://github.com/JFCY2718/rmuc-custom-client-ui/blob/main/ARCHITECTURE.md) | Architecture document |
| [`src/`](https://github.com/JFCY2718/rmuc-custom-client-ui/tree/main/src) | React and TypeScript front end, including live telemetry state and V2 protocol code |
| [`src-tauri/`](https://github.com/JFCY2718/rmuc-custom-client-ui/tree/main/src-tauri) | Rust back end for the desktop app, including the MQTT runtime |
| [`simulator/`](https://github.com/JFCY2718/rmuc-custom-client-ui/tree/main/simulator) | Local simulator files, including video_sender.py for HEVC over UDP |
| `docs/development/LOCAL_INTEGRATION.md` | Local integration evidence and remaining work |
| `docs/development/VIDEO_RUNTIME.md` | Details of the video runtime |
| `docs/team/TEAM_HANDOFF_GUIDE.md` | Older team handover guide; the README takes precedence |
| `scripts/ui/smoke-mqtt.cjs` | Desktop MQTT smoke test with its own broker on port 18884 |
| `src/assets/rm26/NOTICE.md` | Sources of the reused field map and robot icons |
| [`TODO.md`](https://github.com/JFCY2718/rmuc-custom-client-ui/blob/main/TODO.md) | To-do list |

## Good to know

- Not match-ready: real V2 packet captures, robot identity, all required topics, latency, long-run stability and 1920x1080 at 60 FPS decoding are still unverified on real equipment.
- The client connects only to 127.0.0.1. The README lists official values (broker 192.168.12.1:3333, client IP 192.168.12.2, video UDP 3334) but says this version does not open that connection.
- Only sentry commands go through the send path. Other match commands and continuous keyboard and mouse control are missing, as are full radar station parsing, field map calibration and role permissions.
- Sentry commands wait for one result at a time. After 5 s without a reply the result is marked unknown and is not resent; reconnect before testing the same command number again.
- The simulator can inject faults: `--ack reject`, `--ack drop`, `--malformed-every 10` and `--pause-after 3`. The client hides stale values, counts bad packets and exports a JSON diagnostic report.
- HEVC decoding depends on WebView2 and the Windows system, with no bundled FFmpeg or native fallback. Custom Annex B files need an AUD on every frame and VPS/SPS/PPS on key frames.
- `npm run dev` shows the interface at `http://localhost:5173`, but a browser cannot use the native MQTT or video connections.
- Project code is MIT. The field map and robot icons come from ClearWei/RM26_Client, a community project from Fudan University; check `src/assets/rm26/LICENSE.txt` for their terms.
- The GitHub description still calls this a UI prototype with a protocol skeleton. The README describes a later state with working local MQTT and video; docs with old version numbers are history only.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
