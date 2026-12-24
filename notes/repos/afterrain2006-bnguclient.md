# BNGUClient: Windows desktop client for RMUC 2026 and 2027 (Vue 3, Tauri 2)

<!-- source: https://github.com/afterrain2006/BNGUClient -->
<!-- section: embedded/referee-ui -->
<!-- about: Windows operator client for RMUC 2026 and 2027 with MQTT robot status, UDP video, keyboard and mouse control, and a mock server; not yet tested with the official 2027 client. -->

Desktop operator client by GitHub user afterrain2006, based on JNU-SHARK's SharkClient. It shows robot status from MQTT and the UDP video link, and sends keyboard and mouse input. It has a portable Windows release, but testing with the new official RMUC 2027 client is not done.

[Repository](https://github.com/afterrain2006/BNGUClient) · Vue · 2027 · license: GPL-3.0 (separately usable original tools and docs: MITNC-1.0) · last change 2026-12-23

## What you need

- Windows x64 PC for the portable build; the README points to the installation guide for Linux startup
- Official RoboMaster client and its companion background service for real use, or the included mock server for tests
- MQTT source, default `127.0.0.1` port `3333`
- UDP video source, default local receive port `3334`
- FFmpeg: `ffmpeg.exe` ships in the portable package
- From source: npm and a Rust/Tauri 2 build setup (versions not given in the README)
- For the H.265 GPU decoding build: Windows x64 shared FFmpeg SDK

## Build and run

1. Download the file ending in `-win64.zip` from the latest GitHub release and extract all of it to a writable folder.
2. Start `BNGUClient.exe`. Keep the DLLs, `ffmpeg.exe` and `resources` beside it. Run `field-check.cmd` to check local ports.
3. In the wizard (key P reopens it), pick the rules: RMUC 2027 is the default, RMUC 2026 is needed for the mock server. Then pick side and robot role, and check the generated `Client ID`.
4. Connect MQTT and check that the receive count rises. Start the UDP video test and check that the frame count rises. Then confirm and save.
5. Enable keyboard and mouse control by hand once the robot and site are safe. Esc opens settings, F10 hides the side panels, F11 toggles full screen.
6. From source, in the project folder: `npm.cmd ci`, `npm.cmd run check`, then `npm.cmd run tauri -- dev`. Plain `npm run dev` opens only a web page without full desktop communication.
7. Build with GPU decoding: prepare the FFmpeg SDK per `docs/native-video.md`, run `npm.cmd run build:desktop`, then open `build-lite/native-video/BNGUClient.exe`.
8. Build with compatible video display only: `npm.cmd run build:desktop:compat`.

## Where things are

| Path | What is there |
|---|---|
| `docs/installation-and-usage.md` | Installation, use, mock server tutorial, installers, Linux startup |
| `docs/official-client-connection.md` | How to connect to the official RoboMaster client |
| `docs/debugging.md` | Fixes for no connection, no picture or no key response |
| `docs/development-handoff.md` | Checklist before connecting a real robot |
| `docs/telemetry-architecture.md` | How data is received, displayed and sent |
| `docs/project-map.md` | Guide to folders, configuration files and feature code |
| [`rules/`](https://github.com/afterrain2006/BNGUClient/tree/main/rules) | Competition protocols, separate sets for rm2026 and rm2027 |
| `src/communication` | Client communication code; received data is in `src/state/telemetry` |
| `src/pages` | Interface pages; more interface code is in `src/ui` |
| [`src-tauri/`](https://github.com/afterrain2006/BNGUClient/tree/main/src-tauri) | Rust code for the window, data transfer and video decoding |
| [`resources/`](https://github.com/afterrain2006/BNGUClient/tree/main/resources) | Robot configurations, maps and panel templates |
| `tools/rm2026-mock-server/` | RM2026 mock server for tests without a robot |

## Good to know

- Not finished: decoding of custom bytes from embedded control (raw bytes only), custom image reassembly, the 2027 commander connection identity, and some match commands awaiting checks on real equipment. Entries for the last two are disabled in the interface.
- Integration testing with the new official RMUC 2027 client is not done. The README warns that passing local tests does not equal field acceptance.
- The robot must have its own stop protection for lost communication. A key press reaching the client or mock server does not prove that the robot acts on it correctly.
- The control position sets which robot is connected and driven. The viewed robot is a separate setting that only changes the status shown.
- Changing season or control position stops control, closes the old connection and clears its data. The operator must then reconnect and enable control again by hand.
- After a restart, a confirmed valid configuration triggers one automatic MQTT connection attempt. Passwords are not saved, and video must be started separately.
- Map positions need calibration on site. Status fields that have not been received show a dash.
- Share the original ZIP or a build in a new empty folder, because `Cache` can hold personal connection settings. Back up `Cache` and edited `resources` before an update.
- The client is GPL-3.0, following SharkClient. The author's separable original tools and documents, such as the mock server, use a different license named "MIT + NO CLAUDE" (MITNC-1.0). Read `LICENSE-MITNC` before reusing them.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
