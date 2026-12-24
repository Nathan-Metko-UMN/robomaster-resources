# Code tour: Daedalus: Bevy simulator for testing auto-aim, Actor&Thinker, season 2026

<!-- source: https://github.com/Blackjack200/bevy_robomaster_simulator -->
<!-- section: autonomy/simulation -->
<!-- about: Rust and Bevy simulator that sends camera images and poses to auto-aim code over ROS2 or shared memory, adds lidar points over ROS2, and takes gimbal commands back. -->

A Rust and Bevy desktop simulator for vision code. It renders robots, armor plates, power runes, an outpost and a tech core, sends camera data over ROS2 or Talos shared memory, and takes gimbal commands back. The main loop is complete; there is no build guide, and 47 of 97 text files were not shown for this tour.

[Repository](https://github.com/Blackjack200/bevy_robomaster_simulator) · Actor Thinker (Hebei University of Science and Technology) · 2026 · license: AGPL-3.0 · commit `07af246` of 2026-10-24 · [README notes](../repos/blackjack200-bevy-robomaster-simulator.md)

## How it runs

1. `src/main.rs` loads `SimulationConfig` from `config.toml`, sets up the window, Avian physics (120 Hz, 8 substeps) and `RoboMasterPlugins`. Cargo features `ros2` and `talos` add `ROS2Plugin` and `TalosPlugin`.
2. At start-up `setup` (`src/setup.rs`, not shown) and `setup_projectile` run. Constructors such as `src/robomaster/armor/construct.rs` and `power_rune/construct.rs` find parts of the GLB models by node name and attach components.
3. Each frame `src/systems/controller.rs` turns keyboard or gamepad input into `ControllerState`. `src/systems/input.rs` then moves the controlled robot and the active dummy, called "slapper" in the code.
4. `src/capture.rs` copies the `CaptureSource` pose to an off-screen camera. `src/capture/driver.rs` reads the GPU image back as RGB8 or depth and passes it to the ROS2 or Talos handler.
5. `src/ros2/capture.rs` publishes `/image_raw` and `/camera_info`. `src/ros2/livox.rs` turns a depth image into a `PointCloud2` on `/livox/lidar` at 10 Hz.
6. `capture_rune` in `src/ros2/plugin.rs` publishes `/tf` for odom, gimbal, muzzle, camera, rune targets and armor plates, plus armor boxes on `/simulator/marker`. Tech core state goes out as JSON at 20 Hz.
7. With `talos`, `src/talos/ground_truth.rs` publishes a `GroundTruthBatch` of robot positions, yaw, armor labels and rune rotation parameters through `crates/talos-ipc`.
8. `process_subscription` in `src/ros2/plugin.rs` reads `GimbalCmd` while auto-aim is on (F5 or hold RT). It sets the aim target and fires on `fire_advice`, at most 10 times per second. `distance == -1.0` drops the target.
9. `gimbal_pid_controls` in `src/systems/gimbal_pid.rs` measures yaw and pitch error at the muzzle and turns the gimbal with two rate-limited PID loops.
10. Projectiles collide in `armor/collision.rs` and `power_rune/collision.rs`. Hits raise `ProjectileStatistics`; `src/systems/debug.rs` shows shots, hits and hit percentage on screen.

## Read in this order

| File | What is there |
|---|---|
| [`config.toml`](https://github.com/Blackjack200/bevy_robomaster_simulator/blob/07af2460e044810ac6ac6ef1be2e292985acc2c4/config.toml) | Main tunable values: capture size, field of view, physics rate, gimbal PID, vehicle speed, projectile, lidar. Read this first. |
| [`src/main.rs`](https://github.com/Blackjack200/bevy_robomaster_simulator/blob/07af2460e044810ac6ac6ef1be2e292985acc2c4/src/main.rs) | Plugin list, system order for each frame, feature switches, WSL renderer setting. |
| [`src/config.rs`](https://github.com/Blackjack200/bevy_robomaster_simulator/blob/07af2460e044810ac6ac6ef1be2e292985acc2c4/src/config.rs) | Structs behind `config.toml`, fallback defaults, and hot reload when the file changes. Window and ROS2 capture settings are read only at start-up. |
| [`src/ros2/topic.rs`](https://github.com/Blackjack200/bevy_robomaster_simulator/blob/07af2460e044810ac6ac6ef1be2e292985acc2c4/src/ros2/topic.rs) | The true list of ROS2 topics, message types and QoS. |
| [`src/ros2/plugin.rs`](https://github.com/Blackjack200/bevy_robomaster_simulator/blob/07af2460e044810ac6ac6ef1be2e292985acc2c4/src/ros2/plugin.rs) | ROS2 node, TF tree, armor markers, tech core state, gimbal command handling. Part of the file was cut in the source shown. |
| [`src/ros2/prelude.rs`](https://github.com/Blackjack200/bevy_robomaster_simulator/blob/07af2460e044810ac6ac6ef1be2e292985acc2c4/src/ros2/prelude.rs) | Bevy to ROS axis conversion (`transform`, `M_ALIGN_MAT3`) and `AverageRateLimiter`. |
| [`src/ros2/livox.rs`](https://github.com/Blackjack200/bevy_robomaster_simulator/blob/07af2460e044810ac6ac6ef1be2e292985acc2c4/src/ros2/livox.rs) | Depth image to Livox-style point cloud. |
| src/capture.rs and src/capture/ | Off-screen cameras, camera intrinsics, GPU readback, depth copy. `driver.rs` was partly cut in the source shown. |
| [`src/systems/`](https://github.com/Blackjack200/bevy_robomaster_simulator/tree/07af2460e044810ac6ac6ef1be2e292985acc2c4/src/systems) | Controls, camera modes, gimbal PID, chassis observation, debug text. `projectile.rs` and `uav.rs` exist but were not shown. |
| [`src/robomaster/power_rune/`](https://github.com/Blackjack200/bevy_robomaster_simulator/tree/07af2460e044810ac6ac6ef1be2e292985acc2c4/src/robomaster/power_rune) | Power rune: model setup, rotation law, timing constants, hit handling. `state.rs` holds the state logic (not shown). |
| [`src/robomaster/armor/`](https://github.com/Blackjack200/bevy_robomaster_simulator/tree/07af2460e044810ac6ac6ef1be2e292985acc2c4/src/robomaster/armor) | Armor plate types, number stickers, light strips, corner markers, hit counting. |
| src/robomaster/outpost/ and tech_core/ | Outpost and tech core models and state. Only the module lists were shown. |
| [`src/talos/`](https://github.com/Blackjack200/bevy_robomaster_simulator/tree/07af2460e044810ac6ac6ef1be2e292985acc2c4/src/talos) | Talos shared memory link. Only `ground_truth.rs` was shown. |
| [`crates/talos-ipc/`](https://github.com/Blackjack200/bevy_robomaster_simulator/tree/07af2460e044810ac6ac6ef1be2e292985acc2c4/crates/talos-ipc) | Standalone shared memory library, stated to be compatible with the C++ talos-cpp. |
| [`src/bin/talos_gimbal_mock_server.rs`](https://github.com/Blackjack200/bevy_robomaster_simulator/blob/07af2460e044810ac6ac6ef1be2e292985acc2c4/src/bin/talos_gimbal_mock_server.rs) | Plays a video file or stream into Talos shared memory and prints the gimbal commands it receives. |
| [`rm_interfaces/`](https://github.com/Blackjack200/bevy_robomaster_simulator/tree/07af2460e044810ac6ac6ef1be2e292985acc2c4/rm_interfaces) | ROS2 message package that contains `GimbalCmd.msg`. |

## To run it on your robot

- Topics: rename them in the `topic!` block of `src/ros2/topic.rs`. Commands arrive on `/rm_gimbal/cmd` as `rm_interfaces` `GimbalCmd` with sensor-data QoS.
- Messages: the code uses `GimbalCmd` fields `yaw`, `pitch`, `distance` and `fire_advice`. If your message differs, change `src/ros2/topic.rs` and `process_subscription` in `src/ros2/plugin.rs`.
- Angles: `GimbalAimTarget::from_solver_degrees` in `src/systems/gimbal_pid.rs` expects degrees and subtracts 90 from pitch. Change it if your solver measures pitch from the horizon.
- Camera: set `[capture.color]` (1440 x 1080) and `[camera] fov` (45 degrees, vertical) in `config.toml`. Lens distortion is fixed at zero in `ros_camera_info` in `src/ros2/capture.rs`.
- Gimbal response: set `[vehicle.gimbal_pid.yaw]` and `[vehicle.gimbal_pid.pitch]` in `config.toml`. The shipped kp of 50 and limit of 100 rad/s are values to replace with ones that match your gimbal.
- Chassis: set `[vehicle]` speeds and `[mecanum]` sizes (wheel radius 0.076 m, half wheelbase 0.18 m, half track 0.15 m) in `config.toml`. Wheel speeds in `chassis_observation.rs` assume mecanum wheels.
- Robot model: a new GLB needs the node names the code looks for, such as `ARMOR_ROOT`, `MARKER`, `VERTEX_L`, `VERTEX_R`, `L_L`, `L_R` and `CENTER`. See `armor/construct.rs` and `src/ros2/plugin.rs`.
- Projectile: `[projectile]` in `config.toml` sets speed 25 m/s, diameter 0.017 m, mass 0.0032 kg and cooldown 0.05 s. Match the speed to your measured muzzle speed.

## Worth reusing

- `crates/talos-ipc`: shared memory publisher and subscriber with a triple buffer. Its docs say it does not depend on Bevy. It has its own LICENSE file.
- `src/robomaster/power_rune/rotation.rs`: small and large rune speed law with random parameters and tests. Needs `rand` and Bevy math types.
- `src/systems/gimbal_pid.rs`: two-axis tracking that handles muzzle mount offset and chassis yaw, with tests. Needs Bevy and the config structs.
- `mecanum_wheel_linear` in `src/systems/chassis_observation.rs`: body speed to four wheel speeds, order FL, FR, RL, RR, with round-trip tests.
- `src/ros2/topic.rs`: macro that declares ROS2 publishers and subscribers as Bevy resources. Needs `r2r`, `futures` and Bevy.
- `crates/bevy_metalfx`: Apple MetalFX upscaling as a Bevy camera component. It does nothing on other systems.

## Watch out

- The README says commands arrive on `/armor_solver/cmd_gimbal`, but `src/ros2/topic.rs` subscribes to `/rm_gimbal/cmd`. `/image_compressed` stays silent because `publish_compressed` is hard-coded to `false`.
- `/gimbal_pose`, `/odom_pose`, `/muzzle_pose` and `/camera_pose` always carry a zero pose in their own frame (`pose!` in `src/ros2/prelude.rs`), so use `/tf`. Armor boxes on `/simulator/marker` have alpha 0, so RViz may not show them.
- Building with both `ros2` and `talos` should fail: `should_enable_talos_plugin` in `src/main.rs` names its parameter `_app` but uses `app` in the `ros2` branch.
- Some unit tests contradict the code. `armor/common.rs` expects index 8 for `Base` (code gives 6), and `robomaster/common.rs` expects a `Sentry` label on the engineer (code uses `Two`).
- In `LARGE_ARMOR_STICKER_SLOTS` the sticker with suffix "3" is labelled `Base`, not `Three`. Choosing `Base` on a large armor plate shows two stickers, and `Three` shows none.
- `config.toml` is read from the working directory; if missing or invalid, the program warns and uses defaults (4 m/s top speed, 0.017 kg projectile). The shipped file turns air drag off, and its mass comment says 17 g but the value is 0.0032 kg.
- Talos ground truth is partial: rune `radius` and `v_roll` are 0, `blade_id` is -1, and the outpost is not included. Yaw is read from the robot root while spinning turns a child part, so spinning may not show.
- The README key list is out of date: Q and U now toggle spinning, and G launches a dart. `FUNNY_IGNORE_WRONG_TARGET_FAILURE` is `true`, so check `state.rs` before trusting rune failures. License is AGPL-3.0.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
