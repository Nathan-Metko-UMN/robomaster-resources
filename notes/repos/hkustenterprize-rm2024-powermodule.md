# RM2024-PowerModule: chassis power control code, HKUST ENTERPRIZE, season 2024

<!-- source: https://github.com/hkustenterprize/RM2024-PowerModule -->
<!-- section: embedded/chassis-control -->
<!-- about: C++ chassis power limiter from HKUST ENTERPRIZE (2024) for mecanum, omni, swerve and wheel-legged robots, with online motor model fitting and supercapacitor energy control. -->

C++ source from HKUST's ENTERPRIZE team that keeps a chassis within the referee system power limit by predicting motor power and capping wheel torque. It covers mecanum, omni, swerve and wheel-legged chassis. It is a set of source files plus a derivation, not a full firmware project.

[Repository](https://github.com/hkustenterprize/RM2024-PowerModule) · C++ · ENTERPRIZE (Hong Kong University of Science and Technology) · 2024 · license: not stated · last change 2024-09-24 · **[Code tour](../code-tours/hkustenterprize-rm2024-powermodule.md)**

## What you need

- Chassis motors that report torque and speed; the motor's torque constant and command scaling from its manual
- Referee system link for power limit, buffer energy and robot level
- Supercapacitor module that reports real-time chassis power and remaining energy (used for fitting and the energy loop)
- An embedded controller able to run a 1000 Hz task; the board and RTOS are not named

## Build and run

1. Copy the folder for your chassis type (`Mecanum_and_Omni/`, `SteeringGear/` or `Balance/`) and `Utils/` into your own firmware project.
2. Convert motor feedback and commands to Nm using the torque constant and protocol scaling from the motor manual.
3. Measure static loss k3: disable all chassis motors and average the chassis power reported by the referee system or supercapacitor.
4. Run the `powerDaemon` task from `Mecanum_and_Omni/PowerController.hpp` at 1000 Hz. It updates the k1 and k2 estimates and the power limits.
5. Call `getControllerOutput(PowerObj *objs[4])` in the chassis loop after the wheel PID, as `Mecanum_and_Omni/ChassisController.cpp` does, and send the limited outputs.
6. Drive the chassis and check that predicted power converges to the power measured by the supercapacitor.
7. For swerve, fit the steering motors and wheel motors separately, disabling one group while fitting the other.
8. Set your own power target through the external interface, for example below the referee limit to charge the supercapacitor or above it to spend stored energy.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/hkustenterprize/RM2024-PowerModule/blob/main/README.md) | Chinese text with the full derivation, energy loop, link-loss handling and known weaknesses |
| `Mecanum_and_Omni/PowerController.hpp` | 1000 Hz `powerDaemon` task: parameter fitting, energy loop and power limit state |
| `Mecanum_and_Omni/PowerController.cpp` | `getControllerOutput`: splits power between wheels and solves for the maximum torque |
| `Mecanum_and_Omni/ChassisController.cpp` | Mecanum and omni chassis kinematics; shows how the power limiter is called |
| `SteeringGear/SGPowerLimitator.cpp` | Swerve power limiter for steering and wheel motors |
| `SteeringGear/SGChassisControl.cpp` | Swerve chassis kinematics and control |
| `SteeringGear/SGConfig.hpp` | Swerve configuration header |
| `Balance/AnalyticalPowerManager.cpp` | Power control for the wheel-legged balancing chassis |
| `Balance/balancePower.pdf` | Document explaining the wheel-legged method |
| `Utils/RLS.hpp` | Recursive least squares estimator |
| `Utils/Matrix.hpp` | Matrix library |
| [`videos/`](https://github.com/hkustenterprize/RM2024-PowerModule/tree/main/videos) | Clips of parameter fitting and of the charge and boost modes in matches |

## Good to know

- Motor model: P = torque*speed + k1*|speed| + k2*torque^2 + k3/n. Recursive least squares fits k1 and k2 while running, only when valid power feedback exists, so there is no hand tuning per motor type.
- When predicted power is over the limit, power is shared by wheel speed error, blending to proportional scaling when total error is small. This avoids jitter, for example when holding still on a slope. A quadratic then gives each wheel's torque cap.
- A P or PD loop on supercapacitor energy (buffer energy if that link is lost) moves the limit: up above an upper target (90%), down below a lower one. The team found the D term tends to cause oscillation. Supercapacitor output is capped at 300 W; the lowest limit is 15 W.
- Link loss: without the referee system it uses the limit for the last valid robot level; without the supercapacitor it uses buffer energy; without both it uses 0.85 of the last valid limit. A disconnected motor counts as 0 W.
- The offline supercapacitor case assumes the team's own module, which keeps charging at up to 37 W without communication. Check this logic and the 300 W cap against your hardware.
- Team-reported results: no robot lost health to over-power in the 2024 season, and a 23 kg swerve infantry and a 25 kg mecanum hero made ramp jumps reliably. Example: 80 W on a 45 W limit for up to 1 minute from 2000 J.
- Swerve gives steering motors priority, up to 80% of the power limit; wheel motors get the rest.
- Known weaknesses per the team: the robot may veer when it starts moving, wheel slip wastes power with no slip detection, and the error-based and swerve power splits could be improved.
- No build files, wiring, board list or flashing steps are listed, so plan on porting work. No license is stated; ask the team before reusing the code. Last change was 2024-09-24, so check limits against current rules.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
