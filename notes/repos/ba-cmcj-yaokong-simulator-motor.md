# YAYA: STM32H723 joystick control of one M3508 and one GM6020 with a simulated remote

<!-- source: https://github.com/BA-Cmcj/yaokong-simulator-motor -->
<!-- section: embedded/drivers -->
<!-- about: STM32H723 bench firmware that runs an M3508 and a GM6020 in speed or angle mode from joysticks simulated by a bundled VS Code extension. -->

Bench firmware by GitHub user BA-Cmcj that drives one M3508 and one GM6020 from two joysticks, in speed or angle mode. Stick values come from the bundled rc-tune VS Code extension, so no receiver is needed. It is a basic motor program, not full robot code; team and season are not stated.

[Repository](https://github.com/BA-Cmcj/yaokong-simulator-motor) · C · license: not stated · last change 2026-12-01

## What you need

- STM32H723VGT6 board, 64 MHz HSI clock, FDCAN1 on PD0/PD1 (Classic CAN, 1 Mbps)
- GM6020 motor set to ID 1 (command 0x1FF, feedback 0x205)
- M3508 motor with C620 ESC set to ID 1 (command 0x200, feedback 0x201)
- ST-Link debug probe
- Windows PC (the bundled extension is a win32-x64 build)
- VS Code with the bundled rc-tune 0.1.3 extension and an MCU AI Debug OpenOCD session
- Arm GNU toolchain, CMake, Ninja and OpenOCD on PATH
- PC-side GCC (the author uses MinGW) for the host tests

## Build and run

1. Build from the repository root: `cmake --preset Debug`, then `cmake --build build/Debug`. rc-tune needs the Debug build because Release has no debug symbols.
2. Flash: `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg -c "program build/Debug/YAYA.elf verify reset exit"`.
3. Optional test without a board: in `tools\host_test`, run `build_and_run.bat`. It covers 11 scenarios; exit code 0 means all passed.
4. Install `rc-tune-0.1.3-win32-x64.vsix` in VS Code and start an MCU AI Debug OpenOCD session with the Debug ELF.
5. In the rc-tune panel, add a stepped slider with values `0, 1` on output channel 1. 0 selects speed mode, 1 selects angle mode.
6. Enable the panel and center both sticks to arm. The left stick drives the M3508 and the right stick the GM6020: up/down sets speed, left/right sets angle.
7. If a motor turns the wrong way, set its `*_SPEED_SIGN` or `*_ANGLE_SIGN` to `-1` in `User/Inc/rc_map.h`.
8. To run without the remote, set `g_rc_map_enable` to 0 in Live Watch, then edit `g_m3508_run`, `g_m3508_mode` and the target variables by hand. The GM6020 works the same way.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/BA-Cmcj/yaokong-simulator-motor/blob/main/README.md) | Chinese guide: stick mapping, safety rules, build steps, watch variables, limits |
| `User/Inc/rc_map.h` | Deadzone, speed and angle ranges, slew rate, direction signs, stick-release behavior |
| `User/Src/rc_map.c` | Stick-to-target mapping, arming and link-loss logic |
| `User/Inc/motors.h` | PID gains, output limits, angle-mode speed caps, hold settings |
| `User/Src/motors.c` | Motor setup and targets, plus the project's only FDCAN receive callback |
| `User/Src/motor.c` | Closed-loop motor control |
| `User/Inc/motor.h` | Feedback timeout and hold-window settings |
| `User/Src/remote_control.c` | UART8 remote link and frame parser; change this for a real receiver |
| `User/Inc/remote_control.h` | `RC_State_t`, the struct type of `g_rc` that rc-tune writes |
| `tools/host_test/` | PC regression tests using the same motor, PID and mapping code |
| [`YAYA.ioc`](https://github.com/BA-Cmcj/yaokong-simulator-motor/blob/main/YAYA.ioc) | STM32CubeMX project for pins, clock and FDCAN |
| [`rc-tune-0.1.3-win32-x64.vsix`](https://github.com/BA-Cmcj/yaokong-simulator-motor/blob/main/rc-tune-0.1.3-win32-x64.vsix) | VS Code extension that simulates the remote |

## Good to know

- No license is stated, so reuse terms are unknown. The repository has 0 stars and was created and last changed on 2026-12-01.
- A real DR16 receiver will not work yet. The parser expects a custom 20-byte frame at 115200 baud, while DR16 sends inverted 18-byte DBUS frames at 100 kbps. Only the parsing layer of `remote_control.c` should need changing.
- Do not use rc-tune and a serial receiver together, since both write `g_rc`.
- The motors stay off at power-up until the link is valid, the panel is enabled and both sticks have been centered. A link fault, or 500 ms without a new sequence number, stops them. Motor feedback missing for over 100 ms forces zero output.
- The C620 holds its last current command when the MCU stops sending, so a debugger pause or reset can leave the M3508 pulling or moving. Keep a power switch within reach.
- Speed ranges are 500 to 1500 rotor rpm for the M3508 and 60 to 320 rpm for the GM6020. Full stick in angle mode is +/-360 degrees. Speed targets ramp at 3000 rpm/s, and the control loop runs at 1 kHz.
- Zero degrees is wherever the motor sits on arming or entering angle mode, and it is lost at power-off. Releasing the stick returns the motor to 0 by default; set `RC_ANGLE_CENTER_HOLD` to 1 to hold position instead.
- The M3508 gains favor smoothness: the README reports 1 to 3 s to reach 10 to 30 rpm.
- When porting code, call `Motors_Init()` before `HAL_FDCAN_Start()` and keep a single `HAL_FDCAN_RxFifo0Callback`, which is in `motors.c`. The README's build paths are the author's own Windows folders.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
