# RM_first_exam: GM6020 sine tracking demo for RoboMaster board type C

<!-- source: https://github.com/shaojun1111/RM_first_exam -->
<!-- section: embedded/drivers -->
<!-- about: STM32F407 board type C demo that makes one GM6020 follow a sine in speed or position at 1 kHz, with PID control, a watchdog and Ozone plotting. -->

Firmware for one bench-mounted GM6020 motor that follows a sine wave in speed or position at 1 kHz. Written by Li Shaojun as a recruiting test for an embedded control group; the team is not named. It is a single-motor exercise, not robot code.

[Repository](https://github.com/shaojun1111/RM_first_exam) · C · license: not stated · last change 2026-10-12

## What you need

- RoboMaster development board type C (STM32F407IGHx)
- 1x GM6020 motor, DIP switches set to ID 1
- 24 V supply through XT30
- J-Link debugger (the board has none built in)
- CMake with preset support
- Arm GNU toolchain (`arm-none-eabi`), version not stated
- SEGGER Ozone for plotting

## Build and run

1. Fix the motor down firmly before applying 24 V.
2. Wire the 2-pin CAN1 port: pin 1 is CANL, pin 2 is CANH. CANH goes to the GM6020 red wire, CANL to the black wire.
3. Set motor DIP switch 1 ON for ID 1 and switch 4 ON for the 120 ohm terminator. One green flash per second confirms ID 1.
4. Connect the J-Link to SWD header J8: A = SWDIO, B = SWCLK, C = GND, D = 3.3 V.
5. At the top of `User/Src/ControlTask.cpp`, set `CTRL_MODE` to 0 for position or 1 for speed, then adjust the sine amplitude, frequency and PID macros.
6. Build with `cmake --preset Debug`, then `cmake --build --preset Debug`. The output is `build/Debug/C_project_first.elf`.
7. Load the ELF through the J-Link. For a hex file, convert it with `arm-none-eabi-objcopy -O ihex`.
8. In the Ozone Data Sampling window, plot `g_ref` against `g_meas_pos` (position mode) or `g_meas_vel` (speed mode).

## Where things are

| Path | What is there |
|---|---|
| `User/Src/ControlTask.cpp` | Control task, with all tunable macros at the top |
| `User/Src/Pid.cpp` | PID controller with output limit and anti-windup |
| `User/Src/Gm6020.cpp` | GM6020 motor code |
| `User/Inc/` | Headers `Gm6020.h`, `Pid.h` and `ControlTask.h` |
| [`Core/`](https://github.com/shaojun1111/RM_first_exam/tree/main/Core) | STM32CubeMX generated code, meant to stay mostly unedited |
| [`C_project.ioc`](https://github.com/shaojun1111/RM_first_exam/blob/main/C_project.ioc) | STM32CubeMX project file |
| [`CMakeLists.txt`](https://github.com/shaojun1111/RM_first_exam/blob/main/CMakeLists.txt) | Build file that enables C++ and adds the User sources |
| [`tiaoshi.jdebug`](https://github.com/shaojun1111/RM_first_exam/blob/main/tiaoshi.jdebug) | Debugger project file, by its extension for SEGGER Ozone |

## Good to know

- Position mode is a cascade: the position loop outputs a target speed and the speed loop outputs a voltage. Speed mode uses only the speed loop.
- TIM6 sets the 1 kHz control period. Commands go out as voltage in CAN1 standard frame `0x1FF`; feedback arrives on `0x204 + ID`.
- The PIDs are positional form, with output limits and integral back-off against windup.
- The independent watchdog (IWDG) times out after about 0.8 s and is fed at 1 kHz. The README describes no other protection, such as handling for lost motor feedback.
- Changing between speed and position mode requires a rebuild, because `CTRL_MODE` is a compile-time macro.
- Use the Debug build when plotting, so that the variable symbols are kept for Ozone.
- The README gives no tracking error, plots or default PID and sine values. Check the gains in the source before powering the motor.
- No license is stated.
- To use another motor ID, change both the DIP switches and `GM6020_ID`. The README covers only one motor.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
