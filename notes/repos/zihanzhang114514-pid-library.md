# PID_library: M3508 + C620 speed-loop PID in plain C, ported from USTC RoboWalker code

<!-- source: https://github.com/ZihanZhang114514/PID_library -->
<!-- section: embedded/drivers -->
<!-- about: Plain C speed-loop PID for the M3508 motor and C620 ESC, ported from USTC RoboWalker training code, with a Python script that adds it to Keil projects. -->

A small C library that closes the speed loop on one DJI M3508 motor through a C620 ESC. One call parses the 8-byte CAN feedback, runs the PID and returns the 2-byte current command. It is a port of a USTC RoboWalker training project, not tied to a robot type. A Python script adds it to Keil projects.

[Repository](https://github.com/ZihanZhang114514/PID_library) · Python · license: not stated · last change 2026-10-15

## What you need

- DJI M3508 motor
- DJI C620 ESC
- Microcontroller with a CAN bus and your own CAN driver; the README example uses STM32 HAL
- C compiler: Keil, IAR or GCC; code is stated to be C90 compatible
- Only `<stdint.h>` and `<stddef.h>`; no HAL or libm
- Optional: Python with tkinter for the import script
- Optional: Keil MDK-ARM project with a `.uvprojx` file

## Build and run

1. Keil import: close uVision, keep the script beside the library's `.c`, `.h` and `.md` files, run `python install_pid_library.py` and choose the folder that holds the `.uvprojx`, or pass that path as an argument.
2. Other toolchains: add `pid_motor.c` to the build and put `pid_motor.h` on the include path.
3. In the CAN receive callback, copy the 8 data bytes of the motor feedback frame (ID `0x200` + motor ID) into a buffer.
4. Call `PID_Motor_Init(pid, K_P, K_I, K_D, I_Out_Max, Out_Max, D_T)` once at power-up, with one `PID_Motor_t` per motor. The example uses limits of 2500 and `D_T` = 0.001 s.
5. Every control period, call `PID_Motor_Calc(&pid, feedback, target_omega, output)` with the target in rad/s.
6. Copy `output[0]` (high byte) and `output[1]` (low byte) into the motor's slot in CAN frame `0x200`, then send it. Channel 4 is bytes 6 and 7.
7. Tune with `PID_Motor_Set_Gains`: step the target between 50π and 100π rad/s and plot the speed. Raise P to steady oscillation, take Ziegler-Nichols starting values, then add I and D.
8. Call `PID_Motor_Reset(pid)` when the target jumps or the mode changes. It clears the integral and stored history to reduce the jolt.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/ZihanZhang114514/PID_library/blob/main/readme.md) | API, CAN frame layouts, usage example, parameter table and tuning advice, in Chinese |
| [`pid_motor.h`](https://github.com/ZihanZhang114514/PID_library/blob/main/pid_motor.h) | Types, macros and function declarations, with `extern "C"` guards for C++ projects |
| [`pid_motor.c`](https://github.com/ZihanZhang114514/PID_library/blob/main/pid_motor.c) | PID calculation, CAN feedback parsing and current command packing |
| [`install_pid_library.py`](https://github.com/ZihanZhang114514/PID_library/blob/main/install_pid_library.py) | tkinter or command-line script that adds the library to a Keil MDK-ARM project |

## Good to know

- The example sets all three gains to 0, so the motor will not move until you tune it. No tuned gains or test results are given.
- Speed loop only. The library reads just the rpm field and ignores rotor angle, torque current and temperature, so there is no position loop or overheat protection.
- Output is a signed 16-bit big-endian value, clamped to -16384 to +16384 (-20 A to +20 A). The example limit of 2500 is about 3 A.
- `target_omega` is compared with the rpm the motor reports, converted to rad/s. The README describes no gearbox conversion, so account for any reduction ratio yourself.
- `PID_Motor_Calc` must run at the period set in `D_T`, or the I and D terms will be wrong.
- Dead zone, variable-rate integration, integral separation, derivative-on-measurement and feedforward are set by writing struct fields after init. All default to 0 (off).
- Differs from the original C++ `Class_PID`: the integral limit uses the absolute value of `K_I`, which avoids faults when it is zero or negative, and the output clamp is new.
- The import script saves `*.uvprojx.bak` before editing and skips entries already present. It also copies `readme.md` into the project folder; a different existing readme is first saved as `readme.md.bak`.
- No license is stated. The README credits the PID algorithm to the USTC RoboWalker training project (`alg_pid.cpp`, yssickjgd, 2022). The repository was created and last changed on 2026-10-15.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
