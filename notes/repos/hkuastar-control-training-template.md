# Herkules (HKU) gimbal control training template in Rust for DM-MC02, season 2027

<!-- source: https://github.com/HKUAstar/control-training-template -->
<!-- section: team-admin/training -->
<!-- about: Rust and Embassy training exercise from HKU's Herkules team: recruits complete the control code for a two-axis GM6020 gimbal rig on a DM-MC02 board. -->

Recruit exercise from Herkules, University of Hong Kong: firmware skeleton for a two-axis GM6020 gimbal bench rig, not a competition robot. Board setup, CAN1, DR16 receive and watchdog are done. Trainees write feedback decoding, command encoding, PID, homing, the state machine and fault detection.

[Repository](https://github.com/HKUAstar/control-training-template) · Rust · HerKules (The University of Hong Kong) · 2027 · license: not stated · last change 2026-11-01

## What you need

- DM-MC02 board (STM32H723VG, Cortex-M7)
- Two GM6020 motors on a yaw and pitch rig, connected over CAN1
- DT7 remote with DR16 receiver
- SWD debug probe supported by probe-rs
- Rust through rustup; the toolchain is pinned in rust-toolchain.toml
- Embassy (Rust embedded framework)
- probe-rs-tools for flashing and RTT logs
- VS Code with rust-analyzer
- Tuning Studio VS Code extension (README written for 0.1.3)

## Build and run

1. Install the flashing tool: `cargo install probe-rs-tools --locked`, then check it with `probe-rs --version`.
2. On GitHub choose Use this template, create your own repository, clone it and open it in VS Code.
3. Connect the SWD probe and check that it is detected: `probe-rs list`.
4. Build in the project root: `cargo build --release --locked`. The first build needs internet to fetch the pinned toolchain.
5. Flash and open the RTT log: `cargo run --release --locked`. The template prints `Gimbal control started`.
6. Fill in `src/main.rs`: get CAN decoding and encoding right first, then PID, then the states. Tune the speed loop with position loop `maxout` at 0, then the position loop.
7. For live plots, press Ctrl+C to free the probe, run `Tuning Studio: Open Scope`, and open `target/thumbv7em-none-eabihf/release/control-training-template`.
8. In Tuning Studio, connect to chip `STM32H723VGTx` and expand Tasks, control_task, control to pick variables.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/HKUAstar/control-training-template/blob/main/README.md) | Full assignment in Chinese: setup, interfaces, required behavior, tuning order and pass checks |
| [`src/main.rs`](https://github.com/HKUAstar/control-training-template/blob/main/src/main.rs) | Motor, PID, state machine and control task; the main file trainees edit |
| [`src/dm_mc02.rs`](https://github.com/HKUAstar/control-training-template/blob/main/src/dm_mc02.rs) | Board setup, CAN1, DR16 receive, watchdog and fault handling; meant to be read, not changed |
| [`.cargo/config.toml`](https://github.com/HKUAstar/control-training-template/blob/main/.cargo/config.toml) | Cargo configuration |
| [`rust-toolchain.toml`](https://github.com/HKUAstar/control-training-template/blob/main/rust-toolchain.toml) | Pinned Rust toolchain and Cortex-M7 target |
| [`memory.x`](https://github.com/HKUAstar/control-training-template/blob/main/memory.x) | Linker memory layout |
| Reference manual folder (Chinese name) | Two PDFs: DT7/DR16 remote control user manual v1.0 and GM6020 motor manual v1.4 (2023-10) |

## Good to know

- The gimbal will not move as delivered: `Pid` methods are `todo!()`, and the CAN frame is all zeros until the trainee fills it in. The README points to no finished solution.
- The loop runs at 1 kHz: read remote, read feedback, update mode, compute output, transmit. Each axis has a position loop (rad in, rpm out) feeding a speed loop (rpm in, raw voltage out).
- Commands use CAN ID `0x1FF` (voltage mode, raw range -25000 to 25000). On this rig `0x1FE` (current mode) produced no motion; the README says this does not apply to every GM6020.
- States are Waiting, Prepare (homing), Running and Error. Right switch: middle (3) enables, down (2) disables; after power-up or reconnection, move it down first. The left stick sets how fast the yaw and pitch target angles change; releasing it holds the target.
- Remote input missing for 100 cycles (about 100 ms) or invalid clears the commands. The state returns to Waiting, but Error is kept. Re-enabling must need a new switch action.
- Trainees must detect stalls and sustained high-frequency oscillation on either axis, with their own thresholds. Both faults zero both outputs. A manual recovery action then resets PID history, sets targets to the current angles and returns to Running without homing.
- `disable()` and `disable_all()` only clear values in memory; the stop reaches the motors in the next CAN frame. Ending the log session on the PC does not stop the motors.
- For another rig, set the motor IDs, zero positions, directions, travel limits and any transmission ratio. The GM6020 reports 0 to 8191 counts within one turn only, so automatic homing needs an unambiguous position.
- No license is stated. The README and both manuals' file names are in Chinese, and wiring is not described in the README. Tuning Studio samples at 100 Hz by default, too slow to rule out fast oscillation.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
