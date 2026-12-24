# Code tour: rm_motors_can: SocketCAN driver for GM6020, M3508 and M2006 motors in Rust, C and C++

<!-- source: https://github.com/mjforan/rm_motors_can -->
<!-- section: embedded/drivers -->
<!-- about: Rust library with C and C++ bindings that commands GM6020, M3508 and M2006 motors and reads their feedback from a Linux computer over SocketCAN. -->

A Rust library with a C/C++ wrapper that commands DJI motors and reads their feedback from a Linux computer over SocketCAN, with no embedded controller in between. The driver is one source file, with one Rust and one C++ example. It has no closed-loop control, no tests in the tree, and several open TODOs.

[Repository](https://github.com/mjforan/rm_motors_can) · license: MPL-2.0 · commit `c28d9df` of 2025-09-28

## How it runs

1. `init_bus` in `rm_motors_can/src/lib.rs` opens the CAN interface (for example `can0`) and listens for 100 ms. If it sees a motor command ID such as `0x1ff` or `0x200`, it returns an error because another program is already driving the bus.
2. `init_bus` then sets a filter for IDs `0x200` to `0x20F`, stores the socket in a shared `RmMotorsCan` struct, waits 5 ms and calls `rx_fb` once to fill the first feedback values.
3. `init_motor` in `rm_motors_can/src/lib.rs` stores a `MotorType` and `CmdMode` for each motor ID. It rejects `Voltage` and `Velocity` for M3508 and M2006, and rejects ID pairs that would share CAN addresses.
4. Your program calls `set_cmd(id, cmd)` in volts, amps, rad/s or N*m, depending on the mode. Velocity is only a scaled voltage and torque a scaled current. `RmMotorsCan.commands` holds them as `i16`. Its body in `rm_motors_can/src/lib.rs` was not shown.
5. Your program calls `run_once` in a loop (every 10 ms in the examples). In `rm_motors_can/src/lib.rs` it first calls `rx_fb`, then works out which command frames are needed from mode, ID range and motor type. The sending code was not shown.
6. `rx_fb` in `rm_motors_can/src/lib.rs` empties the socket buffer with a 1 microsecond timeout, turns each CAN ID into a motor ID, and saves position, velocity, current, temperature and a timestamp.
7. `get_state(id, field)` in `rm_motors_can/src/lib.rs` returns the last saved value in rad, rad/s, A or degrees C. It returns an error for M2006 current and temperature.
8. `cleanup(period_ms)` in `rm_motors_can/src/lib.rs` starts one thread per active motor and steps its command toward zero by 0.2 (V or A) each period, then sends 0. With `period_ms` = 0 it sends 0 at once.
9. For C and C++, `src/lib.rs` exposes the same functions through a raw `RmMotorsCan` pointer. Errors are printed and returned as -1, or as a null pointer from `init_bus`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/mjforan/rm_motors_can/blob/c28d9dfe960205a8f1931904f4223725fe152d16/README.md) | Limits and units per motor, hardware setup, build commands, and how to change the GM6020 control mode in RoboMaster Assistant. |
| [`rm_motors_can/examples/rm_motors_can_test.rs`](https://github.com/mjforan/rm_motors_can/blob/c28d9dfe960205a8f1931904f4223725fe152d16/rm_motors_can/examples/rm_motors_can_test.rs) | Rust example and the best first read: one GM6020, ID 1, on `can0`, voltage ramps, feedback bar chart, Ctrl-C handler. |
| [`rm_motors_can/src/lib.rs`](https://github.com/mjforan/rm_motors_can/blob/c28d9dfe960205a8f1931904f4223725fe152d16/rm_motors_can/src/lib.rs) | The whole driver: CAN IDs, scaling constants, `CmdMode`, `MotorType`, `FbField`, `init_bus`, `init_motor`, `set_cmd`, `run_once`, `rx_fb`, `get_state`, `cleanup`. |
| [`rm_motors_can/Cargo.toml`](https://github.com/mjforan/rm_motors_can/blob/c28d9dfe960205a8f1931904f4223725fe152d16/rm_motors_can/Cargo.toml) | Pure Rust crate `rm_motors_can` 0.1.0. Depends on `socketcan` 3.3.0 and `embedded-can` 0.4.1. |
| [`src/lib.rs`](https://github.com/mjforan/rm_motors_can/blob/c28d9dfe960205a8f1931904f4223725fe152d16/src/lib.rs) | C/C++ wrapper: `init_bus` by hand, the other functions through the `generate_wrapper!` macro. |
| [`examples/rm_motors_can_test.cpp`](https://github.com/mjforan/rm_motors_can/blob/c28d9dfe960205a8f1931904f4223725fe152d16/examples/rm_motors_can_test.cpp) | C++ version of the example, using the generated header `include/rm_motors_can.hpp`. |
| [`examples/rm_motors_can_test_cpp.rs`](https://github.com/mjforan/rm_motors_can/blob/c28d9dfe960205a8f1931904f4223725fe152d16/examples/rm_motors_can_test_cpp.rs) | Small Rust launcher that runs the C++ example through `cpp_example()` in the wrapper library. |
| [`Cargo.toml`](https://github.com/mjforan/rm_motors_can/blob/c28d9dfe960205a8f1931904f4223725fe152d16/Cargo.toml) | Wrapper crate `rm_motors_can_cpp`. Builds a static library, a dynamic library and a Rust library. |
| [`build.rs`](https://github.com/mjforan/rm_motors_can/blob/c28d9dfe960205a8f1931904f4223725fe152d16/build.rs) | Runs `cargo expand`, generates the C and C++ headers with `cbindgen`, and compiles the C++ example. |
| [`cbindgen_c.toml`](https://github.com/mjforan/rm_motors_can/blob/c28d9dfe960205a8f1931904f4223725fe152d16/cbindgen_c.toml) | C header settings, with a commented-out `[export]` block for name prefixes. |
| [`cbindgen_cpp.toml`](https://github.com/mjforan/rm_motors_can/blob/c28d9dfe960205a8f1931904f4223725fe152d16/cbindgen_cpp.toml) | C++ header settings. Puts everything in the namespace `rm_motors_can`. |

## To run it on your robot

- CAN interface: pass your own name to `init_bus`. The examples use the constant `CAN_INTERFACE` = `can0`. No bitrate setting appears in the source shown, so set up the interface in Linux first.
- Motor IDs and types: call `init_motor` once per motor. In the example you use, change `ID` (1) and the `MotorType::GM6020` argument. Valid IDs are 1 to 7 for GM6020 and 1 to 8 for M3508 and M2006.
- Control mode: choose `CmdMode` in `init_motor`. For GM6020 it must match the "enable current ring" parameter in RoboMaster Assistant. M3508 and M2006 accept only `Current` or `Torque`.
- Examples with M3508 or M2006: change `CmdMode::Voltage` to `Current` and lower `MAX`. It comes from `V_MAX` (24), so the ramp would ask for 24 A, above the 20 A and 10 A limits. Also check the final command of 2.
- Bus layout: GM6020 ID 1-4 cannot share a bus with M3508 or M2006 ID 5-8. `init_motor` also rejects those if GM6020 ID 5 was set up first, so set up GM6020 last. Do not give two motors the same ID: each ID has one slot.
- Gear ratio: none is applied in `get_state`. For geared motors, convert position and velocity to the output shaft in your own code. Position covers one turn only (0 to 8191 counts), with no turn counting.
- Torque scale: check `nm_per_a` in `rm_motors_can/src/lib.rs` against your motors. The M3508 (0.353 N*m/A) and M2006 (0.338 N*m/A) values are marked as approximated from datasheet graphs.
- Loop timing: the examples call `run_once` every `INC` = 10 ms and use `cleanup` with a 5 ms period. Set both for your own controller.

## Worth reusing

- The `rm_motors_can/` crate alone, for Rust programs. It needs Linux SocketCAN and the `socketcan` and `embedded-can` crates, and skips the C++ build steps.
- The C/C++ library from the root crate, for C++ programs. The README suggests Corrosion to link it from CMake. It needs `cargo-expand` and a C++ compiler to build.
- The CAN ID and scaling values at the top of `rm_motors_can/src/lib.rs`: command and feedback IDs, `i_max`, `i_cmd_max`, `V_CMD_MAX`. They need only the `MotorType` enum.
- The feedback parser in `rx_fb`: ID mapping and byte order for all three motors. Easy to copy into another language.
- The start-up check in `init_bus` that refuses to run when another program is already sending motor commands. Depends only on a CAN socket.
- The `generate_wrapper!` macro in `src/lib.rs` with `build.rs`: a pattern for giving a Rust library C and C++ headers. Depends on `cbindgen` and `cargo-expand`.

## Watch out

- The examples ramp a GM6020 to +24 V and then to -24 V, and then hold 2 V until Ctrl-C. Secure the motor and leave it unloaded before running them.
- `init_bus` calls `read_frame()` in its 100 ms check and no read timeout is set in the code shown. On a silent bus it may wait forever. Power the motors before starting the program.
- `run_once` stops if `rx_fb` fails. `rx_fb` returns "Motor N never responded" before it reads new frames, so one motor silent during `init_bus` blocks commands to all motors. Power all motors first, and restart the program if this happens.
- No command timeout is visible. Feedback older than 100 ms only prints a warning. If your code stops calling `set_cmd` while `run_once` keeps running, expect the last command to stay active.
- `init_motor` does not check the ID range. ID 0, the factory setting, or an ID above 8 gives an invalid array index and the program panics. Set a valid ID on the motor first.
- The filter lets ID `0x200` through, but `rx_fb` turns it into motor ID 0 and an invalid array index. If another node sends M3508 commands after start-up, the program panics.
- In C and C++, `get_state` returns -1 on error, which is also a valid reading. Before any feedback arrives it returns 0. No function to free the handle is visible, even after `cleanup`.
- Root crate build: install `cargo-expand` first and use `--release`. The README says other builds stall. `build.rs` always compiles the C++ example into the library, and the headers exist only after a build.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
