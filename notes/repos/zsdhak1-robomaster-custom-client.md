# WOD Client: Flutter custom client and match monitor for RMUC 2026 (team not stated)

<!-- source: https://github.com/Zsdhak1/robomaster-custom-client -->
<!-- section: embedded/referee-ui -->
<!-- about: Flutter app for the RMUC 2026 custom client link: live match data over MQTT, HEVC and custom H.264 video, JSON recording, replay, log merging and GitHub sync. -->

Desktop and Android app that connects to the official RoboMaster 2026 custom client link. It shows live match data and two video feeds, records matches to JSON, replays them, and merges logs from several robots. Built as a team-internal tool; the README does not name the team.

[Repository](https://github.com/Zsdhak1/robomaster-custom-client) · Dart · 2026 · license: not stated · last change 2026-08-14

## What you need

- Flutter SDK 3.44.0 or newer (Dart 3.12.1 or newer)
- `protoc` (Protocol Buffers compiler)
- `protoc-gen-dart`, installed with `dart pub global activate protoc_plugin`
- Android SDK, or the Linux desktop build dependencies
- Linux runtime: `libmpv.so.2` (package `libmpv2`), bundled in release packages from v0.0.2
- Video decoder backends: `media_kit`, `fvp` or `ffplay`
- Network link to the MQTT server at 192.168.12.1:3333, with the client at 192.168.12.2 (defaults)

## Build and run

1. Install dependencies: `flutter pub get`
2. Generate the Protobuf classes: `make proto` on Linux or macOS, `./build.ps1` in Windows PowerShell
3. Run on Android with `flutter run`, or on Linux desktop with `flutter run -d linux`. For another device, list them with `flutter devices`, then use `flutter run -d <device-id>`
4. Prebuilt Linux package: extract `wod-client-linux.tar.gz` and start `./wod_client.sh`, which loads the bundled libraries first. On Ubuntu 22.04 use `wod-client-linux-ubuntu2204.tar.gz`
5. On the login page choose the red or blue robot identity, or enter offline mode
6. In settings, choose the export folder, the MQTT topics to subscribe to and record, and the video decoder
7. For remote sync, set your own GitHub repository, branch, record folder and access token in settings
8. Check the code with `flutter analyze` and `flutter test`

## Where things are

| Path | What is there |
|---|---|
| [`protos/`](https://github.com/Zsdhak1/robomaster-custom-client/tree/master/protos) | Protocol definitions; `robomaster_custom_client.proto` defines the custom client messages |
| `lib/services/` | MQTT, UDP, TCP bridge and ffplay decoder services |
| `lib/core/video/` | HEVC frame reassembler and video frame model |
| `lib/core/constants/` | Protocol constants, strings and the MQTT topic registry |
| `lib/features/custom_video/` | Custom H.264 video link over 0x0310 |
| `lib/features/dashboard/` | Live monitor, game state aggregation, charts and event timeline |
| `lib/features/data_export/` | Record export and import, merging, replay and remote records |
| `lib/core/sync/` | Remote sync interface and its GitHub implementation |
| [`test/`](https://github.com/Zsdhak1/robomaster-custom-client/tree/master/test) | Unit and widget tests, including frame reassembly, TCP bridge, game state and record merging |
| [`feature_spec.md`](https://github.com/Zsdhak1/robomaster-custom-client/blob/master/feature_spec.md) | Feature specification and development progress |
| `.github/workflows/` | GitHub Actions builds and releases for Android, Windows and Linux |
| [`AGENTS.md`](https://github.com/Zsdhak1/robomaster-custom-client/blob/master/AGENTS.md) | Development rules for AI coding tools and a self-audit checklist |

## Good to know

- UDP 3334 carries HEVC. Each payload starts with 8 big-endian bytes: `frame_id` (2), `packet_id` (2), `frame_size` (4). Fragments are joined in `packet_id` order and an AnnexB start code is added.
- Incomplete video frames are dropped after 1000 ms, and the buffer holds at most 64 frames. Complete frames go to the decoder through a local TCP bridge on 127.0.0.1.
- The second video feed is H.264 in `CustomByteBlock` messages (0x0310) carried over MQTT. The app wraps it in MPEG-TS and can overlay a crosshair. The README does not describe the robot-side sender.
- MQTT messages are Protobuf, not JSON. Unknown topics are logged as raw bytes and do not interrupt the data flow.
- Security: the README says a GitHub access token is built in for team use and warns against publishing binaries. Replace the token and the default sync repository `Zsdhak1/custom-client-sync` before using sync.
- Linux packages built on Ubuntu 24.04 may not run on 22.04 because of the glibc version. The reverse usually works.
- No license file is listed. The README calls the project an internal team tool and says the official protocol belongs to the RoboMaster organizers. Ask the author about reuse.
- The README gives no measured video latency or match results, and its screenshot section is only a placeholder.
- The repository includes the official 2026 communication protocol PDF, V1.3.1 (2026-05-19). For a later season, check the protocol constants and `.proto` files against the current version.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
