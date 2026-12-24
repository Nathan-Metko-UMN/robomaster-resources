# Shanhai Mas 2024 mecanum infantry firmware with chassis power limiter

<!-- source: https://github.com/zpclyn/Mas2024_Infantry_Control -->
<!-- section: embedded/robot-code -->
<!-- about: Bare-metal STM32F4 firmware for a 2024 mecanum infantry, with a well-explained chassis power limiter based on buffer energy, speed gain and current caps; auto-aim is a stub. -->

Embedded control code V1.0 for infantry robot no. 4 of team Shanhai Mas (Hebei University of Technology), 2024 season. It has separate gimbal and chassis parts and runs bare-metal on ST's standard library. It drove at RMUL and RMUC 2024. Auto-aim is only an unused interface.

[Repository](https://github.com/zpclyn/Mas2024_Infantry_Control) · Mas robot (Hebei University of Technology) · 2024 · license: No commercial use (stated in README) · last change 2024-11-28

## What you need

- STM32F4 main controllers with a 12 MHz crystal (indexed as RoboMaster C boards), one each for gimbal and chassis
- Keil and the STM32F4 standard peripheral library
- GM6020 motors for yaw and pitch
- Four-motor mecanum chassis (motor and ESC model not stated in the README)
- Friction wheels and a feeder wheel, both under speed PID
- Remote control receiver or video link for operator input
- Referee system connection for power limit, buffer energy and robot ID
- Supercapacitor module that accepts a power setpoint
- DJI attitude library: `AHRS.lib`, `AHRS_middleware.c`, `user_lib.c` and headers

## Build and run

1. Open the separate Keil projects for the chassis and gimbal boards. They are in the source folder, which has a Chinese name. The README gives no build or flash steps.
2. Wire the robot from the wiring diagram in the README (an image).
3. Check the clock settings: HSE 12 MHz in `stm32f4xx.h`; `PLL_M` 6, `PLL_N` 168, `PLL_P` 2, `PLL_Q` 4 in the system clock file.
4. If you port the attitude code, add the AHRS files and include path, define `ARM_MATH_CM4,__FPU_PRESENT=1U`, and comment out the `__FPU_PRESENT` define at line 183 of `stm32f4xx.h`.
5. To test without a referee system, comment out `while(RefereeSystem_RobotID==0);` in `RefereeSystem_Init` (`RefereeSystem.c`). Defaults are then 80 W and 30 J of buffer energy, with the shooter treated as powered.
6. Choose remote control or video link before power-on and do not switch while running.
7. Turn on the friction wheels with Q or the left remote switch at 1, then fire with the left mouse button or the remote's dial. The feeder wheel is blocked while the friction wheels are off.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/zpclyn/Mas2024_Infantry_Control/blob/main/README.md) | Control map, chassis kinematics, power limiter code and formulas, attitude library port, clock changes, known problems (Chinese) |
| [`IMAGE/`](https://github.com/zpclyn/Mas2024_Infantry_Control/tree/main/IMAGE) | Image folder; the README includes a wiring diagram, coordinate frames, power limiter plots and a clock tree |

## Good to know

- The power limiter has three loops. The power limit scales with buffer energy, a speed gain adjusts to measured power, and a total motor current cap tightens as power nears the limit or the buffer runs low.
- The current cap assumes a 24 V supply. The author says the real voltage differs, so the current-to-power ratio is inexact and the formula has much room for improvement.
- Leaving spinning mode uses a transition state with a lower follow-speed limit, to avoid the current surge from motor reversal. Moving while spinning cuts translation to 50% and rotation to 60%.
- Auto-aim does nothing: the right mouse button and a yaw/pitch data frame exist, but integration with the vision group was never done.
- Known control problems: slow chassis follow with twisting in turns, noticeable mouse lag, small low-frequency shake on pitch and yaw, and no reliable switching between remote and video link.
- Known hardware problems: a projectile can wedge in the pitch GM6020 and stall it, which happened at a regional, and there is no stall protection. IST8310 magnetometer startup sometimes fails and raises an alarm.
- The RMUL version had no power limiter and often exceeded the power limit. The limiter was added for RMUC, where the author says a pitch angle problem held the robot back.
- For another robot, change the wheel radius, chassis dimensions, yaw center encoder value and PID gains. The author warns against changing timer and interrupt priorities, because the robot can run out of control.
- No standard license file is listed. The README reserves ownership to the university's team and forbids commercial use.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
