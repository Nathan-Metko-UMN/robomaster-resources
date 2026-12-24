# SharkClientVue: custom competition client in Electron and Vue 3, SHARK (Jiangnan), 2026

<!-- source: https://github.com/JNU-SHARK/SharkClientVue -->
<!-- section: embedded/referee-ui -->
<!-- about: Electron and Vue 3 operator client with live video, HUD, UDP and MQTT data, and an overlay for robots and armor plates detected by a separate Python server. -->

Desktop operator client from team SHARK, Jiangnan University. It shows live video with a HUD, reads UDP and MQTT data, and overlays robots and armor plates found by a separate Python detection server. The app source is here; the detection server and its models are not.

[Repository](https://github.com/JNU-SHARK/SharkClientVue) · Vue · SHARK (Jiangnan University, Xiake Bay Campus) · 2026 · license: MIT · last change 2026-04-23

## What you need

- Windows, macOS or Linux PC
- Node.js 18 or newer
- Python 3.9 or newer, only for detection
- Test detection: fastapi, uvicorn[standard], pillow
- Full detection: separate RM2025-Radar-Algorithm project with YOLOv12 model weights
- ONNX Runtime with TensorRT, CUDA, DirectML or CPU
- Optional MQTT broker; a local one is supported

## Build and run

1. Clone this repository and open the folder that holds `package.json`. The README's `cd SharkClientVue/shark_client_vue` does not match the file list, where `package.json` is at the top level.
2. Run `npm install`, then `npm run dev`. This opens the Electron window with hot reload and starts the Python backend if detection is configured.
3. For simulated detections without a model, run `pip install fastapi uvicorn[standard] pillow`. The app then uses `test_server.py` from the separate detection project.
4. For real detection, run `pip install -r requirements.txt` in RM2025-Radar-Algorithm, then change `server/test_server.py` to `server/api_server.py` in `src/main/index.ts` (README says line 67).
5. Press `P` for settings: choose the robot model, IP address, serial port and Python project path, then start the detection server.
6. Press `C` to connect video, `D` to toggle detection and `E` for crosshair settings. `F11` toggles full screen once enabled in settings.
7. Check code with `npm run typecheck` and `npm run lint`.
8. Package with `npm run build:win`, `npm run build:mac` or `npm run build:linux`. Installers are written to `dist/`.

## Where things are

| Path | What is there |
|---|---|
| `src/main/index.ts` | Electron main process: windows, Python child process, IPC, detection server path |
| `src/main/shm-bridge.ts` | Named Pipe bridge to the detection server |
| `src/preload/index.ts` | IPC functions exposed to the interface |
| `src/renderer/src/views/Dashboard.vue` | Main operator screen |
| `src/renderer/src/views/Settings.vue` | Robot, network, serial and server settings |
| `src/renderer/src/views/Telemetry.vue` | Live data and system status page |
| `src/renderer/src/views/CanCalculator.vue` | Calculator page; the README tree calls it trajectory calculation, but the name and feature list suggest CAN load |
| `src/renderer/src/components/DetectionOverlay.vue` | Draws detection boxes on the video |
| `resources/RoboSelect.yaml` | Robot model list used by the settings page |
| `docs/QUICKSTART.md` | Quick start for detection |
| `docs/DETECTION_INTEGRATION.md` | Full detection server setup |
| `docs/PROJECT_STRUCTURE.md` | Detailed project layout |

## Good to know

- The README claims detection at 30+ FPS and under 1 ms delay over Named Pipe, without giving test hardware or method. An HTTP REST mode is kept for compatibility.
- The overlay identifies red and blue teams, draws a health bar for each tracked robot, and takes the robot number from the highest-confidence armor plate in that robot's region.
- The dashboard also has saved crosshair presets, a barrel heat display and a CAN load calculator. HUD animation can be switched off to save CPU.
- The README describes video as WebRTC but also asks for camera permission and offers local video files. It does not explain how to connect the official video link.
- The README does not list UDP ports, MQTT topics or message formats, so check the source before using it with your referee system data.
- The README says the current `.engine` detection weights work only with CUDA. Running the full model on a CPU needs `.pt` weights and `device: 'cpu'` in the detection project's `config/params.yaml`.
- The README names the detection server SharkVisionLiteServer in its tech stack but RM2025-Radar-Algorithm in the setup steps, and links neither. The server uses port 8000; if it fails to start, check whether another program holds that port.
- The README says MIT License, but no LICENSE file appears in the top-level list and GitHub reports none. Ask the authors before reusing code.
- The README's clone and issue links point to the author's copy, tearncolour/SharkClientVue. The library index says the team also has a Rust rewrite; this README does not mention it.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
