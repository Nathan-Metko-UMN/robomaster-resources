# Daedalus: Bevy auto-aim simulator, modified copy with Windows-to-Linux networking

<!-- source: https://github.com/Z1396/New_bevy_robomaster_simulator-master -->
<!-- section: autonomy/simulation -->
<!-- about: Rust and Bevy simulator for testing auto-aim over ROS 2 or Talos IPC, with a guide for running the simulator on Windows and vision on a Linux NUC. -->

Rust and Bevy simulator that tests RoboMaster auto-aim against simulated infantry and hero robots, outposts and power runes. Written by Blackjack200 of team Actor&Thinker. This copy by Z1396 documents running the simulator on a Windows laptop and vision on a Linux NUC.

[Repository](https://github.com/Z1396/New_bevy_robomaster_simulator-master) · Rust · license: AGPL-3.0 · last change 2026-12-09

## What you need

- Rust toolchain with cargo (version not stated)
- Bevy engine (version not stated in the README; see Cargo.toml)
- ROS 2 through the r2r crate, for the ROS 2 interface (distribution not stated)
- Talos vision software, for the Talos IPC interface
- Two-machine setup: Windows laptop for the simulator, Linux NUC for vision, same local network
- talos_ipc_bridge running on the NUC
- Free ports on the NUC: UDP 9571 and TCP 9572 (the author found an IDE occupying 9572)
- Python, for the link probe script

## Build and run

1. Find both IP addresses (`ip a` on the NUC, `ipconfig` on Windows) and check that Windows can `ping` the NUC.
2. On the NUC, start `talos_ipc_bridge` first. Check with `sudo ss -lntup | grep -E '9571|9572'` that UDP 9571 and TCP 9572 are listening.
3. On Windows, as administrator, add a firewall rule that allows inbound UDP for `daedalus.exe`. Gimbal commands come back on a random port.
4. In PowerShell, set `$env:TALOS_IPC_REMOTE = "<NUC IP>"`. The default is `192.168.2.200`.
5. Start with `cargo run --release`. The log should show `talos ipc: net mode ->` with your NUC IP, then `image stream connected`.
6. Press F5 to turn on the auto-aim subscription; without it the gimbal ignores commands. F3 changes the view, F4 shows debug information, Tab switches the active dummy robot.
7. To test without a bridge, run `python3 tools/talos_bridge_probe.py --send-gimbal-cmd` and point `TALOS_IPC_REMOTE` at that machine. For one machine, add `--host <real network card IP>`.
8. For Talos on the same Linux machine, set `export TALOS_IPC=shm` before `cargo run --release` to use shared memory.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Z1396/New_bevy_robomaster_simulator-master/blob/main/README.md) | Features, topics, key bindings, network setup, troubleshooting table and packet types (Chinese) |
| [`src/`](https://github.com/Z1396/New_bevy_robomaster_simulator-master/tree/main/src) | Simulator source code |
| [`crates/`](https://github.com/Z1396/New_bevy_robomaster_simulator-master/tree/main/crates) | Additional Rust crates of the project |
| `tools/talos_bridge_probe.py` | Script that stands in for the bridge, reports received images and poses, and can send a gimbal command |
| [`config.toml`](https://github.com/Z1396/New_bevy_robomaster_simulator-master/blob/main/config.toml) | Configuration file; its options are not described in the README |
| [`Cargo.toml`](https://github.com/Z1396/New_bevy_robomaster_simulator-master/blob/main/Cargo.toml) | Rust dependencies and build features |
| [`assets/`](https://github.com/Z1396/New_bevy_robomaster_simulator-master/tree/main/assets) | Simulator assets |
| [`docs/`](https://github.com/Z1396/New_bevy_robomaster_simulator-master/tree/main/docs) | Documentation; contents not described in the README |

## Good to know

- The bridge must reply to the source address of the simulator's UDP packets, not to port 9571. The simulator listens on a random port. The symptom of this error is good images but a gimbal that never moves.
- Images are 1440x1080 JPEG at quality 80, about 61 KB each, over TCP. Poses go over UDP. Pair them by `frame_seq` using the image sync packet (type 9). Pairing the latest of each adds about 33 ms of error if two frames are skipped at 60 fps.
- The author's single-machine test received 3436 frames at 110.6 fps, with 15 skipped sequence numbers and no corrupt frames. No two-machine results are given.
- Start it with `cargo run`, not by opening the exe. Bevy is dynamically linked, and only `cargo run` sets the DLL search paths.
- If red and blue are swapped, the color order in Talos and in the simulator does not match. Check `RGB2BGR` in Talos `IpcInput` and `IMAGE_ENCODE_FORMAT` in `net_ipc.rs`.
- ROS 2 mode publishes `/image_raw`, `/camera_info`, `/tf` and pose topics, and subscribes to `/armor_solver/cmd_gimbal`. The README gives no ROS 2 build or launch steps.
- Not done yet: custom camera extrinsics in ROS 2, trajectory and impact validation, exposure, white balance and distortion simulation, varied lighting, and multi-robot simulation with sentry.
- The README does not say where to get `talos_ipc_bridge` or how to build it. It gives the packet types, header sizes and byte order, but not the full struct layouts.
- License is AGPL-3.0. The README does not list what this copy changed from the original, so compare it with Blackjack200's version before choosing one.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
