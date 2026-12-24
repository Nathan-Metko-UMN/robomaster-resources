# Storm RM Client: PyQt5 custom operator client, Storm Team, 2026 season

<!-- source: https://github.com/futang0416/Storm_RM_Client -->
<!-- section: embedded/referee-ui -->
<!-- about: Python and PyQt5 operator client for the 2026 season by Storm Team, with a status HUD, HEVC and H.264 video, an interactive map, and keyboard and mouse control over MQTT. -->

Desktop operator client in Python and PyQt5 by Storm Team for the RoboMaster 2026 season. It shows robot status on a HUD, plays the video link, and sends keyboard, mouse, map-click and configuration commands. The README does not say whether it was used in a match.

[Repository](https://github.com/futang0416/Storm_RM_Client) · Python · Storm (University of Emergency Management) · 2026 · license: not stated · last change 2026-06-17

## What you need

- Python 3.8 or later
- PyQt5 (user interface)
- paho-mqtt (MQTT link)
- protobuf (message encoding)
- av, the PyAV package (video decoding)
- numpy
- Network access to the address set as `SERVER_IP` in `config.py`, which the README describes as the robot's main controller

## Build and run

1. Clone the repository and open its root folder.
2. Install the dependencies: `pip install -r requirements.txt`
3. Check `config.py`. Defaults: `SERVER_IP = "192.168.12.1"`, `MQTT_PORT = 3333`, `UDP_PORT = 3334`, `VIDEO_WIDTH = 1280`, `VIDEO_HEIGHT = 720`. Change IP and ports to match your network.
4. Start the client from the root folder: `python main.py`
5. While it runs, open the configuration panel to switch robot ID, set chassis and shooter performance modes (for example power first or health first), or send custom bytes. The README does not say how to open the panel.

## Where things are

| Path | What is there |
|---|---|
| [`config.py`](https://github.com/futang0416/Storm_RM_Client/blob/new/config.py) | Network addresses, ports, video size and visual constants |
| [`main.py`](https://github.com/futang0416/Storm_RM_Client/blob/new/main.py) | Entry point; also handles high-DPI scaling and process priority |
| [`robomaster.proto`](https://github.com/futang0416/Storm_RM_Client/blob/new/robomaster.proto) | Message definitions for both directions of the link |
| [`robomaster_pb2.py`](https://github.com/futang0416/Storm_RM_Client/blob/new/robomaster_pb2.py) | Python code compiled from the .proto file |
| `core/robot_comm.py` | Sending, receiving and dispatching messages |
| `core/robot_state.py` | Data model for live robot state |
| `core/video_stream.py` | Video decoding and frame buffering |
| `ui/main_window_paint.py` | Main HUD drawing |
| `ui/hud_panels.py` | HUD panels, menus and status cards |
| `ui/main_window_input.py` | Keyboard and mouse capture |
| `ui/in_game_config_dialog.py` | Runtime configuration panel |
| `ui/widgets/` | Custom widgets, including the interactive map `big_map.py` |

## Good to know

- Two video paths: the main video link arrives as HEVC over UDP, and an auxiliary H.264 stream is carried over the same MQTT link used for messages.
- Status shown includes health, projectile count, economy, barrel heat, chassis energy, chassis power limit, performance mode and tactical module state.
- WASD and other keys, mouse movement and clicks are packed into `KeyboardMouseControl` messages and sent to the robot over MQTT.
- The map view draws on `map.png` and sends clicked points live. The README does not explain how map coordinates are calibrated, and does not mention the second image, `map1.png`.
- The license is unclear. The README names MIT or an internal team agreement and asks readers not to leak the core protocol, its license link goes to a Google search, and no license file is listed. Ask the team before reuse.
- The README gives no latency or frame rate figures, no test results, no screenshots and no troubleshooting section, so the low-latency claim is unsupported.
- The README does not mention a simulator or recorded data for trying the client without a robot.
- The file list also has an extra Python script whose Chinese name means environment installation. The README does not describe it.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
