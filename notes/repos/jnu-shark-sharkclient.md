# SharkClient v1.0.0: custom operator client in Rust and Vue 3, SHARK (Jiangnan), 2026

<!-- source: https://github.com/JNU-SHARK/SharkClient -->
<!-- section: embedded/referee-ui -->
<!-- about: RoboMaster operator client from SHARK (Jiangnan University) for Windows and Linux, with UDP H.265 video, MQTT referee data, an editable HUD and optional AI detection. -->

Desktop operator client for RoboMaster robots by SHARK (Jiangnan University). It shows UDP H.265 video, exchanges MQTT/protobuf data with the referee system, and draws an editable HUD. An optional Python server adds AI detection. First public source release, for Windows and Linux.

[Repository](https://github.com/JNU-SHARK/SharkClient) · Vue · SHARK (Jiangnan University, Xiake Bay Campus) · 2026 · license: GPL-3.0 · last change 2026-05-21

## What you need

- Windows 10/11 with Microsoft Edge WebView2 Runtime, or Ubuntu 22.04+
- Node.js 20 LTS or newer, npm 10+
- Rust stable 1.78 or newer, installed with rustup
- Linux: WebKitGTK 4.1, GTK 3, libsoup 3, JavaScriptCoreGTK 4.1, librsvg2, patchelf, build-essential
- An H.265 video source over UDP and an MQTT broker over TCP
- Optional AI detection: Python (README example uses 3.12) and the packages in the server's `requirements.txt`
- Optional acceleration: NVIDIA CUDA, cuDNN and TensorRT
- Optional: static FFmpeg build or an existing FFmpeg binary

## Build and run

1. Install Node.js, Rust and the platform libraries. On Windows use `winget` for `OpenJS.NodeJS.LTS`, `Rustlang.Rustup` and `Microsoft.EdgeWebView2Runtime`.
2. Run `npm install` in the repository root.
3. If `UDP-MQTT Server/proto/messages.proto` is missing, remove the `predev` and `prebuild` hooks from `package.json`. The shipped `src/generated/mqtt-proto.json` is enough.
4. Start development mode with `npm run tauri dev`. The front end listens on `http://localhost:1420`.
5. Set MQTT topics in `resources/MessageMQTTConfig.yaml` and robot data in `resources/RobotConfig.yaml`. YAML and XML edits hot-reload without a Rust rebuild.
6. Build installers with `npm run tauri build`: NSIS on Windows, deb and AppImage on Linux by default.
7. For AI detection, unzip the SharkVisionLiteServer archive, rename the folder to `AI Server`, create a Python venv in it and run `pip install -r requirements.txt`. For another location set `SHARK_AI_ROOT`.
8. For release packages use `npm run build:lite`, `build:lite:cpu`, `build:mini` or `build:single` on Windows, or `npm run build:linux` then `npm run package:lite:linux` on Linux.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/JNU-SHARK/SharkClient/blob/main/README.md) | Setup, architecture, packaging and FAQ, in Chinese |
| `src-tauri/src/udp_bridge/` | UDP receive, packet reassembly, H.265/MJPEG detection, statistics |
| `src-tauri/src/video_decoder/` | Decoders: `native.rs` (libde265, software) and `gpu.rs` |
| `src-tauri/src/mqtt_client/` | MQTT client built on rumqttc |
| `src-tauri/src/shm_bridge.rs` | Shared-memory bridge that passes frames to AI detection |
| `src/views/` | Main screens: Dashboard, Settings, Telemetry, CustomDataConfig |
| `src/generated/mqtt-proto.json` | Pre-generated message definitions used by the front end |
| [`resources/`](https://github.com/JNU-SHARK/SharkClient/tree/main/resources) | MQTT topics, robot settings, HUD templates, maps, custom byte blocks per robot type |
| [`scripts/`](https://github.com/JNU-SHARK/SharkClient/tree/main/scripts) | Build, packaging, dependency download, protocol generation and AI helper scripts |
| [`docs/`](https://github.com/JNU-SHARK/SharkClient/tree/main/docs) | Design notes, including UDP low-latency tuning |
| [`SharkVisionLiteServer-open-source-v1.0.0-20260519.zip`](https://github.com/JNU-SHARK/SharkClient/blob/main/SharkVisionLiteServer-open-source-v1.0.0-20260519.zip) | Python AI server source, `armor.onnx` and `car.onnx` models, TensorRT scripts, INT8 calibration images |
| [`flatpak/`](https://github.com/JNU-SHARK/SharkClient/tree/main/flatpak) | Optional Flatpak packaging for Ubuntu 20.04 and older; the README does not recommend it |

## Good to know

- License: the README says GPL-3.0, but GitHub detects no license and the top level has no LICENSE file. Bundled libde265 keeps its own license, which the README gives as LGPLv3. Confirm terms with the team before reuse.
- The README says `messages.proto` is not shipped because it comes from a private submodule. The `predev` and `prebuild` hooks read it, so they can fail. A `UDP-MQTT Server/` folder is listed at top level; its contents were not checked.
- To change the protocol, supply your own `messages.proto`, then run `npm run generate:mqtt-proto` and `npm run verify:mqtt-proto`.
- Video uses a custom packet and frame reassembly format. The README does not describe it, so check `src-tauri/src/udp_bridge/` against your video sender.
- The decoder drops queued old frames to keep delay low, so a slow computer loses frame rate instead of building up lag. The README advises a GOP of 30 or less.
- The README is inconsistent on decoding: it calls WebCodecs the default in some places and deprecated in another. The Rust libde265 software decoder is its suggested baseline for troubleshooting.
- AI detection is a separate Python process and does not start with the client. Control messages are JSON over a Windows Named Pipe or Linux Unix socket; frames go through shared memory. Its errors appear in Settings, AI Server panel.
- The README claims stable 1080p reception but gives no measured latency, frame rate or detection accuracy, and does not mention use in a match.
- Lite, mini and single packages need extra local files such as ONNX Runtime, TensorRT or FFmpeg builds. Only the development build is stated to be self-contained.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
