# RM2026 custom operator client in Python and Qt (protocol V1.3.1), team not known

<!-- source: https://github.com/ZEALHT001/robomaster-custom-client-2026 -->
<!-- section: embedded/referee-ui -->
<!-- about: Python and Qt operator client for RM2026 protocol V1.3.1 with MQTT control, UDP video, optional NVIDIA decoding and match panels; several topics are not connected. -->

A desktop program for the operator that replaces the standard client view: it receives robot video over UDP, exchanges MQTT/Protobuf messages with the server, and shows match panels. The author and team are not named. It is partly complete: 11 downlink topics and 5 uplink commands are not connected.

[Repository](https://github.com/ZEALHT001/robomaster-custom-client-2026) · Python · 2026 · license: AGPL-3.0 · last change 2026-05-21

## What you need

- Python 3.11+
- `uv` package manager
- Linux is the documented system; Ubuntu 24.04 / Debian 12+ may need `libxcb-cursor0`. A `start.bat` exists but is not described
- Optional: NVIDIA GPU, 20 series or later, driver 530.41.03 or later, for hardware decoding
- PyNvVideoCodec (NVDEC) for hardware decoding, in the `gpu` dependency group
- `grpcio-tools` to generate the Protobuf code
- Network access to the MQTT server and an open UDP port 3334

## Build and run

1. On Ubuntu 24.04 / Debian 12+, install the Qt dependency: `sudo apt-get update && sudo apt-get install -y libxcb-cursor0`
2. Install `uv`: `curl -LsSf https://astral.sh/uv/install.sh | sh`
3. Quick route: run `./start.sh`. It checks for an NVIDIA GPU, installs decoding packages if needed, compiles the protocol and creates a desktop shortcut.
4. Manual route: run `uv sync`, or `uv sync --group gpu` for NVIDIA hardware decoding
5. Generate the protocol code: `uv run python -m grpc_tools.protoc -Iproto --python_out=proto --pyi_out=proto proto/messages.proto`. If skipped, the program tries to generate it at startup.
6. Start it with `uv run python main.py`, then choose the server IP in the dialog. GPU decoding can be changed in the sidebar settings.
7. Optional tests: `uv sync --group dev`, then `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 uv run python -m pytest -q tests/test_video_pipeline.py`

## Where things are

| Path | What is there |
|---|---|
| [`main.py`](https://github.com/ZEALHT001/robomaster-custom-client-2026/blob/main/main.py) | Entry point: server IP selection and basic configuration |
| [`start.sh`](https://github.com/ZEALHT001/robomaster-custom-client-2026/blob/main/start.sh) | One-step setup and launch script |
| `proto/messages.proto` | Referee system protocol definition; its comments describe topics and fields |
| `services/mqtt_service.py` | MQTT communication, Protobuf message dispatch and state parsing |
| `services/video_service.py` | UDP reception, frame reassembly, frame selection and decoding backends |
| `ui/main_window.py` | Main window layout and signal routing |
| `ui/input_manager.py` | Key detection and mouse lock |
| `ui/widgets/` | Separate scalable interface panels |
| `core/app_types.py` | Data models, enums and key mapping |
| `utils/config.py` | Constants and default network settings |
| `utils/hw_accelerator_manager.py` | Detection of NVDEC hardware decoding |
| [`tests/`](https://github.com/ZEALHT001/robomaster-custom-client-2026/tree/main/tests) | Video, configuration and UI backend tests, plus an MQTT bridge script |

## Good to know

- Each UDP video packet starts with an 8-byte header: `frame_id` (2 bytes), `shard_id` (2), `frame_total_bytes` (4). The client reorders packets and drops frames that time out. It listens on `0.0.0.0:3334` by default.
- When frames pile up, the client decodes the newest keyframe first. Repeated decoding failures rebuild the decoder, and it can fall back to software decoding.
- Panels cover barrel heat, ammo, power, buffer energy, muzzle speed, shot count, revive requests, exchange, remote exchange and event notices. The layout scales from 720p to 4K.
- The robot ID is set automatically from the MQTT `RobotStaticStatus` message. Dart target status and `DartCommand` were connected recently.
- Downlink topics not connected: `Buff`, `PenaltyInfo`, `RobotInjuryStat`, `RuneStatusSync`, `SentryStatusSync`, `SentryCtrlResult`, `RobotPathPlanInfo`, `DeployModeStatusSync`, `AirSupportStatusSync`, `TechCoreMotionStateSync`, `CustomByteBlock` (50 Hz).
- Uplink commands not connected: `AssemblyCommand` (engineer), `HeroDeployModeEventCommand`, `RuneActivateCommand`, `SentryCtrlCommand` and `AirSupportCommand`. Teams that need these must add them.
- Fields not shown in the interface: match pause state, elapsed stage time, total damage for each side, out-of-combat countdown, robot Z position and the radar `is_high_light` flag.
- For a black video screen, the README advises checking that the firewall allows UDP port 3334, then switching GPU decoding off or on in the settings.
- License is AGPL-3.0. Compare `proto/messages.proto` with the protocol version your event uses. The README claims low latency but gives no measured figures and no record of use in a match.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
