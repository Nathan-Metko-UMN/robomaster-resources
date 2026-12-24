# info_relay: serial/CAN relay for vision and navigation programs, Navigator Vision Team

<!-- source: https://github.com/Navigator-Vision-Algorithm-Team/info_relay -->
<!-- section: embedded/drivers -->
<!-- about: C++ relay process that owns the serial or CAN link to the embedded controller and shares its data with vision and navigation programs through iceoryx2 v0.10.0. -->

A C++ process by Navigator Vision Team that alone owns the link to the embedded controller. It parses serial or CAN data, reconnects after link loss, publishes the data over iceoryx2 shared memory, and sends aim and navigation commands back. No robot type or season is stated.

[Repository](https://github.com/Navigator-Vision-Algorithm-Team/info_relay) · C++ · Navigator (Beijing Normal-Hong Kong Baptist University) · license: MIT · last change 2026-12-16

## What you need

- Ubuntu (version not stated)
- `build-essential`, `cmake`
- `libyaml-cpp-dev`, `libspdlog-dev`, `libfmt-dev`, `libeigen3-dev`
- iceoryx2 v0.10.0, installed system-wide
- Rust toolchain (cargo) to build iceoryx2
- Serial link, or a Linux SocketCAN interface such as `can0`
- Embedded controller firmware that speaks the repository's serial or CAN protocol

## Build and run

1. Install the apt packages: `sudo apt install build-essential cmake libyaml-cpp-dev libspdlog-dev libfmt-dev libeigen3-dev`
2. Get iceoryx2: `git clone --depth 1 --branch v0.10.0 https://github.com/eclipse-iceoryx/iceoryx2.git`
3. Build iceoryx2: `cmake -S iceoryx2 -B iceoryx2/build -DCMAKE_BUILD_TYPE=Release -DBUILD_EXAMPLES=OFF`, then `cmake --build iceoryx2/build --parallel`
4. Install iceoryx2: `sudo cmake --install iceoryx2/build --prefix /usr/local`
5. In the info_relay folder, build: `cmake -S . -B build -DCMAKE_BUILD_TYPE=Release`, then `cmake --build build --parallel`
6. Check shared memory with `./build/ipc_selftest`; it should print PASS.
7. Edit `configs/info_relay.yaml` for your link. For CAN, set the CAN IDs there and bring up the interface (e.g. `can0`) in Linux first.
8. Start it: `./build/info_relay configs/info_relay.yaml`. Without an argument it loads the same default file.

## Where things are

| Path | What is there |
|---|---|
| `configs/info_relay.yaml` | Default runtime configuration, including CAN IDs and log folder |
| `msg/relay_msgs.hpp` | Message structs shared with vision and navigation programs; read this first to integrate |
| [`src/`](https://github.com/Navigator-Vision-Algorithm-Team/info_relay/tree/master/src) | `relay.cpp/.hpp`: starts the link, sets up the iceoryx2 node, forwards and rate-limits data |
| `IO/inc/IO.hpp` | Interface template for a link type: init, open, read, write, close |
| `IO/inc/board.hpp` | Board class: framing, protocol parsing and state transfer |
| `IO/io_factory.cpp` | Creates the serial or CAN implementation from the configuration |
| `IO/serial/protocol/` | Serial CRC, frame layout and data structs |
| `IO/can/protocol/` | CAN CRC, frame layout and data structs |
| [`tools/`](https://github.com/Navigator-Vision-Algorithm-Team/info_relay/tree/master/tools) | Config loading, logging, paths, exit signals and the IPC self-test |
| [`main.cpp`](https://github.com/Navigator-Vision-Algorithm-Team/info_relay/blob/master/main.cpp) | Process entry point |
| [`docs/`](https://github.com/Navigator-Vision-Algorithm-Team/info_relay/tree/master/docs) | Design notes |
| `3rdparty/serial` | Third-party serial library |

## Good to know

- Published topics: `imu` 500 Hz, `chassis` 100 Hz, `health` 10 Hz, `robot` and `game` 1 Hz. Incoming command topics: `cmd_aim` and `cmd_nav`, at the sender's rate. The default topic prefix is `rm_vision`.
- Other programs must match `kSchemaVersion = 3` and its field meanings, or the link is treated as a contract mismatch. In this version `source_kind` means link type (0 serial, 1 CAN), and fake/replay sources were removed.
- It contains no ROS 2 node. A team using ROS 2 must write its own bridge to iceoryx2.
- It does no camera capture, target tracking, aiming or fire decisions; the vision side decides when to fire.
- It has no simulated controller, fake data or replay. The self-test checks only iceoryx2, so testing the full link needs a real controller or your own simulator.
- The CAN protocol splits data into 8-byte fragments. The README does not give the frame layouts; look in the two `protocol/` folders. Another robot's firmware must match them, or the parsing code must change.
- Logs go to `logs/` in the repository by default; change this with `log_dir` in the config. The repository root comes from `INFO_RELAY_HOME`, then the executable's folder (its parent if in `build/`), then the current directory with a warning.
- The team's own code is MIT licensed. `3rdparty/serial` keeps its upstream copyright and license.
- The README gives no measured latency, test results, supported controller board or matching firmware link. The repository was created 2026-11-16 and last changed 2026-12-16.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
