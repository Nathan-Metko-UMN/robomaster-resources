# mas_selfclient: custom operator client and referee simulator, MAS (HEBUT), season 2026

<!-- source: https://github.com/HebutMas/mas_selfclient -->
<!-- section: embedded/referee-ui -->
<!-- about: Qt6 custom operator client with a full-screen HUD and a local referee system simulator for the 2026 V2.0.0 protocol, for Linux and Windows, by Mas robot (Hebei University of Technology). -->

A Qt6 desktop client that shows the operator a full-screen HUD over the UDP video stream, plus a local referee system simulator for testing without official hardware. Built by MAS, Hebei University of Technology, on the official 2026 V2.0.0 protocol. The README does not say whether it has been used in a match.

[Repository](https://github.com/HebutMas/mas_selfclient) · C++ · Mas robot (Hebei University of Technology) · 2026 · license: not stated · last change 2026-10-01

## What you need

- Linux (checked by the authors on Fedora 44) or Windows, x86_64
- C++17 compiler; the Windows CI build uses MSYS2/MinGW-w64
- CMake 3.21 or newer, and Ninja
- Qt 6.11.2, looked up by default in `~/Qt/6.11.2/gcc_64`
- protobuf (libprotobuf 3.19.6)
- Eclipse Paho C++ (MQTT) and mosquitto
- FFmpeg, built statically with the project; ffnvcodec for NVDEC
- Optional: GPU with VAAPI or NVDEC for hardware video decoding

## Build and run

1. Install Qt 6.11.2, CMake and Ninja.
2. From the repository root, run `./scripts/deps.sh`. It downloads a prebuilt dependency package, checks its sha256 and unpacks it to `deps/`.
3. Configure the client: `cmake -S client -B client/build -G Ninja -DCMAKE_BUILD_TYPE=Release`, then build it: `cmake --build client/build`
4. Configure the simulator: `cmake -S simulator -B simulator/build -G Ninja -DCMAKE_BUILD_TYPE=Release`, then build it: `cmake --build simulator/build`
5. Start the simulator: `./simulator/run-local-sim.sh`
6. Start the client: `./client/build/rm_client`
7. For local testing use the simulator profile: MQTT `127.0.0.1:1883`, video on UDP port `3334`.
8. For the real referee system use its profile: MQTT `192.168.12.1:3333`, video on UDP port `3334`, client computer IP `192.168.12.2`.

## Where things are

| Path | What is there |
|---|---|
| `proto/robomaster.proto` | Message definitions for the official 2026 V2.0.0 protocol, shared by both programs |
| [`client/`](https://github.com/HebutMas/mas_selfclient/tree/main/client) | Operator client (Qt6 Widgets), builds `rm_client` |
| [`simulator/`](https://github.com/HebutMas/mas_selfclient/tree/main/simulator) | Referee system simulator (Qt6 Core), builds `rm_simulator` |
| `simulator/run-local-sim.sh` | Script that starts the simulator locally |
| [`common/`](https://github.com/HebutMas/mas_selfclient/tree/main/common) | Source folder outside the client and simulator; the README does not describe its contents |
| `cmake/RmDeps.cmake` | Dependency lookup and the protobuf and Paho integration |
| `scripts/deps.sh` | Downloads the prebuilt dependencies, or builds them from source with `--pack` |
| `scripts/deps.lock` | Locked dependency versions, package tag and checksums |
| [`packaging/`](https://github.com/HebutMas/mas_selfclient/tree/main/packaging) | Scripts for the Linux AppImage and the Windows NSIS installer |
| `.github/workflows/build.yml` | CI that builds both platforms and publishes releases |
| [`AGENTS.md`](https://github.com/HebutMas/mas_selfclient/blob/main/AGENTS.md) | Listed at the top level; its text was not available for this note |

## Good to know

- No license is stated, so ask the team before reusing the code. The bundled `ffmpeg` command-line tool is a GPL build that includes libx265.
- The protocol file targets the 2026 V2.0.0 version. For another season, compare `proto/robomaster.proto` with the current official protocol first.
- If hardware decoding through VAAPI or NVDEC fails, the client switches to software decoding automatically.
- The simulator can import a local video: it calls `ffmpeg` to convert the file to HEVC. It looks beside the program first, then in the system `PATH`.
- If the dependency package is missing or cannot be downloaded, `deps.sh` builds from source, which is slow and needs internet and a toolchain. A sha256 mismatch stops the script.
- CI is set up to publish an AppImage for Linux and an installer for Windows, neither needing Qt installed. Check the Releases page; this note did not confirm that any files are there.
- The README gives no HUD feature list, screenshots, latency figures or match results. It also does not explain how to switch between the two connection profiles.
- The README names two reference projects: `RM26_Client` (Fudan University, EGA) for the protocol and simulator, and `ACE_RM26_CustomClient` (Dongguan University of Technology, ACE) for the UI layout.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
