# RM_client: Python/Qt custom operator client with HUD and minimap (2026, team not stated)

<!-- source: https://github.com/Ace-teng/RM_client -->
<!-- section: embedded/referee-ui -->
<!-- about: Python/Qt operator client that overlays a HUD, minimap and buyback warnings on the video link using MQTT match data; radar station input is not finished. -->

Desktop match client for RoboMaster operators, with infantry and hero layouts. It shows the video link with a HUD, minimap, tactical advice and buyback warnings, reads match data over MQTT and can send match commands. Phases 2 to 7 are marked done; radar station input, target boxes, calibration and diagnostics are not.

[Repository](https://github.com/Ace-teng/RM_client) · Python · 2026 · license: MIT · last change 2026-03-04

## What you need

- Python 3.10+
- QtPy plus one Qt binding: PyQt6 by default, PyQt5 or PySide2/6 also possible
- Packages in `requirements.txt`
- Protobuf v3 messages over MQTT, match server at 192.168.12.1:3333
- Video link: HEVC over UDP, port 3334
- Optional: `av` (PyAV) for HEVC decoding
- For local tests: mosquitto MQTT broker on port 1883
- Optional: Node.js/npm for the React HUD preview

## Build and run

1. `git clone https://github.com/Ace-teng/RM_client.git`, then `cd RM_client`
2. `pip install -r requirements.txt`. If you only have Qt5, use `pip install QtPy PyQt5` for the binding.
3. `pip install av` to decode video. Without it the video area only reports that the video link is not connected.
4. Local test: start a broker with `mosquitto -p 1883`, then run `python -m rm_client.main --local` from the repository root, or double-click `run_local_test.bat`.
5. Check the link: the status bar should report MQTT connected. Send `mosquitto_pub -h 127.0.0.1 -p 1883 -t "test/topic" -m "hello"` and look for it in the client log.
6. Match mode: `python -m rm_client.main` connects to 192.168.12.1:3333.
7. Choose infantry or hero in the role drop-down at the top right; the side panels and HUD switch to match.
8. Optional browser preview of the HUD design: `npm install`, then `npm run dev`.

## Where things are

| Path | What is there |
|---|---|
| `rm_client/main.py` | Entry point of the Python client; run it as a module |
| `rm_client/core/` | Communication, protocol, data model, services, event bus, pose and time sync |
| `rm_client/core/model/datacenter.py` | DataCenter, the single data source read by every HUD element and panel |
| `rm_client/ui/main_window.py` | Main window: overall layout, side panels, status bar |
| `rm_client/ui/video_area.py` | Video area with HUD, minimap and buyback warning |
| `rm_client/ui/hud/video_hud_overlay.py` | HUD drawn on the video with QPainter; fix positions and overlaps here |
| `rm_client/ui/styles/colors.py` | Current color theme (`HUDColors`) |
| `rm_client/plugins/` | Plugin loader, interface and an example plugin |
| `rm_client/proto/` | Protobuf files |
| `docs/CustomClient_Architecture.md` | Main requirements and architecture document; docs/ also holds the user manual, handover notes, progress plan and test report |
| [`scripts/`](https://github.com/Ace-teng/RM_client/tree/main/scripts) | Test tools, including a game status publisher and a UDP test video sender |
| [`TEST_COMMANDS.md`](https://github.com/Ace-teng/RM_client/blob/main/TEST_COMMANDS.md) | Collected test commands for phases 3 and 7, MQTT and video |

## Good to know

- The README lists these as not yet implemented: target boxes on the video with labels and timeouts, the ArUco calibration page, LAN input from the radar station and custom controller, and connection diagnostics.
- The GitHub description mentions radar data fusion, but the README status table still marks radar station input as to do.
- Code is split into six layers: communication, protocol, data, business, presentation and plugins. Data flows one way through DataCenter, so logic writes there and the UI only displays it.
- The HUD exists twice: `video_hud_overlay.py` paints the version visible on the video, and `hud_overlay.py` holds a widget version. Check which one you are editing.
- Start it from the repository root with `python -m rm_client.main`; otherwise Python reports `No module named 'rm_client'`.
- The React/TypeScript code in `src/` is a design mockup only. Removing it does not affect the Python client.
- GitHub lists the license as MIT, but the README asks people to contact the authors before reuse and has older text calling the project team-internal when unlicensed. Read `LICENSE` first.
- The README gives no latency, frame rate or match-use results. It points to a test report in docs/ with screenshots and acceptance records for each phase.
- The README is in Chinese and joins two overlapping versions. Last change was 2026-03-04, so check the protocol against the current season's rules.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
