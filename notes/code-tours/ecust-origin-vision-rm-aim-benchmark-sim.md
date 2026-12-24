# Code tour: rm_aim_benchmark_sim: closed-loop auto-aim simulator, Origin (ECUST), season 2026

<!-- source: https://github.com/Ecust-origin-vision/rm_aim_benchmark_sim -->
<!-- section: autonomy/simulation -->
<!-- about: Rust simulator that tests an external auto-aim program against a spinning, moving 4-plate target and exports hit rate, DPS and kill time to CSV. -->

Desktop simulator in Rust (Bevy 0.19, Avian3D 0.7) for Ubuntu and Windows. It sends camera images and gimbal pose to an external auto-aim program, takes yaw, pitch and fire back, and scores projectile hits on a spinning 4-plate target. It has no auto-aim code of its own. Version 0.2.0; the main paths look complete.

[Repository](https://github.com/Ecust-origin-vision/rm_aim_benchmark_sim) · Origin (East China University of Science and Technology) · 2026 · license: MIT · commit `3fb4d45` of 2026-08-14 · [README notes](../repos/ecust-origin-vision-rm-aim-benchmark-sim.md)

## How it runs

1. Start-up: `src/main.rs` reads `--config` (default `config/default.toml`) through `SimConfig::load`, starts `NetworkBridge`, then runs the Bevy app with a 120 Hz fixed physics clock.
2. Scene: `setup_scene` in `src/scene.rs` builds the ground, the shooter (`ShooterRoot`, `Gimbal`, `Barrel`, `Muzzle`) and `TargetRoot` with four `ArmorPlate` colliders. `src/camera.rs` mounts `AimCamera` on the gimbal.
3. Images out: `request_camera_frames` in `src/camera.rs` captures 1280x720 at up to 60 fps and encodes JPEG. `src/network.rs` sends each frame with a 40-byte header over TCP `127.0.0.1:39002`.
4. Commands in: `src/network.rs` reads JSON `GimbalCommand` (`yaw_deg`, `pitch_deg`, `fire`) on UDP `127.0.0.1:39000`. `receive_external_commands` in `src/control.rs` keeps the newest and clamps it to the gimbal limits.
5. Who controls: `operator_input` in `src/control.rs` gives the gimbal to the mouse, or to auto-aim while the right button is held. Auto fire needs both buttons, `fire=true` and a command at most 0.35 s old.
6. Motion: `update_gimbal_pose` in `src/control.rs` turns the gimbal at up to 720 deg/s yaw and 540 deg/s pitch. `update_target_motion` spins the target and moves it along the chosen `TargetPath`.
7. Shots: `launch_projectiles` in `src/projectile.rs` spawns a 17 mm, 3.2 g sphere at the muzzle when `fire_latched` is set and the 0.08 s cooldown is over.
8. Hits: `armor_hit_observer` in `src/projectile.rs` handles plate collisions, lowers target HP by 10 per hit and updates `ScoreBoard` (`src/components.rs`): shots, hits, DPS, kill time.
9. Telemetry out: `publish_telemetry` in `src/telemetry.rs` sends `TelemetryPacket` JSON (poses, camera intrinsics, HP, score) to UDP `127.0.0.1:39001`, set to 120 Hz but at most once per rendered frame.
10. Benchmark: `benchmark_state_machine` in `src/benchmark.rs` runs each distance, spin and speed case through `Warmup`, `Running` and `Drain`, with both mouse buttons treated as held. It writes CSV files to `benchmark_results/run_<unix time>`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/Ecust-origin-vision/rm_aim_benchmark_sim/blob/3fb4d450206d91232ce6531f06982ba6477836d9/README.md) | Chinese manual: install, controls, ports, statistics rules and benchmark states |
| [`config/default.toml`](https://github.com/Ecust-origin-vision/rm_aim_benchmark_sim/blob/3fb4d450206d91232ce6531f06982ba6477836d9/config/default.toml) | All settings for interactive use, with English comments |
| [`config/benchmark_ci.toml`](https://github.com/Ecust-origin-vision/rm_aim_benchmark_sim/blob/3fb4d450206d91232ce6531f06982ba6477836d9/config/benchmark_ci.toml) | Unattended sweep: `autostart = true`, 3 repeats, `figure_eight` path, 15 m/s muzzle speed |
| [`src/main.rs`](https://github.com/Ecust-origin-vision/rm_aim_benchmark_sim/blob/3fb4d450206d91232ce6531f06982ba6477836d9/src/main.rs) | Entry point; the order of all systems is set here |
| [`src/config.rs`](https://github.com/Ecust-origin-vision/rm_aim_benchmark_sim/blob/3fb4d450206d91232ce6531f06982ba6477836d9/src/config.rs) | Every setting with its type and fallback value; `TargetPath` options |
| [`src/protocol.rs`](https://github.com/Ecust-origin-vision/rm_aim_benchmark_sim/blob/3fb4d450206d91232ce6531f06982ba6477836d9/src/protocol.rs) | Wire formats: `GimbalCommand`, `TelemetryPacket`, `CameraFrame` and its header |
| [`src/network.rs`](https://github.com/Ecust-origin-vision/rm_aim_benchmark_sim/blob/3fb4d450206d91232ce6531f06982ba6477836d9/src/network.rs) | Three threads: command UDP in, telemetry UDP out, camera TCP out |
| [`src/control.rs`](https://github.com/Ecust-origin-vision/rm_aim_benchmark_sim/blob/3fb4d450206d91232ce6531f06982ba6477836d9/src/control.rs) | Command intake, mouse and WASD input, fire gate with unit tests, gimbal and target motion |
| [`src/projectile.rs`](https://github.com/Ecust-origin-vision/rm_aim_benchmark_sim/blob/3fb4d450206d91232ce6531f06982ba6477836d9/src/projectile.rs) | Launching, lifetime and hit detection for projectiles |
| [`src/components.rs`](https://github.com/Ecust-origin-vision/rm_aim_benchmark_sim/blob/3fb4d450206d91232ce6531f06982ba6477836d9/src/components.rs) | Shared state: `GimbalState`, `TargetRuntime`, `ScoreBoard`, `EvaluationGate` |
| [`src/benchmark.rs`](https://github.com/Ecust-origin-vision/rm_aim_benchmark_sim/blob/3fb4d450206d91232ce6531f06982ba6477836d9/src/benchmark.rs) | Sweep state machine and CSV writers |
| [`src/scene.rs`](https://github.com/Ecust-origin-vision/rm_aim_benchmark_sim/blob/3fb4d450206d91232ce6531f06982ba6477836d9/src/scene.rs) | Shooter, target body, armor plates, lights and range markers, all built in code |
| src/camera.rs, src/telemetry.rs | Image capture with camera intrinsics; telemetry packet assembly |
| [`src/ui.rs`](https://github.com/Ecust-origin-vision/rm_aim_benchmark_sim/blob/3fb4d450206d91232ce6531f06982ba6477836d9/src/ui.rs) | egui control panel, with labels in Chinese |
| [`scripts/`](https://github.com/Ecust-origin-vision/rm_aim_benchmark_sim/tree/3fb4d450206d91232ce6531f06982ba6477836d9/scripts) | `native_client.py` (test client), `ros2_bridge.py` (ROS 2 adapter), `plot_benchmark.py` (PNG plots from CSV) |
| [`docs/`](https://github.com/Ecust-origin-vision/rm_aim_benchmark_sim/tree/3fb4d450206d91232ce6531f06982ba6477836d9/docs) | Architecture, benchmark, operator and protocol notes, plus one guide with a Chinese file name; contents not seen for this tour |

## To run it on your robot

- Your auto-aim program: read the TCP JPEG stream and UDP telemetry, and send `GimbalCommand` JSON. Start from `scripts/native_client.py`, or use the `/aimsim/...` topics of `scripts/ros2_bridge.py`.
- Angle signs: the world is Y up and the barrel points along -Z. Positive `yaw_deg` turns left, positive `pitch_deg` aims up, both absolute in degrees. Convert in your client.
- Camera: set `width`, `height`, `fps`, `vertical_fov_deg` and the `right_m`, `above_m`, `forward_m` offsets under `[camera]` in the TOML file. The defaults give fx = fy of about 623.5 px with no lens distortion.
- Shooter: under `[shooter]` set `gimbal_height_m` (1.10), `muzzle_offset_m` (0.55), pitch limits (-35 to 30 deg) and maximum turn speeds. Under `[projectile]` set `speed_mps` and `cooldown_s`.
- Target: under `[target]` set `front_back_radius_m` and `left_right_radius_m` (0.280 each), plate size, HP and path. All four plates share one height, `armor_center_height_m` (0.50).
- Target look: the red light bars, plate digit and 15 degree plate tilt (`ARMOR_UPWARD_TILT_DEG`) are fixed in `src/scene.rs`. Edit them there for blue targets or other plate types.
- Second computer: all addresses are `127.0.0.1`. Change `[network]` in the TOML file, the arguments of `native_client.py`, and the fixed addresses inside `ros2_bridge.py`.
- English panel: translate the strings in `src/ui.rs`, `TargetPath::label` in `src/config.rs` and `BenchmarkPhase::label` in `src/benchmark.rs`.

## Worth reusing

- `src/protocol.rs` with `src/network.rs`: image, telemetry and command link for other simulators. Needs serde, serde_json, crossbeam-channel, anyhow, Bevy's `Resource` and `NetworkConfig` from `src/config.rs`.
- `scripts/native_client.py`: standard-library Python client for all three links; only `--preview` needs numpy and OpenCV.
- `scripts/ros2_bridge.py`: ROS 2 adapter that uses only standard message types; needs `rclpy`.
- `src/benchmark.rs`: sweep runner with warm-up, scoring and drain phases plus CSV export; tied to the Bevy resources in `src/components.rs`.
- `scripts/plot_benchmark.py`: plots hit rate, DPS and kill time from `conditions.csv` and `angular_speed_degradation.csv`; needs pandas and matplotlib.
- `ScoreBoard` in `src/components.rs`: hit rate, average DPS and rolling DPS, counting each shot ID once; plain Rust apart from the Bevy `Resource` derive.

## Watch out

- The image `timestamp_ns` is taken after capture and JPEG encoding, not at render time. It is later than the pose in the picture, which matters when you match images to telemetry.
- Muzzle speed differs by file: 23 m/s in `config/default.toml`, 15 m/s in `config/benchmark_ci.toml` and in the code fallback. Telemetry does not report it, so set your solver by hand.
- `effective_dps` divides by a time that includes the 1.2 s drain phase, so it reads low. Firing also continues after the target reaches 0 HP, until 100 shots or the timeout.
- Shots are ideal: no spread, no barrel heat, no drag (`linear_damping = 0.0`), and the shooter's own speed is not added. Expect better hit rates than on a real robot.
- Only the plates can be hit. The target body has no collider, so projectiles pass through it, and any side of a plate counts, with no check of impact speed or angle.
- Yaw is clamped to +/-180 degrees with no wraparound. A command that crosses the limit makes the gimbal turn the long way round.
- `ros2_bridge.py` publishes poses in Bevy axes (Y up, camera looking along -Z) under frame `world`. It does no axis conversion and publishes no TF.
- The README says the mouse is locked at start, but both configs set `cursor_grab_on_start = false`: press F1 first. The benchmark opens a window and does not close it when finished.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
