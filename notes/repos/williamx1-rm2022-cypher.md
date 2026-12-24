# Cypher: mecanum claw robot code and notes, Shanghai Jiao Tong University campus contest 2022

<!-- source: https://github.com/WilliamX1/RM2022-Cypher -->
<!-- section: embedded/robot-code -->
<!-- about: Code and notes for a remote-controlled mecanum robot with a servo claw, built for the 2022 Shanghai Jiao Tong University campus contest. -->

Embedded control code and working notes for a remote-controlled mecanum robot with a servo claw, built by one team for the Shanghai Jiao Tong University 2022 campus contest. It runs on the contest's official code framework. The robot competed in November 2021, but some tuning was left unfinished.

[Repository](https://github.com/WilliamX1/RM2022-Cypher) · C · 2022 · license: not stated · last change 2022-01-13

## What you need

- 4 mecanum wheels with 45 degree rollers
- 4 M3508 motors with C620 ESCs
- Main controller with PWM servo outputs and an SWD port (model not named in the README)
- Center board that distributes power and CAN to the ESCs and main controller
- Remote control, with its receiver on the center board's Dbus port
- Servos, 180 degree type by default; 270 degree type needs custom code
- USB to SWD programmer
- Battery and battery holder with its own switch

## Build and run

1. Connect the programmer from the PC's USB port to the SWD port on the main controller. Check the pin order first.
2. Set each C620 ID: short-press SET once to enter ID mode, press SET 1 to 8 times for the ID, wait 3 seconds, then power cycle the ESC.
3. In the `ChassisTask` file, match `MOTOR_ID_1` to `MOTOR_ID_4` for `CMFL`, `CMFR`, `CMBL` and `CMBR` to the number of blinks on each ESC.
4. Power on: short-press the battery button, long-press it, then turn on the switch on the battery holder. Reverse the order to power off.
5. Test forward, sideways and rotation separately. Correct the signs of `fbVelocity`, `lrVelocity` and `rtVelocity` for each wheel in `ChassisTask`.
6. Tune the shared chassis PID in `PID_Regulator_t`, raising values slowly. The three component maximums should add up to `outputMax`, which must not exceed 16384, the M3508 current command limit.
7. Define servos in `UserTask.cpp` with ID, start angle and angle limits. Set start positions in `UserInit()` and call each servo's `Handle()` in `UserHandle()`.
8. Test the emergency stop: the right switch in the down position stops the chassis and the user motors and servos.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/WilliamX1/RM2022-Cypher/blob/main/README.md) | Main guide in Chinese: wheel equations, PID, wiring, ESC IDs, servo setup, remote control logic and work log |
| [`Code/`](https://github.com/WilliamX1/RM2022-Cypher/tree/main/Code) | Robot code; the README refers to `ChassisTask`, `UserTask.cpp`, `ControlTask.cpp` and `Servo.cpp`, but their exact paths are not shown |
| [`resource/`](https://github.com/WilliamX1/RM2022-Cypher/tree/main/resource) | Linked PDFs in Chinese: the contest's embedded control framework manual and material from the second embedded control training session |
| [`Document/`](https://github.com/WilliamX1/RM2022-Cypher/tree/main/Document) | Contents not listed or described in the README |

## Good to know

- The README gives no build steps, toolchain, IDE or main controller model. The framework manual PDF in `resource/` is the most likely place to look.
- The README's wheel equations disagree: the rotation term for the back right wheel is negative in the formula but positive in the first code sample. That sample's left and right comments are also swapped for the front wheels.
- The second code sample, from `ChassisTask`, uses signs matched to the contest's official robot. Another robot may need different signs because of motor mounting.
- The rotation factor `aPLUSb`, which stands for the wheel geometry term a + b, is described as not yet tuned.
- Chassis motors use a single PID loop with shared gains: kp 60, ki 0, kd 0, so it is proportional control only as shown. The work log says PID tuning was unfinished on 2021-11-24.
- The main user loop runs every 1 ms. The throwing action is sequenced by a loop counter: the claw opens about 400 cycles after the arm servos start moving, with no position feedback shown.
- Servo angles such as 100 (claw open) and 158 (claw closed) are specific to this robot and must be reset for another build.
- The README says 24 teams entered; this team reached the knockout stage in 16th place, then finished second in an alliance with the 12th-place team. The GitHub tagline claims first prize.
- No license is stated. The last change was on 2022-01-13. The README shows no shooter, gimbal or auto-aim code.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
