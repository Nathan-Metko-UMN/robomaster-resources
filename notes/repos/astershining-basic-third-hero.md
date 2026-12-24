# Basic_Third_Hero: dual-board hero robot firmware on STM32F407 (2026, team not known)

<!-- source: https://github.com/asterShining/Basic_Third_Hero -->
<!-- section: embedded/robot-code -->
<!-- about: Dual-board STM32F407 hero firmware with six-friction-wheel shooter, gimbal feedforward, mecanum power control with supercapacitor, referee UI and H.264 forwarding. -->

Embedded control firmware for a RoboMaster hero, split into a gimbal board project and a chassis board project linked over CAN. It covers operator input, gimbal, six-friction-wheel shooter, mecanum chassis, power control, referee UI and video forwarding. The README describes it as a full system for a real robot; the team is not named.

[Repository](https://github.com/asterShining/Basic_Third_Hero) · C · 2026 · license: not stated · last change 2026-06-05 · **[Code tour](../code-tours/astershining-basic-third-hero.md)**

## What you need

- Two STM32F407 boards, one for the gimbal and one for the chassis (flash script default device: STM32F407IGHx)
- CAN link between the two boards
- SEGGER J-Link probe over SWD, with the J-Link tools
- SEGGER Ozone for debugging
- CMake 3.22 or newer, with Ninja or Make
- arm-none-eabi-gcc on Windows or Linux
- DT7 remote and/or VT03 video link for operator input
- Mecanum chassis; drivers are included for DJI, DM and HT motors and servos
- Supercapacitor module and referee system for the power control functions

## Build and run

1. Install CMake, `arm-none-eabi-gcc`, Ninja or Make, the J-Link tools and Ozone.
2. Configure the chassis board: `cmake -S chassis -B build/chassis -G Ninja -DCMAKE_BUILD_TYPE=Debug`
3. Build it: `cmake --build build/chassis`
4. Configure the gimbal board: `cmake -S gimbal -B build/gimbal -G Ninja -DCMAKE_BUILD_TYPE=Debug`
5. Build it: `cmake --build build/gimbal`
6. Before flashing, check the ELF path in each `jlink.sh`. The README says it writes `build/basic_framework.elf`, while the build commands above output to `build/chassis` and `build/gimbal`.
7. Flash each board from its own folder: `cd chassis`, run `./jlink.sh`, then `cd ../gimbal` and run `./jlink.sh`. Defaults are SWD at 4000 kHz.
8. To debug, load that board's `basic_framework.elf` in Ozone over J-Link to watch variables, plot curves and read RTT logs.

## Where things are

| Path | What is there |
|---|---|
| `gimbal/application/cmd/` | Input arbitration and whole-robot commands: DT7, VT03 keyboard and mouse, offline protection, spinning, muzzle speed selection |
| `gimbal/application/gimbal/` | Yaw and pitch control: cascaded PID, software limits, pitch calibration, model-based feedforward |
| `gimbal/application/shoot/` | Shooter: six friction wheels, feeder wheel position loop, single-shot state machine, stall recovery |
| `gimbal/modules/video_link/` | VT03 video link input: keyboard, mouse and custom control data |
| `gimbal/modules/custom_image_bridge/` | Takes raw H.264 from the onboard computer over USB CDC and forwards it as referee system 0x0310 data |
| `chassis/application/chassis/` | Mecanum kinematics, gimbal following, spinning, slope compensation, chassis state |
| `chassis/application/chassis/island_action` | Reserved control logic for a front track and rear lift used to climb the island |
| `chassis/modules/motor/` | DJI, DM, HT and servo drivers, plus the chassis power control entry point |
| `chassis/modules/super_cap/` | Supercapacitor interface and dynamic chassis power budget |
| `chassis/modules/referee/` | Referee system parsing and operator client UI |
| [`tools/`](https://github.com/asterShining/Basic_Third_Hero/tree/main/tools) | Debugging and data processing scripts |

## Good to know

- All inputs go through `robot_cmd` on the gimbal board. Gimbal, shooter and chassis modules only execute its commands, so a new input source should be added there.
- The chassis board returns motion state, power state and referee data to the gimbal board over `CANComm`.
- Gimbal feedforward adds gravity, inertia, friction, centrifugal and coupling terms to the PID output. Expect to re-identify these for a different gimbal.
- The power budget uses the referee power limit, buffer energy and supercapacitor state.
- The shooter detects friction wheel speed drops, counts single shots and recovers from feeder wheel stalls. It also outputs debug data for tuning.
- The island climbing code is a reserved interface enabled by conditional compilation, not described as a finished feature.
- The README gives no measured results, wiring, CAN ID table, motor list or tuning values. Board model and mechanical design are not stated either.
- No license is stated, so reuse terms are unclear. Ask the author before reusing the code.
- The README is in Chinese. It also mentions a separate VSCode and Ozone guide inside the project, but does not give its location.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
