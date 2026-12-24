# Daedalus: RoboMaster vision simulator in Rust/Bevy, third-party compatibility edit

<!-- source: https://github.com/masakaza/bevy_robomaster_simulator_with_codex -->
<!-- section: autonomy/simulation -->
<!-- about: Rust/Bevy simulator for testing RoboMaster auto-aim over ROS2 or Talos shared memory; a Codex-assisted compatibility edit of the Actor&Thinker original. -->

Simulator for testing auto-aim before a match. It renders power runes, outposts, armor plates, infantry and hero robots, sends images and poses over ROS2 (poses also over Talos shared memory), and takes gimbal commands back. Edited by masakaza from the Actor&Thinker team's project (Hebei University of Science and Technology).

[Repository](https://github.com/masakaza/bevy_robomaster_simulator_with_codex) · Rust · license: AGPL-3.0 · last change 2026-11-06

## What you need

- Rust toolchain with Cargo (version not stated)
- Bevy engine (version not stated in the README)
- ROS2, used through the r2r Rust bindings (distribution not stated)
- Talos IPC, the second channel, for the C++ talos-cpp side: github.com/Blackjack200/talos (README does not say if it can be left out)

## Build and run

1. In the project root, build the release version: `./cargo-wrapper.sh build --bin daedalus`. Add `--debug` or `--profile=<name>` for another profile.
2. Start it: `./target/release/daedalus`. It searches upward from the executable or current directory for a folder holding both `config.toml` and `assets/`.
3. ROS2 input for your auto-aim: subscribe to `/image_raw` (or `image_compressed`), `/camera_info`, `/tf`, `/gimbal_pose`, `/odom_pose` and `/camera_pose`.
4. ROS2 output from your auto-aim: publish gimbal commands to `/armor_solver/cmd_gimbal`. F5 turns the auto-aim subscription on or off.
5. Talos channel: read the `odom`, `gimbal`, `muzzle` and `camera` poses from shared memory and send `gimbal_cmd`, which includes fire advice. The README lists no images on this channel.
6. Drive your infantry: WASD moves, Q/E rotates the chassis, arrow keys turn the gimbal, Space fires.
7. Drive a dummy robot: IJKL moves, U/O rotates the chassis, F/V/C/B turns the gimbal, Tab switches to the next dummy.
8. F3 switches between free, first-person and third-person view. In free view, WASD plus N/J moves and mouse drag turns. F2 takes a screenshot, F4 toggles debug information.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/masakaza/bevy_robomaster_simulator_with_codex/blob/main/README.md) | Features, build commands, topic names and key bindings (Chinese) |
| [`config.toml`](https://github.com/masakaza/bevy_robomaster_simulator_with_codex/blob/main/config.toml) | Configuration file the program looks for at startup |
| [`cargo-wrapper.sh`](https://github.com/masakaza/bevy_robomaster_simulator_with_codex/blob/main/cargo-wrapper.sh) | Build script; uses the release profile by default |
| [`src/`](https://github.com/masakaza/bevy_robomaster_simulator_with_codex/tree/main/src) | Main Rust source folder |
| [`crates/`](https://github.com/masakaza/bevy_robomaster_simulator_with_codex/tree/main/crates) | Additional Rust crates |
| [`rm_interfaces/`](https://github.com/masakaza/bevy_robomaster_simulator_with_codex/tree/main/rm_interfaces) | Interface folder, by its name the RoboMaster ROS2 message definitions |
| [`assets/`](https://github.com/masakaza/bevy_robomaster_simulator_with_codex/tree/main/assets) | Models and other files loaded at run time |
| [`third_party/`](https://github.com/masakaza/bevy_robomaster_simulator_with_codex/tree/main/third_party) | Bundled third-party code |
| [`Cargo.toml`](https://github.com/masakaza/bevy_robomaster_simulator_with_codex/blob/main/Cargo.toml) | Rust dependencies and their versions |

## Good to know

- The README says code was changed so the program runs in more environments, but does not list the changes. The GitHub description says Codex was used for them.
- The original is github.com/Blackjack200/bevy_robomaster_simulator by Blackjack200. Compare the two before choosing; this copy has 0 stars and was last changed 2026-11-06, three days after it was created.
- Listed as done: large and small power rune activation, outpost and its armor states, all large and small armor plate patterns in both light colors, infantry with 17 mm projectiles, and hero.
- Listed as planned: trajectory simulation with hit-point validation, exposure, white balance and distortion, varied lighting, and cooperation between infantry, hero and sentry.
- Because those are only planned, do not rely on it yet to validate ballistic compensation or robustness to camera settings and lighting.
- The README gives no operating system, ROS2 distribution, Rust version, GPU requirement or dependency install steps. The build script is a shell script.
- The README claims high frame rate and strict time consistency but gives no measured frame rate or latency.
- License is AGPL-3.0. Read its source-sharing terms before distributing a modified version or offering one over a network.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
