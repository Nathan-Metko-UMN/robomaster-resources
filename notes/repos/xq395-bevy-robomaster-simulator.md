# bevy_robomaster_simulator: RM 2026 custom client and operator terminal with mock referee

<!-- source: https://github.com/xq395/bevy_robomaster_simulator -->
<!-- section: embedded/referee-ui -->
<!-- about: Python browser operator terminal for the RoboMaster 2026 custom client protocol, with mock referee, video links and offline UI preview; not tested on a real referee system. -->

Python toolchain for the RoboMaster 2026 custom client: MQTT data, HEVC video, low-bandwidth 0x0310 video, a browser operator terminal and offline preview of 0x0301 UI frames. It is not tied to one robot type. The team is not named. Tested only on a mock referee and in simulation, never on a real referee system.

[Repository](https://github.com/xq395/bevy_robomaster_simulator) · Python · 2026 · license: AGPL-3.0 · last change 2026-10-27

## What you need

- Windows with PowerShell for the documented mock and simulation launchers; Linux script `run_operator.sh` for match deployment
- Python (version not stated in the text)
- PyAV 17 / FFmpeg 8 for video decoding
- Web browser; H.265 support matters for the real 1080p60 stream
- Optional: Godot 4 plus the separate `rm_aim_sim` project, expected at `F:\rm_aim_sim_ws`
- Optional: MSVC, to compile the embedded UI code for the 0x0301 preview
- Optional: Chrome and Playwright for end-to-end tests
- For real use: wired RJ45 link to the official client's MQTT server at `192.168.12.1:3333`, and UDP port 3334

## Build and run

1. Without hardware: `cd tools\operator_package`, then `Start.bat -Mode rmu-mock`. This starts local MQTT on port 3343, synthetic referee data and a test image.
2. Open `http://127.0.0.1:5002/` to view the HUD, send commands and check their replies.
3. With the Godot simulator: read `tools/rm_aim_sim/README.md`, then run `run_sim_rmu.bat` in `tools\operator_package`. Keep the simulator window visible, because Godot stops rendering when it is minimized or covered.
4. Simulation options: `-NoOpen`, `-NoWeb`, `-CustomSize none` (turns off 0x0310 video), `-Fps 30 -Kbps 6000` (port 3334 video), `-CustomSize 384x288 -CustomFps 15` (0x0310 video).
5. Real referee system on Windows: `powershell -ExecutionPolicy Bypass -File .\run_operator.ps1 -Mode rmu`. On Linux: `./run_operator.sh`. The MQTT client ID must be the ID of the connected robot. Only receive data at first and check the HUD.
6. Preview 0x0301 UI: `python tools/ui0301_host/build.py`, then `python tools/ui0301_preview.py tools/ui0301_host/out/frames.bin -o ui.png`.
7. Unit tests (34): `cd tools`, then `python -m unittest test_rmu_protocol test_ui0301_preview`.
8. Browser tests (36): start the mock on port 3343 and the terminal on port 5012, then run `python e2e_rmu.py` in `tools`.

## Where things are

| Path | What is there |
|---|---|
| `tools/rmu_protocol/` | Client core: MQTT link, video receivers, 0x0310 codec, mock referee and simulator adapter; its README has the topic table |
| `tools/operator_web.py` | Terminal server: HTTP on port 5002 and the `/api/rmu/*` routes |
| `tools/operator_ui.html` | Single-page front end: HUD, map, command panel, keyboard and mouse control |
| `tools/operator_package/` | Launch scripts and configuration |
| `tools/ui0301_host/` | PC build harness for the embedded team's `UI_print.c` |
| `tools/ui0301_preview.py` | Decodes, checks and draws 0x0301 UI frames; also accepts raw captured UART6 bytes |
| `tools/rm_aim_sim/` | Auto-aim benchmark, tuning and Godot simulator setup |
| `tools/rmu_field_map.py` | Makes the tactical map image from `assets/GROUND.glb` |
| `tools/e2e_rmu.py` | Playwright browser tests |
| `docs/rmu_client_dev.md` | Developer handover: running, data flow, file map, 0x0310 details |
| `docs/custom_client_plan_20261026.md` | Current state, next steps and problems found in the embedded UI library |
| [`src/`](https://github.com/xq395/bevy_robomaster_simulator/tree/main/src) | Original Bevy simulator, Daedalus; more of it is in `crates/` and `assets/` |

## Good to know

- Not tested on a real referee system. The `RadarInfoToClient` field layout is a guess because the manual gives no field numbers. Map click units, some mode/type fields, mouse scaling and real 1080p60 decoding also need checks.
- The client subscribes to 25 downlink topics and sends keyboard and mouse data at 75 Hz. It checks within 3 s if each command took effect. The protocol file `rm_custom_client.proto` was written from manual V2.0.0, chapter 2.
- 0x0310 video uses H.264 in 300 B blocks at 50 Hz, about 15 KB/s. At 384x288 and 15 fps, 96% of frames still displayed with 2% block loss. The robot side is missing: you must send the blocks over the robot's serial port.
- The 0x0301 tool only previews and checks UI frames on a PC. It does not send them; that is the job of the robot's main controller, and this UI has not run on a robot.
- The author found faults in the embedded UI library: the direct draw and delete functions send nothing, and refreshed strings are cut to 3 characters on the board. Check your own code if it uses the same library.
- Auto-aim results in simulation, about 120 shots per run, +/-8 points: 78.8% hits with simulator state and ideal corners, about 66% with images and ideal corners, 44 to 56% with images and the rp0526 detector.
- The simulated image path needs a prediction horizon of about 0.30 s. The README blames mainly the transfer of 6 MB raw frames through temporary files.
- MQTT has no account or TLS, as the 2026 protocol specifies, so keep it on a dedicated match network. The mock binds only to `127.0.0.1`.
- License is AGPL-3.0. The README gives no Python dependency install steps and no build steps for the Bevy simulator, only `run_daedalus.bat`. The repository name is historical; the client is now the main part.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
