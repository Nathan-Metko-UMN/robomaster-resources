# ZHUXI Client Lab: custom RoboMaster operator and radar client (ZHUXI, 2026 protocol)

<!-- source: https://github.com/RM-ZHUXI/ZHUXI-Client-lab -->
<!-- section: embedded/referee-ui -->
<!-- about: ZHUXI's Tauri 2, Vue 3 and Rust desktop client for operators and radar, with MQTT match data, 75 Hz input and H.265 video on the 2026 protocol; 2027 features are not built. -->

Desktop client for RoboMaster operators and the radar station, by team ZHUXI, forked from JNU-SHARK/SharkClient v1.0.0. It shows match data, a HUD and the video link, and sends keyboard and mouse input. It runs on the 2026 protocol; 2027 features are not built.

[Repository](https://github.com/RM-ZHUXI/ZHUXI-Client-lab) · Vue · zhuxi (Xiangtan University) · 2026 · license: GPL-3.0 · last change 2026-10-25 · **[Code tour](../code-tours/rm-zhuxi-zhuxi-client-lab.md)**

## What you need

- Windows x64 PC with WebView2 (the only verified platform)
- Node.js 24 and npm
- Rust GNU toolchain (`stable-x86_64-pc-windows-gnu`)
- MinGW-w64 (team used gcc 8.1)
- Tauri 2 and C++ build dependencies for your platform
- Git LFS (one object of about 28.9 MB)
- Separate MQTT broker; the built-in one is a stub
- Optional: external `ffmpeg.exe` for GPU video decoding, set with `SHARK_FFMPEG_PATH`
- Optional: Python service for AI detection, from the bundled zip; off by default, folder set with `SHARK_AI_ROOT`

## Build and run

1. Install Git LFS and run `git lfs install`.
2. Clone the working branch: `git clone --branch season-2027 https://github.com/RM-ZHUXI/ZHUXI-Client-lab.git`, then run `git lfs pull` and `git lfs fsck` inside it.
3. Put cargo, rustup and the MinGW `bin` folder on PATH. With MinGW gcc 8.1, set `CFLAGS` and `CXXFLAGS` to `-g0` to avoid a debug-info build failure. See `docs/local-setup.md`.
4. The README sets cache and temp variables to the team's own `D:` folders. Change these paths to suit your PC.
5. Run `npm ci`, then `npm run tauri dev`. `npm run dev` starts only the front end, without the full desktop back end.
6. In the client, set the MQTT address (default `mqtt://192.168.12.1:3333`) and the UDP video listener (default `0.0.0.0:3334`).
7. Check with `npm test`, `npm run typecheck` and `cargo check --locked --offline --manifest-path src-tauri/Cargo.toml` (offline needs cached dependencies).
8. Build the desktop app with `npm run tauri build`. `npm run build` makes only the front end, in `dist/`.

## Where things are

| Path | What is there |
|---|---|
| `docs/recovery-baseline.md` | Current status and test limits; the README treats it as authoritative |
| `docs/local-setup.md` | Full environment record and troubleshooting |
| [`src/`](https://github.com/RM-ZHUXI/ZHUXI-Client-lab/tree/season-2027/src) | Vue views, HUD components, Pinia stores, MQTT worker, Tauri API shim |
| src/protocol/ and src/domain/ | Season-specific boundaries for protocol, robots, control and field, with regression tests |
| [`src-tauri/`](https://github.com/RM-ZHUXI/ZHUXI-Client-lab/tree/season-2027/src-tauri) | Rust code for MQTT, UDP, video decoding, configuration and the AI bridge |
| `src-tauri/vendor/` | Bundled C/C++ sources, including libde265 |
| UDP-MQTT Server/proto/messages.proto | Frozen 2026 protocol definition |
| [`resources/`](https://github.com/RM-ZHUXI/ZHUXI-Client-lab/tree/season-2027/resources) | HUD and robot XML, YAML, maps and physical parameters |
| `scripts/mqtt-acceptance/README.md` | Acceptance test for MQTT and input safety on focus loss |
| `scripts/video-acceptance/README.md` | Acceptance test for UDP video |
| [`SharkVisionLiteServer-open-source-v1.0.0-20260519.zip`](https://github.com/RM-ZHUXI/ZHUXI-Client-lab/blob/season-2027/SharkVisionLiteServer-open-source-v1.0.0-20260519.zip) | Upstream AI back-end source package, stored in Git LFS |
| [`THIRD_PARTY_NOTICES.md`](https://github.com/RM-ZHUXI/ZHUXI-Client-lab/blob/season-2027/THIRD_PARTY_NOTICES.md) | Licenses for third-party code, fonts and the AI package |

## Good to know

- Use branch `season-2027`. `main` only keeps the upstream baseline (`e3be0ee`). Despite its name, `season-2027` still uses the 2026 protocol and field; the team is waiting for official 2027 documents.
- Tests ran on the team's own PC, not at a match. Linux scripts were not rechecked, and the GPU video and AI code being present does not mean it passed hardware tests.
- Unfinished: telemetry page shows mock data; revive, remote ammo purchase, robot-specific commands and some HUD editing are TODO. MQTT settings return to defaults after a restart.
- Match data is Protobuf over MQTT with 26 subscribed topics. Rust batches messages, a web worker decodes them and Pinia stores feed the HUD, which uses XML panels and layouts.
- Keyboard and mouse input is sent at 75 Hz. Input is zeroed when the window loses focus, and stale input is suppressed. Alt+Tab and minimize checks were closed on 2026-09-19.
- Video arrives as UDP fragments with an 8-byte big-endian header. H.265 is decoded, by default on the CPU with libde265, or JPEG is passed through, then shown as local MJPEG. H.264 input is not supported.
- The front end has 66 test cases in 7 files. On the team's PC, `cargo test` had a Windows executable loading fault, so a successful Rust compile there does not show that the tests passed.
- The `internal-ffmpeg` option is off by default and its static libraries are not included. Build them first with `scripts/build-ffmpeg-minimal.ps1` or `.sh`.
- License is GPL-3.0, inherited from SharkClient, with JNU-Shark attribution kept. Third-party code, fonts and the AI package have their own licenses. Packaging scripts exist, but no verified ZHUXI release is claimed.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
