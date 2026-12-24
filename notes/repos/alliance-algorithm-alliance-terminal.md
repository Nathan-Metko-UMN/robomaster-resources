# Alliance Terminal: custom client over MQTT, in development (Alliance, NJUST, 2027)

<!-- source: https://github.com/Alliance-Algorithm/Alliance-Terminal -->
<!-- section: embedded/referee-ui -->
<!-- about: C++ operator client that links the RMCS robot framework to the referee system over 32 MQTT topics, with recording and simulators; video display is not built yet. -->

Operator-side client for the RoboMaster custom terminal by Alliance (Nanjing University of Science and Technology). It passes control data from the team's RMCS robot framework to the referee system over MQTT, and records it. The communication process runs; HEVC video display is not built yet.

[Repository](https://github.com/Alliance-Algorithm/Alliance-Terminal) · C++ · Alliance (Nanjing University of Science and Technology) · 2027 · license: GPL-3.0 (src), Apache-2.0 (proto, libs, tools), CC BY 4.0 (docs) · last change 2026-12-22

## What you need

- Ubuntu 24.04, natively or as the supplied Docker image
- GCC 13, CMake 3.28, Ninja, protobuf 3.21
- Paho MQTT C library, spdlog, zstd, toml++, GoogleTest
- Mosquitto broker for local tests
- Qt 6.4+, GStreamer 1.24+ and VA-API for the frontend
- GPU with /dev/dri for hardware video decoding
- RMCS with the separate rmcs_terminal_bridge ROS2 package for real robot data

## Build and run

1. Build the development image: `./docker/build.sh dev`. If the Ubuntu servers are unreachable, set `APT_MIRROR`.
2. Enter the container: `./docker/dev-shell.sh`, or use Reopen in Container in VS Code. Add `--gui` for windows and `--gpu` to require a hardware decoding device.
3. Build and test: `cmake --preset dev && cmake --build --preset dev && ctest --preset dev`. Use `cmake --preset release` for latency measurements.
4. Try the full chain without a robot: `./docker/dev-shell.sh -- bash -lc './scripts/sim-demo.sh --duration 10'`. It starts the broker, both simulators and `teleop-node`, then checks the recordings.
5. Copy `packaging/config/node.toml.example` to `~/.config/teleop/node.toml` and edit it.
6. Run in the foreground: `./build/dev/src/node/teleop-node --config ~/.config/teleop/node.toml`.
7. For a permanent install, copy the binary to `~/.local/bin/` and `packaging/systemd/teleop-node.service` to `~/.config/systemd/user/`, then run `systemctl --user daemon-reload` and `systemctl --user enable --now teleop-node`.
8. Check the link to a real bridge with `./build/dev/tools/ipc_probe/ipc-probe --socket ~/.local/state/teleop/run/rmcs/control.sock --peer-uid 0 --duration 60 --down-hz 50 --stats`.

## Where things are

| Path | What is there |
|---|---|
| `docs/custom-terminal-protocol.md` | The team's write-up of the 32 official MQTT topics, with field definitions |
| `docs/teleop-client-architecture.md` | Processes, links, recording, reliability and design decisions |
| `docs/ipc-protocol.md` | Frame format between the RMCS bridge and the communication process |
| `docs/teleop-client-implementation-plan.md` | Work stages, acceptance criteria and current progress |
| `docs/latency-test-report.md` | Latency method and results, including CPU pinning comparison |
| [`proto/`](https://github.com/Alliance-Algorithm/Alliance-Terminal/tree/main/proto) | Protobuf transcription of the official protocol |
| [`libs/`](https://github.com/Alliance-Algorithm/Alliance-Terminal/tree/main/libs) | Reusable header libraries `rm_proto` and `teleop_ipc` |
| [`src/`](https://github.com/Alliance-Algorithm/Alliance-Terminal/tree/main/src) | Communication process and frontend source |
| [`tools/`](https://github.com/Alliance-Algorithm/Alliance-Terminal/tree/main/tools) | Referee system simulator, fake bridge, link probe, latency plotter and recording checker |
| `scripts/sim-demo.sh` | One-command demo of the full simulated chain |
| [`packaging/`](https://github.com/Alliance-Algorithm/Alliance-Terminal/tree/main/packaging) | systemd unit and example configuration |
| [`docker/`](https://github.com/Alliance-Algorithm/Alliance-Terminal/tree/main/docker) | Development image and helper scripts |

## Good to know

- Two processes: `teleop-node` holds the only RMCS and MQTT connections, and `teleop-client` is the frontend. A frontend crash does not stop control forwarding or data recording; systemd restarts the node if it fails.
- Control data goes up at 75 Hz (60 bytes maximum) and comes down at 50 Hz (300 bytes maximum). State data keeps only the newest value, so congestion overwrites old data instead of queuing it.
- MQTT 3.1.1 with 9 uplink and 23 downlink topics, raw protobuf, QoS 1 at most. The client ID is the robot number. Custom topic names are not allowed.
- Reported latency baseline for the RMCS link without CPU pinning: p50 0.137 ms, p99 0.282 ms, p99.9 0.452 ms. Pinning made the slowest cases worse. This does not cover video.
- For the frontend, only the development environment is reported complete. Video is next: 1080p60 HEVC on UDP port 3334, in fragments of up to 1392 bytes with an 8-byte header and no retransmission. The simulators do not send video.
- RMCS runtime integration is on hold because runtime control and the downstream consumers in RMCS are unfinished. Results so far do not show complete operation on a robot.
- The client does no safety checks and does not change payloads. Control laws, safety and emergency stop belong to RMCS. A team without RMCS must write its own socket server that follows `docs/ipc-protocol.md`.
- The referee simulator sends 23 downlink topics but receives only 8 of 9 uplink topics; `KeyboardMouseControl` is not implemented in it.
- Licenses differ by folder: `src/` is GPL-3.0-or-later; `proto/`, `libs/`, `tools/` and `docker/` are Apache-2.0; `docs/` is CC-BY-4.0. The README has only a short English summary.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
