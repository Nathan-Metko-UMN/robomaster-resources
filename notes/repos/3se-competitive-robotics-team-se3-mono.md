# se3-mono: Rust auto-aim and wheel-legged locomotion runtime, 3SE (Southeast University)

<!-- source: https://github.com/3SE-Competitive-Robotics-Team/se3-mono -->
<!-- section: vision/auto-aim -->
<!-- about: Rust monorepo from 3SE (Southeast University) with ONNX auto-aim, power rune tracking and a 50 Hz wheel-legged locomotion policy; model weights are not included. -->

Rust monorepo by team 3SE with two robot programs: auto-aim for armor plates and the power rune, and a learned locomotion policy for a wheel-legged robot with serial legs. It includes a MuJoCo simulation loop. The code is there, but model weights and videos are not.

[Repository](https://github.com/3SE-Competitive-Robotics-Team/se3-mono) · Rust · 3SE (Southeast University) · license: not stated · last change 2026-07-06

## What you need

- Rust toolchain pinned in `rust-toolchain.toml`
- Python with `uv` for the simulation loop (`pyproject.toml`, `uv.lock`)
- ONNX Runtime, with the execution provider chosen by `crates/se3_ort_ep`
- Your own ONNX models for armor plates, power rune and locomotion
- CAN link for auto-aim control frames; CDC link for locomotion on hardware
- XInput gamepad (optional; without one the policy gets a fixed stand-still command)
- `prek` for pre-commit checks (optional)

## Build and run

1. Check the build without any models: `cargo clippy --locked --workspace --all-targets -- -D warnings`, then `cargo test --locked --workspace --all-targets`.
2. For auto-aim, supply `model/armor/Armor.onnx`, `model/engine_mechanism/EngineMechanism.onnx` and the default input video `videos/offline_capture_bundle.avi`.
3. Review the runtime settings in `cfg/rbt_cfg.toml`, then start auto-aim with `cargo run -p auto_aim --release`.
4. Start the simulator from the repository root: `uv run se3-sim-loop`. It defaults to robot `serial_leg_dev` at 500 Hz.
5. In a second terminal, connect the policy: `cargo run -p locomotion -- --transport sim --checkpoint <ONNX> --max-steps 100`.
6. To drive with a gamepad, list devices with `cargo run -p locomotion -- --gamepad-list` and calibrate the button mapping with `cargo run -p locomotion -- --gamepad-debug`.
7. To run the default robot profile: `cargo run -p locomotion -- --robot serial_leg_dev`. It needs `model/recovery/model_4999_recovery_gru.onnx` or a `--checkpoint` override.

## Where things are

| Path | What is there |
|---|---|
| [`docs/auto_aim/architecture.md`](https://github.com/3SE-Competitive-Robotics-Team/se3-mono/blob/main/docs/auto_aim/architecture.md) | Auto-aim system architecture and the main fire control path |
| [`docs/robot-monorepo-design.md`](https://github.com/3SE-Competitive-Robotics-Team/se3-mono/blob/main/docs/robot-monorepo-design.md) | Design document for the whole monorepo |
| [`docs/runtime-deployment-layout.md`](https://github.com/3SE-Competitive-Robotics-Team/se3-mono/blob/main/docs/runtime-deployment-layout.md) | Document on the runtime deployment layout |
| [`cfg/rbt_cfg.toml`](https://github.com/3SE-Competitive-Robotics-Team/se3-mono/blob/main/cfg/rbt_cfg.toml) | Runtime configuration |
| [`apps/auto_aim/src/`](https://github.com/3SE-Competitive-Robotics-Team/se3-mono/tree/main/apps/auto_aim/src) | Auto-aim program: video input, inference pipeline, estimator, fire control and CAN |
| [`crates/auto_aim_core/src/rbt_mod/rbt_estimator/`](https://github.com/3SE-Competitive-Robotics-Team/se3-mono/tree/main/crates/auto_aim_core/src/rbt_mod/rbt_estimator) | Enemy motion model, target selection and yaw-pitch-distance tracker |
| [`crates/auto_aim_core/src/rbt_mod/rbt_fire_control/`](https://github.com/3SE-Competitive-Robotics-Team/se3-mono/tree/main/crates/auto_aim_core/src/rbt_mod/rbt_fire_control) | Fire gate, shot phase, yaw planner and second-order position MPC |
| [`crates/auto_aim_core/src/rbt_mod/rbt_energy_mechanism/`](https://github.com/3SE-Competitive-Robotics-Team/se3-mono/tree/main/crates/auto_aim_core/src/rbt_mod/rbt_energy_mechanism) | Power rune solving, tracking, curve EKF and separate fire control |
| [`crates/locomotion_core/src/`](https://github.com/3SE-Competitive-Robotics-Team/se3-mono/tree/main/crates/locomotion_core/src) | Policy inference, observations, action decoding, four-bar code, CDC and simulation transport |
| [`crates/zoo/src/lib.rs`](https://github.com/3SE-Competitive-Robotics-Team/se3-mono/blob/main/crates/zoo/src/lib.rs) | Default settings for robots, policies, simulation and command sources |
| [`apps/sim_loop/`](https://github.com/3SE-Competitive-Robotics-Team/se3-mono/tree/main/apps/sim_loop) | Python MuJoCo loop with MuJoCo, Rerun and Viser viewers |
| [`assets/robots/serial_leg/`](https://github.com/3SE-Competitive-Robotics-Team/se3-mono/tree/main/assets/robots/serial_leg) | Simulation model (MJCF) and meshes of the serial leg robot |

## Good to know

- No license is stated, so the terms for reuse are unclear. Ask the team before building on the code.
- Models, videos, images and logs are kept out of git. Builds and unit tests work without them, but auto-aim and the default locomotion run do not. The README gives no download link.
- Auto-aim is one process with several Tokio tasks. Each frame is routed either to armor plate detection, PnP and tracking, or to the power rune path. Fire control runs at a fixed 250 Hz.
- The locomotion loop is fixed at 50 Hz with a 0.10 s state timeout and a 0.02 s CDC write timeout. These values cannot be set from the command line or the robot configuration.
- The policy takes 8 command values: forward speed, yaw rate, pitch, roll, height, jump enable, jump target height and jump phase. At startup, the action count of the ONNX file must match the action decoder.
- Gamepad: left stick Y is forward speed, right stick X is yaw rate, D-pad sets height (0.02 m steps) and roll, A jumps, B toggles commands. On disconnect or toggle-off, the runtime resets policy memory and holds the current joint positions.
- The simulator uses a surrogate four-bar model and sockets under `/tmp`. The socket paths can be changed with command line options.
- The README does not name the onboard computer, camera, motors or embedded controller, and gives no accuracy, latency or match results. No policy training code is visible in the file list.
- For another robot, expect to replace the models, `cfg/rbt_cfg.toml`, the defaults in `crates/zoo` and the simulation model, and to check the CAN and CDC protocols against your firmware.

## Known problems and fixes

- **Action layout is hardcoded for SerialLeg (6 actions, 2 wheels) in policy_io.rs; how to run another robot such as WheelDog?** The plan to put the action layout in robot.toml was dropped. The maintainers decided action decoding belongs to each policy, since one robot can run policies with different layouts. A separate per-policy configuration issue replaces it. ([issue 27](https://github.com/3SE-Competitive-Robotics-Team/se3-mono/issues/27))
- **Observation scales, clip_value and num_obs are hardcoded for SerialLeg in observation_config.rs; make them per robot?** Closed in favour of per-policy configuration: the same robot can run policies with different observation spaces, so these values should travel with the policy and not with the robot. ([issue 24](https://github.com/3SE-Competitive-Robotics-Team/se3-mono/issues/24))
- **RobotConfig hardcodes PD gains, motor limits, default joint angles and linkage values for SerialLeg in Default::default()** The single robot.toml proposal was closed as too broad because it mixed hardware and policy settings. It was split into two issues: a hardware-only robot.toml and a per-policy configuration. ([issue 17](https://github.com/3SE-Competitive-Robotics-Team/se3-mono/issues/17))
- **The design document describes an apps/control process; where is it?** It will not be built. All control logic lives in apps/locomotion, and no separate apps/control crate is needed. ([issue 22](https://github.com/3SE-Competitive-Robotics-Team/se3-mono/issues/22))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
