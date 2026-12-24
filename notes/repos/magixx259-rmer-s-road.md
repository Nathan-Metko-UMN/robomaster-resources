# M2006 Bench Firmware: single-motor test firmware for RoboMaster Type A board (STM32F427)

<!-- source: https://github.com/magixx259/Rmer-s-road -->
<!-- section: embedded/drivers -->
<!-- about: Prebuilt STM32F427 Type A board firmware to bench test one M2006 motor with a C610 ESC, by automatic ramp or DR16 stick; source needs external HAL files to build. -->

Minimal bench test firmware that spins one DJI M2006 motor through a C610 ESC over CAN. It has two versions the author reports as verified: an automatic ramp cycle and DR16 stick control of open-loop current. It is not robot firmware. Team not stated.

[Repository](https://github.com/magixx259/Rmer-s-road) · C · license: not stated · last change 2026-12-15

## What you need

- RoboMaster Development Board Type A (STM32F427)
- DJI M2006 motor with C610 ESC, set to ID 1
- ST-Link connected over SWD
- OpenOCD for flashing
- DT7 remote and DR16 receiver (bench2 only)
- To build: ARM GNU Toolchain, CMake, Ninja
- To build: external STM32 HAL and board support files, not included
- Windows command prompt for the .cmd scripts

## Build and run

1. Fix the motor in place or lift the chassis, and keep hands and cables clear. Turn power off before wiring CAN, the ESC or the motor. Use a low current for the first test.
2. Connect the C610 to CAN1 (`PD0` = RX, `PD1` = TX) with common ground and correct termination, and set the motor ID to 1.
3. Connect the ST-Link to the Type A board over SWD, then run `cd bench-fw`.
4. Test without a remote: `flash_any.cmd bench1\bench1.hex`. The cycle is 1 s stop, 2 s ramp up, 4 s run, 2 s ramp down, 2 s stop, repeated.
5. Test with a remote: plug the DR16 into the board's DBUS port, check that it is paired with the DT7 (solid green light), then run `flash_any.cmd bench2\bench2.hex`.
6. In bench2, right stick up gives positive current and down gives negative current. Centering the stick sets the current to 0.
7. To build from source, supply the missing HAL and board files, correct the absolute paths in `CMakeLists.txt`, then run `build.cmd` in `bench-fw`.
8. Run `flash.cmd` to write `build/bench.hex` with OpenOCD. It verifies the write and resets the board.

## Where things are

| Path | What is there |
|---|---|
| `bench-fw/bench_main.c` | Main source file of the remote-controlled version |
| `bench-fw/dr16.c` | DR16 receiver source, with header dr16.h |
| `bench-fw/CMakeLists.txt` | Build file with absolute paths from the author's computer |
| `bench-fw/build.cmd` | Build script |
| `bench-fw/flash.cmd` | Flashes build/bench.hex with OpenOCD, verifies and resets |
| `bench-fw/flash_any.cmd` | Flashes the hex file given as an argument |
| `bench-fw/bench1/bench1.hex` | Prebuilt automatic ramp cycle, no remote needed |
| `bench-fw/bench2/bench2.hex` | Prebuilt DR16 stick control of open-loop current |
| `bench-fw/bench2/m2006-bench-record.md` | Test record: verified motor ID, CAN interface and results |
| `bench-fw/build/bench.hex` | Compiled firmware for the remote-controlled source |

## Good to know

- A fresh clone does not build: the STM32 HAL and board support files are missing, and `CMakeLists.txt` uses absolute paths from the author's computer. The prebuilt hex files can be flashed without building.
- The README names source files only for the remote-controlled version. It does not say where the source of the automatic cycle (bench1) is.
- The current command is CAN standard frame `0x200`, bytes 0-1 (first motor slot). Motor feedback arrives on frame `0x201`. Only motor ID 1 is listed as verified.
- bench2 sets the output current to 0 if no remote signal arrives for 100 ms. The author warns against changing this protection to force output without a remote link.
- Control is open-loop current only. Speed PID, four-wheel ID and direction checks, mecanum inverse kinematics and MPU6500 attitude estimation are listed as next steps.
- Forward means positive current. Whether the shaft turns clockwise or counterclockwise depends on how the motor is mounted.
- DBUS uses USART1 on the Type A board: `PB7` = RX, `PB6` = TX.
- The README does not give the test current level, toolchain versions or measured results. It refers to the test record for results.
- No license is stated. The repository was created 2026-09-06 and last changed 2026-12-15.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
