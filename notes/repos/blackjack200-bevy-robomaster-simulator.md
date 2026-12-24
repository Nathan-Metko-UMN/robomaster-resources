# Daedalus: Bevy simulator for testing auto-aim, Actor&Thinker, season 2026

<!-- source: https://github.com/Blackjack200/bevy_robomaster_simulator -->
<!-- section: autonomy/simulation -->
<!-- about: Rust and Bevy simulator that sends camera images and poses to auto-aim code over ROS2 or Talos shared memory and takes gimbal commands back; no build guide. -->

Desktop simulator that renders RoboMaster targets and moving infantry and hero robots so vision code can be tested before a match. It sends camera images and poses out and takes gimbal commands back. Written by Blackjack200 of team Actor&Thinker (Hebei University of Science and Technology). The README lists this loop as done; other features are only planned.

[Repository](https://github.com/Blackjack200/bevy_robomaster_simulator) · Rust · Actor Thinker (Hebei University of Science and Technology) · 2026 · license: AGPL-3.0 · last change 2026-10-24 · **[Code tour](../code-tours/blackjack200-bevy-robomaster-simulator.md)**

## What you need

- Rust toolchain (version not stated in the README)
- Bevy game engine (version not stated in the README)
- ROS2 through the r2r Rust bindings, for the ROS2 interface (distribution not stated)
- Talos (github.com/Blackjack200/talos), for the shared memory interface

## Build and run

1. The README gives no build or launch commands. Start from `Cargo.toml`, `cargo-wrapper.sh` and `config.toml`. The library index says the ROS2 link is a build feature named `ros2`.
2. Connect auto-aim over ROS2: read `/image_raw` or `image_compressed`, `/camera_info`, `/tf`, `/gimbal_pose`, `/odom_pose` and `/camera_pose`; publish gimbal commands to `/armor_solver/cmd_gimbal`.
3. Or connect over Talos shared memory: read the poses `odom`, `gimbal`, `muzzle` and `camera`; send `gimbal_cmd`, which also carries the fire suggestion.
4. Drive your own infantry: `W` `A` `S` `D` to move, `Q` `E` to rotate the chassis, arrow keys for the gimbal, `Space` to fire.
5. Drive the dummy infantry: `I` `J` `K` `L` to move, `U` `O` to rotate the chassis, `F` `V` `C` `B` for the gimbal. `Tab` switches between dummies.
6. Press `F5` to turn the auto-aim command subscription on or off, `F3` to change between free, first-person and third-person view, `F4` for debug information, `F2` for a screenshot.
7. In free view, move the camera with `W` `A` `S` `D` plus `N` `J`, and drag the mouse to look around.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Blackjack200/bevy_robomaster_simulator/blob/master/README.md) | Feature list, ROS2 topics, Talos interface, key bindings and roadmap, in Chinese |
| [`Cargo.toml`](https://github.com/Blackjack200/bevy_robomaster_simulator/blob/master/Cargo.toml) | Rust package manifest; check here for dependency versions and build features |
| [`cargo-wrapper.sh`](https://github.com/Blackjack200/bevy_robomaster_simulator/blob/master/cargo-wrapper.sh) | Shell script, by its name a wrapper around cargo; not explained in the README |
| [`config.toml`](https://github.com/Blackjack200/bevy_robomaster_simulator/blob/master/config.toml) | Configuration file; its settings are not described in the README |
| [`src/`](https://github.com/Blackjack200/bevy_robomaster_simulator/tree/master/src) | Main Rust source |
| [`crates/`](https://github.com/Blackjack200/bevy_robomaster_simulator/tree/master/crates) | Additional Rust crates |
| [`rm_interfaces/`](https://github.com/Blackjack200/bevy_robomaster_simulator/tree/master/rm_interfaces) | By its name, the RoboMaster ROS2 message definitions |
| [`assets/`](https://github.com/Blackjack200/bevy_robomaster_simulator/tree/master/assets) | Simulator assets |
| [`third_party/`](https://github.com/Blackjack200/bevy_robomaster_simulator/tree/master/third_party) | Third-party code |
| [`demo.png`](https://github.com/Blackjack200/bevy_robomaster_simulator/blob/master/demo.png) | Screenshot of the simulator |

## Good to know

- No build guide: the README does not state the operating system, GPU, Rust version, ROS2 distribution or install steps.
- Listed as done: large and small power rune with activation sequence, outpost with armor plate states, all large and small armor plate patterns in both light bar colors, and physics-based movement and collisions.
- Two robot types are listed: infantry firing 17 mm projectiles, and hero with large armor plates. Sentry appears only in the plan for multi-robot simulation.
- Trajectory simulation with impact point calibration is still planned, so do not assume simulated hits match real shooting.
- Camera exposure, white balance and distortion, and changes in lighting, are planned but not done. Images will be cleaner than those of a real camera in these respects.
- Custom camera extrinsics over ROS2 are a near-term plan, so matching your own camera mounting may need code changes.
- The README claims high frame rate and consistent timing but gives no measured frame rate, latency or comparison with a real robot.
- The library index also mentions the tech core, lidar point output and anti-drone radar code. The README does not describe these, so look for them in the source.
- License is AGPL-3.0. Read its source-sharing terms before you distribute a modified version or offer one over a network.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
