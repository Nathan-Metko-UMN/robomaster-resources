# rm_aim_benchmark_sim: closed-loop auto-aim simulator and benchmark, Origin (ECUST), 2026

<!-- source: https://github.com/Ecust-origin-vision/rm_aim_benchmark_sim -->
<!-- section: autonomy/simulation -->
<!-- about: Rust simulator that runs any auto-aim program against a spinning, moving 4-plate target and exports hit rate, DPS and kill time to CSV. -->

Desktop simulator in Rust that tests an external auto-aim program against a spinning, moving target with 4 armor plates. It sends camera frames and gimbal pose, takes yaw, pitch and fire commands, and logs hit rate, DPS and kill time. By Origin of East China University of Science and Technology.

[Repository](https://github.com/Ecust-origin-vision/rm_aim_benchmark_sim) · Rust · Origin (East China University of Science and Technology) · 2026 · license: MIT · last change 2026-08-14 · **[Code tour](../code-tours/ecust-origin-vision-rm-aim-benchmark-sim.md)**

## What you need

- Ubuntu 22.04 or 24.04, or Windows
- Stable Rust installed with rustup (2024 Edition)
- Bevy 0.19, Avian3D 0.7, bevy_egui 0.41.1
- Ubuntu packages: build-essential, pkg-config, and the ALSA, udev, X11, Xi, GL and XCB development libraries
- Python 3 for the helper scripts
- numpy and opencv-python for the test client preview
- pandas and matplotlib for the plots
- ROS 2 only for the optional bridge (distribution not stated)
- Your own auto-aim program; none is listed in the repository

## Build and run

1. Install Rust with rustup. On Windows: `winget install Rustlang.Rustup`. On Ubuntu, first install the apt packages listed in section 3 of `README.md`.
2. Start the simulator: `cargo run --release -- --config config/default.toml`.
3. Check the link from a second terminal: `pip install numpy opencv-python`, then `python3 scripts/native_client.py --preview`. Add `--demo-command` to send sample gimbal commands.
4. Connect your auto-aim: read JPEG frames from TCP 127.0.0.1:39002 and pose JSON from UDP 39001, send command JSON to UDP 39000. Formats are in `docs/protocol.md`. For ROS 2, run `python3 scripts/ros2_bridge.py`.
5. Drive by hand: WASD moves the shooter, the mouse aims, left button fires. Hold the right button to give the gimbal to the auto-aim. `F1` frees the mouse for the settings panel.
6. Run the benchmark from the GUI, or unattended with `cargo run --release -- --config config/benchmark_ci.toml`.
7. Plot the results: `pip install pandas matplotlib`, then `python3 scripts/plot_benchmark.py benchmark_results/run_<unix-time>`.

## Where things are

| Path | What is there |
|---|---|
| `config/default.toml` | Main settings, including the operator options and the default benchmark sweep |
| `config/benchmark_ci.toml` | Settings for an unattended benchmark run |
| `docs/protocol.md` | Byte formats, coordinate frames and ROS 2 bridge details |
| `docs/operator.md` | Rules for who controls the gimbal and how shots are counted |
| `docs/benchmark.md` | Benchmark documentation |
| `docs/architecture.md` | Architecture documentation |
| `scripts/native_client.py` | Test client with image preview and optional demo gimbal commands |
| `scripts/ros2_bridge.py` | Converts the native link to ROS 2 image, CameraInfo, pose and control messages; edit it to fit your own message types |
| `scripts/plot_benchmark.py` | Plots hit rate, DPS, kill success, kill time and degradation against spin speed |
| [`src/`](https://github.com/Ecust-origin-vision/rm_aim_benchmark_sim/tree/main/src) | Rust source, with separate files for scene, camera, network, control, projectile, telemetry, benchmark and UI |

## Good to know

- The default sweep covers 3, 5, 7 and 10 m, five spin speeds from 0 to 18.85 rad/s, and 0 to 3 m/s translation: 80 conditions. Each trial ends after 100 real shots or a 20 s timeout, then waits for projectiles in flight.
- The benchmark never forces a shot. Your program must send `fire=true`, so its firing decisions are tested too. In manual auto-aim mode the operator must also hold both mouse buttons.
- Hits count only when a 17 mm projectile physically strikes a plate. Gravity and continuous collision detection are modeled. The target has no chassis body, so shots can pass between the plates.
- The camera is an ideal pinhole, so lens distortion is not tested. It sits directly above the barrel, and its offset from the barrel is set in the config.
- The target uses AM02 small armor plates: 140 x 125 mm module, 135 x 125 mm hit surface, tilted up 15 degrees. To match another robot, change the plate, light bar and front/side radius values in the TOML file.
- Target motion can be still, sine in X or Z, ellipse or figure eight. Speed, range, HP and damage per hit are adjustable.
- Each run writes `trials.csv`, `conditions.csv`, `angular_speed_degradation.csv`, run metadata and a copy of the config. The degradation figures need a 0 rad/s case as the baseline.
- The README gives no measured results, no comparison with a real robot and no GPU or frame rate requirements. The repository was created 2026-08-13 and last changed 2026-08-14.
- MIT license. The README says it shares no source or assets with Blackjack200/bevy_robomaster_simulator. Older configs must rename `rpm` and `rpms` to `angular_speed_rad_s` and `angular_speeds_rad_s`.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
