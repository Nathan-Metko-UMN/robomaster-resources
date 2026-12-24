# Code tour: Tuning Studio: read, watch and tune running firmware over SWD (Rust CLI and VS Code)

<!-- source: https://github.com/hxyulin/tuning-studio -->
<!-- section: embedded/tools -->
<!-- about: Rust command-line tool, VS Code extension and firmware crate to read, plot and tune variables of a running microcontroller by name over SWD, on macOS or Linux. -->

A Rust command-line tool and VS Code extension that read and change firmware variables by name through a probe-rs debug probe while the core runs. It runs on a macOS or Linux PC; a `no_std` crate goes into the firmware. Four STM32H723 lab programs and many unit tests are included. It must be built from source.

[Repository](https://github.com/hxyulin/tuning-studio) · license: MIT OR Apache-2.0 · commit `ec2605a` of 2026-11-03

## How it runs

1. Firmware declares values with `params!`, `watch!` and `watch_mut!` in `crates/tuning-studio-api/src/lib.rs` and `watch_mut.rs`. On bare metal they become statics in the linker section `.data.tuning_studio`.
2. `tuning-studio run --chip ... <elf>` enters `main()` in `crates/tuning-studio-cli/src/main.rs`: check that no session holds the probe, parse the ELF, attach, flash, reset, then call `serve_session`. `attach` skips flash and reset.
3. `crates/studio-dwarf/src/dwarf_parser.rs` walks every DWARF compile unit into a `TypeTable` plus symbols with address, size and type. `tasks.rs` there finds Embassy tasks through their `POOL` statics.
4. The session listens on a Unix socket named after the probe (`crates/tuning-studio-cli/src/daemon.rs`). Other commands send one JSON request per line, using the words defined by `Action` in `action.rs`. Without a session, most commands attach themselves.
5. Reading a `Watch`: `render_watch` in `crates/tuning-studio-cli/src/api.rs` reads from counter `end` to counter `start`. Equal counters mean a whole value; otherwise it retries, up to 10 reads.
6. Setting a `Param` or `WatchMut`: `request` in `api.rs` writes `request`, then a new `request_id`, and waits up to 500 ms for `reply_id`. The reply is applied, clamped or refused.
7. On the firmware side, `Param::get()` (`lib.rs`) applies the pending request within the range. `WatchMut::sync()` (`watch_mut.rs`) assigns it once to your variable, then publishes the current value.
8. `tasks` (`crates/tuning-studio-cli/src/tasks.rs`) samples task flags, the future's state tag and the DWT register `PCSR` for 1000 ms by default, then prints running share, run-queued share and the `.await` line of each task.
9. The VS Code extension runs the same CLI one command at a time through the queue in `extensions/vscode/src/cli.ts`. `tasksOutput.ts` parses the `tasks` text and `tasksView.ts` shows it as a tree.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/hxyulin/tuning-studio/blob/ec2605a689aa87e375d1bcfbb7006f22ba83bff5/README.md) | Build steps, the table of `watch!`, `watch_mut!` and `params!`, and VS Code setup |
| [`firmware/tune-lab/src/main.rs`](https://github.com/hxyulin/tuning-studio/blob/ec2605a689aa87e375d1bcfbb7006f22ba83bff5/firmware/tune-lab/src/main.rs) | Best first example: simulated motor under 1 kHz PI speed control with tunable gains, setpoint and limits |
| [`crates/tuning-studio-api/src/lib.rs`](https://github.com/hxyulin/tuning-studio/blob/ec2605a689aa87e375d1bcfbb7006f22ba83bff5/crates/tuning-studio-api/src/lib.rs) | Firmware API: `Watch`, `Param`, `Watchable`, the macros and the reply codes |
| [`crates/tuning-studio-api/src/watch_mut.rs`](https://github.com/hxyulin/tuning-studio/blob/ec2605a689aa87e375d1bcfbb7006f22ba83bff5/crates/tuning-studio-api/src/watch_mut.rs) | `WatchMut` and `watch_mut!`: one-time host edits of an existing scalar |
| [`crates/tuning-studio-api/src/embassy.rs`](https://github.com/hxyulin/tuning-studio/blob/ec2605a689aa87e375d1bcfbb7006f22ba83bff5/crates/tuning-studio-api/src/embassy.rs) | Optional Embassy 0.10 task profiler, up to 32 tasks, published as `tuning_studio.tasks` |
| [`crates/tuning-studio-api-macros/src/lib.rs`](https://github.com/hxyulin/tuning-studio/blob/ec2605a689aa87e375d1bcfbb7006f22ba83bff5/crates/tuning-studio-api-macros/src/lib.rs) | `#[derive(Watchable)]`, which generates a `Copy` snapshot struct; `#[watch(skip)]` leaves a field out |
| [`crates/tuning-studio-cli/src/main.rs`](https://github.com/hxyulin/tuning-studio/blob/ec2605a689aa87e375d1bcfbb7006f22ba83bff5/crates/tuning-studio-cli/src/main.rs) | All CLI commands and their probe options |
| [`crates/tuning-studio-cli/src/action.rs`](https://github.com/hxyulin/tuning-studio/blob/ec2605a689aa87e375d1bcfbb7006f22ba83bff5/crates/tuning-studio-cli/src/action.rs) | Commands a running session accepts, with flags and defaults |
| [`crates/tuning-studio-cli/src/api.rs`](https://github.com/hxyulin/tuning-studio/blob/ec2605a689aa87e375d1bcfbb7006f22ba83bff5/crates/tuning-studio-cli/src/api.rs) | Host side of `Watch`, `WatchMut` and `Param`: consistent reads and the request/reply exchange |
| [`crates/tuning-studio-cli/src/daemon.rs`](https://github.com/hxyulin/tuning-studio/blob/ec2605a689aa87e375d1bcfbb7006f22ba83bff5/crates/tuning-studio-cli/src/daemon.rs) | Session socket and its JSON line protocol |
| [`crates/tuning-studio-cli/src/tasks.rs`](https://github.com/hxyulin/tuning-studio/blob/ec2605a689aa87e375d1bcfbb7006f22ba83bff5/crates/tuning-studio-cli/src/tasks.rs) | Embassy task sampling and report text |
| [`crates/studio-dwarf/src/`](https://github.com/hxyulin/tuning-studio/tree/ec2605a689aa87e375d1bcfbb7006f22ba83bff5/crates/studio-dwarf/src) | ELF and DWARF library: parser, type table, path tree, task discovery, symbol comparison after a rebuild |
| [`extensions/vscode/src/`](https://github.com/hxyulin/tuning-studio/tree/ec2605a689aa87e375d1bcfbb7006f22ba83bff5/extensions/vscode/src) | Extension code: Cargo and `launch.json` import, CLI calls, live watch, plot and task views |
| [`extensions/vscode/examples/control-training-template.md`](https://github.com/hxyulin/tuning-studio/blob/ec2605a689aa87e375d1bcfbb7006f22ba83bff5/extensions/vscode/examples/control-training-template.md) | Example integration with existing PID fields, according to the README |
| [`firmware/select-lab/src/main.rs`](https://github.com/hxyulin/tuning-studio/blob/ec2605a689aa87e375d1bcfbb7006f22ba83bff5/firmware/select-lab/src/main.rs) | Embassy example with two tasks, a `plot-demo` feature and a `profiling` feature |
| [`firmware/type-lab/src/main.rs`](https://github.com/hxyulin/tuning-studio/blob/ec2605a689aa87e375d1bcfbb7006f22ba83bff5/firmware/type-lab/src/main.rs) | One static per value shape, to test reads and writes; `firmware/log-lab` does the same for RTT and defmt logs |

## To run it on your robot

- Chip: every lab `.cargo/config.toml` uses `STM32H723VGTx` and target `thumbv7em-none-eabihf`. Set your probe-rs chip name and Rust target there. `type-lab` runs through `probe-rs run`, the other labs through `tuning-studio run`.
- Memory and clock: each lab has its own `memory.x`, and `main.rs` assumes the 64 MHz reset clock (`set_reload(64_000 - 1)` for a 1 ms SysTick). Change both for another chip or clock.
- Your firmware: add `tuning-studio-api` to `Cargo.toml`, set `debug = 2` and `strip = "none"` in the release profile, and provide a `critical-section` implementation.
- Parameters: replace the lab's `SETPOINT`, `KP`, `KI` and `OUTPUT_LIMIT` in `firmware/tune-lab/src/main.rs` with your own names, defaults, ranges and units. `GAIN` and `TAU` there describe only the simulated motor.
- Data cache: if watched RAM is cached, place values in an uncached section: `section = "..."` in `watch!` and `watch_mut!`, or a plain `static` with `link_section` for a `Param`. The linker script must define it and startup must initialize it.
- Several probes: pass `--probe VID:PID:SERIAL`. The SWD clock defaults to 4000 kHz; change it with `--speed` (`ProbeArgs` in `crates/tuning-studio-cli/src/main.rs`).
- Task profiling (Embassy 0.10): enable the `embassy` feature, call `embassy::init` with your cycle counter and core frequency, then call `publish()` periodically from one task (`crates/tuning-studio-api/src/embassy.rs`).

## Worth reusing

- `crates/tuning-studio-api`: host-readable values and range-limited parameters for `no_std` Rust firmware. Needs a `critical-section` implementation.
- `crates/studio-dwarf`: ELF and DWARF symbol and type library, with C, C++ and Rust test files. Uses `gimli` and `object`.
- Request/reply exchange in `Param` and `api.rs`: a small protocol that could be rewritten in C firmware. The host finds the types and fields by name in DWARF.
- `Watch::set` and its `start`/`end` counters: a way to let a probe detect half-written values. Depends on a critical section and on the probe reading upward.
- `tests/fixtures/embassy_tasks/src/rm_task_stats.rs` in `crates/studio-dwarf`: per-task CPU time counters for Embassy on ARMv7-M, using the DWT cycle counter.
- `extensions/vscode/src/cargoConfig.ts`: finds the target, runner and chip in Cargo config files. Uses only Node's `path` module.

## Watch out

- No Windows support: `daemon.rs` uses Unix sockets and `libc::getuid`. The README lists only macOS and Linux.
- The firmware API is Rust only. C and C++ ELF files appear in the parser tests, but the range checks and whole-value guarantee need `Param` and `Watch` in the firmware.
- `set` on an ordinary variable writes its RAM directly, and `watch_mut!` has no range limits. Only `Param` clamps a value, and only if you declare a `range`. Take care with live motors.
- After the 500 ms timeout a request stays waiting. It takes effect when the firmware next calls `get()` or `sync()`, for example after you resume a halted core.
- `persist = "..."` only marks a parameter with a storage key. Your firmware must save `last()` to flash and call `restore()` at boot, or tuned gains are lost on reset.
- Watch names are linker symbols and must be unique. One call site shared by several motors or tasks is one static, so the last `watch!` wins and the next `watch_mut!` caller takes the edit.
- The `embassy` feature defines all seven Embassy trace hooks, so it cannot be linked with another provider such as `rm-task-stats`. Its poll times include interrupts.
- This tour saw 40 of 135 text files, some of them cut. `session.rs`, `trace.rs`, `memory.rs`, the GDB server and the extension's live watch and plot code were not shown.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
