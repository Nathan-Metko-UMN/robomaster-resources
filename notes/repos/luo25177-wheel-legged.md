# wheel-legged: C firmware for a five-bar wheel-legged balancing robot (Luo25177)

<!-- source: https://github.com/Luo25177/wheel-legged -->
<!-- section: embedded/balance-control -->
<!-- about: C firmware on uC/OS-II for a five-bar wheel-legged balancing robot with LQR and leg PID, plus MATLAB files and a tuning log; roll, yaw, and jump control are unfinished. -->

Embedded control firmware by GitHub user Luo25177 for a two-wheeled robot with five-bar legs, the layout used by RoboMaster balancing infantry. It stands and balances with an LQR body controller plus leg-length PID. Roll, yaw, and jump control are not finished. Team and season are not stated.

[Repository](https://github.com/Luo25177/wheel-legged) · C · license: not stated · last change 2025-09-17

## What you need

- 4 T-Motor joint motors on CAN1 (an AK80-6 motor manual is included)
- 2 DJI wheel motors on CAN2 (the notes mention the M3508)
- Bluetooth link on USART1 to the remote main controller
- Sensor on USART2 (model not stated)
- uC/OS-II (in `uCOSII/`)
- Keil, named in the log as the original toolchain (version not stated)
- Files in `matlab_compute/` suggest MATLAB for the model calculations (version not stated)

## Build and run

1. Set compiler optimization to `-O0`. The author warns that higher levels such as `-O2` hinder debugging and may stop the board from accepting a download.
2. Set joint motor IDs: 1 left front, 2 left rear, 3 right front, 4 right rear. Wheel motor IDs in the code: 0 right, 1 left.
3. Fit a hard stop on the legs so the joint motors start from a known position. The usual zero convention is `angle1` = 180 degrees (front) and `angle4` = 0 degrees (rear).
4. Check link lengths, wheel radius, reduction ratio, and the sign of every motor and torque before powering the robot.
5. Test the control code in simulation first, as the author advises. The file list shows no obvious simulation project.
6. Tune in this order: leg-length PID (`L0PID`), leg-split PID (`splitpid`), balance on the ground, then roll PID and yaw PID.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/Luo25177/wheel-legged/blob/master/readme.md) | Design notes, sign conventions, serial packet format, pitfalls, and dated tuning log (Chinese) |
| [`Main/`](https://github.com/Luo25177/wheel-legged/tree/master/Main) | By name, the main program |
| [`Chassis/`](https://github.com/Luo25177/wheel-legged/tree/master/Chassis) | By name, chassis and leg control code |
| [`Motor/`](https://github.com/Luo25177/wheel-legged/tree/master/Motor) | By name, drivers for the T-Motor and DJI motors |
| [`Sensor/`](https://github.com/Luo25177/wheel-legged/tree/master/Sensor) | By name, sensor code |
| [`Filter/`](https://github.com/Luo25177/wheel-legged/tree/master/Filter) | By name, signal filters |
| [`PRO/`](https://github.com/Luo25177/wheel-legged/tree/master/PRO) | Probably the project files; not described in the README |
| [`matlab_compute/`](https://github.com/Luo25177/wheel-legged/tree/master/matlab_compute) | MATLAB files for the model calculations |
| [`VMC.dwg`](https://github.com/Luo25177/wheel-legged/blob/master/VMC.dwg) | Drawing, by name for virtual model control of the leg |
| [`wheelfoot_analyze.dwg`](https://github.com/Luo25177/wheel-legged/blob/master/wheelfoot_analyze.dwg) | Drawing for analysis of the wheel-legged mechanism |
| [`compressed_Ascento_Paper.pdf`](https://github.com/Luo25177/wheel-legged/blob/master/compressed_Ascento_Paper.pdf) | Paper on the Ascento two-wheeled jumping robot |
| [`Balance_Control_of_a_Novel_Wheel-legged_Robot_Design_and_Experiments.pdf`](https://github.com/Luo25177/wheel-legged/blob/master/Balance_Control_of_a_Novel_Wheel-legged_Robot_Design_and_Experiments.pdf) | Paper on wheel-legged balance control, listed as a reference |

## Good to know

- No license is stated. The README also gives no board or MCU model, wiring diagram, or build and flash steps.
- Final link lengths: l1 and l4 0.18, l2 and l3 0.336, l5 0.24 (units not given, presumably meters). For another robot, change these, the wheel radius, masses, and inertias, then recompute the LQR gains.
- The checklist marks leg-length PID, leg-split PID, ground balance, and liftoff detection as done. Roll PID, yaw PID, whole-body control, and jumping are open.
- Shaking was traced largely to slow motor control and feedback. Doubling the CAN messages per send and raising the control rate mostly fixed it, though the log reports shaking again later.
- Keep the legs light. With heavy links, confidence in the fitted gain coefficients was only 0.02; at a leg mass of 0.1 of body mass it exceeded 95%. Wheel mass and inertia had almost no effect.
- Control each leg's length separately, not from the average. The D gain needed on the ground was much larger than on the test stand, and overly large leg PID output reduced stability.
- Wrong motor signs and a wrong wheel radius each caused major failures. The author advises deriving the model yourself and weighing every part to get accurate inertias from SolidWorks.
- Update state variables and compute each PID only once per cycle; a double update caused violent shaking. Use `atan2f` instead of `atan` to avoid division by zero.
- The author later ported the code to another board without Keil and calls this version incomplete, so it may lag behind that port. The README does not link to the port.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
