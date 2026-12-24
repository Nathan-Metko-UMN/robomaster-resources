# Code tour: RM2024-PowerModule: chassis power limiting code, ENTERPRIZE (HKUST), season 2024

<!-- source: https://github.com/hkustenterprize/RM2024-PowerModule -->
<!-- section: embedded/chassis-control -->
<!-- about: C++ chassis power limiting for mecanum, omni, swerve and wheel-legged robots, with online motor loss fitting and supercapacitor energy control. -->

C++ modules that predict chassis motor power and cut torque to stay under the referee limit, for mecanum, omni, swerve and wheel-legged robots. They run under FreeRTOS on an ARM microcontroller (board not named). This is an extract from a larger codebase: no main program, drivers or build files.

[Repository](https://github.com/hkustenterprize/RM2024-PowerModule) · ENTERPRIZE (Hong Kong University of Science and Technology) · 2024 · license: not stated · commit `23613f8` of 2024-09-25 · [README notes](../repos/hkustenterprize-rm2024-powermodule.md)

## How it runs

1. Mecanum/omni start-up: `Power::init()` in `Mecanum_and_Omni/PowerController.cpp` copies your `Manager`, subscribes to two referee messages and creates the `powerDaemon` task (priority 10). Call it before the scheduler starts.
2. `powerDaemon` in `PowerController.cpp` loops with a 1 ms delay. It flags lost motors, referee system or supercapacitor, then estimates power as torque x speed + `k1`|speed| + `k2` torque^2 + `k3`.
3. The same task picks measured power: supercapacitor if online, else referee system (if the supercapacitor is empty or not used), else its own estimate. If enabled, `RLS<2>::update()` in `Utils/RLS.hpp` refits `k1` and `k2`; `k3` stays fixed.
4. `ChassisController::update()` in `Mecanum_and_Omni/ChassisController.cpp` turns target velocity into four wheel speeds, runs one PID per wheel and fills four `PowerObj` structs.
5. `getControlledOutput()` in `PowerController.cpp` predicts commanded power. The limit is your set maximum, kept between `fullMaxPower` and `baseMaxPower`. Above it, power is split by speed error (sum over 20 rad/s), commanded power (under 15) or both.
6. It then solves a quadratic for each wheel's torque, keeps the root matching the PID sign and clamps to the PID maximum. `ChassisController::update()` sends the result with `setOutput()`.
7. Swerve: `SteeringGearController::update()` in `SteeringGear/SGChassisControl.cpp` computes wheel speeds and steering angles, takes the shorter turn (reversing the wheel if needed) and runs eight PIDs.
8. `updatePowerStatus()` in `SGChassisControl.cpp` sets the power limit from the referee system and stored energy. Steering may use up to 80%; the wheels get what steering does not command.
9. Two `PowerLimitator` objects in `SteeringGear/SGPowerLimitator.cpp` scale steering and wheel currents by commanded power. `SGChassisControl.cpp` sends them with `setCurrent()`.
10. Wheel-legged: `powerControllTask` in `Balance/AnalyticalPowerManager.cpp` sets the limit. Your balance loop calls `Manager::update()`, then reads `getDecayUspeed()` and `getDecayUyaw()` to scale its torques.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/hkustenterprize/RM2024-PowerModule/blob/23613f8544a44060e91c4fc33b68c9668cfb5f3b/README.md) | Chinese derivation of the power model, parameter fitting, power sharing and the energy loop. Start here for the math. |
| [`Mecanum_and_Omni/PowerController.hpp`](https://github.com/hkustenterprize/RM2024-PowerModule/blob/23613f8544a44060e91c4fc33b68c9668cfb5f3b/Mecanum_and_Omni/PowerController.hpp) | Public API, `Manager` and `PowerObj` structs, default `k1`, `k2`, `k3`, energy targets, and power limits by robot level. |
| [`Mecanum_and_Omni/PowerController.cpp`](https://github.com/hkustenterprize/RM2024-PowerModule/blob/23613f8544a44060e91c4fc33b68c9668cfb5f3b/Mecanum_and_Omni/PowerController.cpp) | Main module: `getControlledOutput()` limits torque; `powerDaemon` handles link loss, estimates and online fitting. |
| [`Mecanum_and_Omni/ChassisController.hpp`](https://github.com/hkustenterprize/RM2024-PowerModule/blob/23613f8544a44060e91c4fc33b68c9668cfb5f3b/Mecanum_and_Omni/ChassisController.hpp) | Chassis configuration classes, axis drawing (X right, Y forward) and wheel order 0 to 3: right front, left front, left back, right back. |
| [`Mecanum_and_Omni/ChassisController.cpp`](https://github.com/hkustenterprize/RM2024-PowerModule/blob/23613f8544a44060e91c4fc33b68c9668cfb5f3b/Mecanum_and_Omni/ChassisController.cpp) | Mecanum and omni kinematics, wheel PIDs, and the call into the power controller. |
| [`Utils/RLS.hpp`](https://github.com/hkustenterprize/RM2024-PowerModule/blob/23613f8544a44060e91c4fc33b68c9668cfb5f3b/Utils/RLS.hpp) | Template class for recursive least squares, used to fit `k1` and `k2`. |
| [`Utils/Matrix.hpp`](https://github.com/hkustenterprize/RM2024-PowerModule/blob/23613f8544a44060e91c4fc33b68c9668cfb5f3b/Utils/Matrix.hpp) | Fixed-size matrix template `Matrixf` built on `arm_math.h`. Its header credits Team JiaoLong-SJTU. |
| [`SteeringGear/SGConfig.hpp`](https://github.com/hkustenterprize/RM2024-PowerModule/blob/23613f8544a44060e91c4fc33b68c9668cfb5f3b/SteeringGear/SGConfig.hpp) | Swerve wheel size, steering zero encoder values, PID gains, speed limits and energy loop gains. |
| [`SteeringGear/SGChassisControl.hpp`](https://github.com/hkustenterprize/RM2024-PowerModule/blob/23613f8544a44060e91c4fc33b68c9668cfb5f3b/SteeringGear/SGChassisControl.hpp) | `SteeringGearController` class, supercapacitor mode setters, energy targets and infantry power limits. |
| [`SteeringGear/SGChassisControl.cpp`](https://github.com/hkustenterprize/RM2024-PowerModule/blob/23613f8544a44060e91c4fc33b68c9668cfb5f3b/SteeringGear/SGChassisControl.cpp) | Swerve kinematics, steering path choice, power limit selection and motor output. |
| [`SteeringGear/SGPowerLimitator.hpp`](https://github.com/hkustenterprize/RM2024-PowerModule/blob/23613f8544a44060e91c4fc33b68c9668cfb5f3b/SteeringGear/SGPowerLimitator.hpp) | `PowerLimitator` class and the meaning of `k0` to `k3`. |
| [`SteeringGear/SGPowerLimitator.cpp`](https://github.com/hkustenterprize/RM2024-PowerModule/blob/23613f8544a44060e91c4fc33b68c9668cfb5f3b/SteeringGear/SGPowerLimitator.cpp) | Power estimate and current reduction for a group of four motors. |
| [`SteeringGear/SGUtil.hpp`](https://github.com/hkustenterprize/RM2024-PowerModule/blob/23613f8544a44060e91c4fc33b68c9668cfb5f3b/SteeringGear/SGUtil.hpp) | `Quadruple` container, unit conversion and angle wrapping. |
| [`Balance/AnalyticalPowerManager.hpp`](https://github.com/hkustenterprize/RM2024-PowerModule/blob/23613f8544a44060e91c4fc33b68c9668cfb5f3b/Balance/AnalyticalPowerManager.hpp) | Two-wheel power manager for wheel-legged robots, with fixed `k1`, `k2`, `k3`. |
| [`Balance/AnalyticalPowerManager.cpp`](https://github.com/hkustenterprize/RM2024-PowerModule/blob/23613f8544a44060e91c4fc33b68c9668cfb5f3b/Balance/AnalyticalPowerManager.cpp) | Solves for reduced speed and yaw torque while leaving leg and pitch torque alone, plus the energy loop task. |

## To run it on your robot

- Supply missing headers: `AppConfig.h`, `AbstractFeedbackMotor.hpp`, `PID.hpp`, `Math.hpp`, `SuperCapaManager.hpp`, `EnableIf.hpp`, the referee headers, and `BalancedInfantryConfig.hpp` for `Balance`. `IMU.hpp` and `Quaternion.hpp` are included but unused.
- In `AppConfig.h`, set `USE_CHASSIS_CONTROLLER`, `USE_POWER_CONTROLLER`, `USE_SUPER_CAPACITOR` and `USE_MECANUM_CHASSIS` (0 selects omni) to 1 or 0. `USE_REFEREE_SYSTEM_COMM` must be 1 or the power controller will not compile.
- Pass motors, PIDs, wheel diameter and wheel spacing (m) to `ChassisConfigs`. Your motor driver must report RPM, torque, torque constant, reduction ratio, current and output limits, and a disconnect counter. Swerve also needs steering angle in radians.
- Mecanum/omni model: give `Manager` your motors and `Division`. Defaults are `k1` 0.22, `k2` 1.2, `k3` 2.78 W. To measure `k3`, the README says to disable the chassis motors and average the reported power. Call `setMode(1)` to allow supercapacitor power.
- Swerve model: replace the constants in the `SteeringGearController` constructor in `SGChassisControl.cpp`. `k0` to `k3` are 0.741, 0.005, 12.98, 3.9 for steering and 0.214, 0.132, 3.47, 3.9 for wheels.
- Swerve geometry and gains: `SGConfig.hpp` has wheel diameter 0.105, chassis length 0.206, zero encoders 2020, 2059, 4056, 5431, and PID gains. The code that passes them to `SteeringGearController` is not included, so write it yourself.
- Wheel-legged model: `k1` 0.2, `k2` 2.8 and `k3` 3.21 are `const` members in `AnalyticalPowerManager.hpp`. No online fitting is done, so measure them for your motors.
- Supercapacitor: energy is read on a 0 to 255 scale, with 2100 J as full in the mecanum/omni and swerve code, and up to 300 W extra output. These numbers are written separately in the `PowerController`, `SteeringGear` and `Balance` files.

## Worth reusing

- `getControlledOutput()` in `PowerController.cpp`: four-wheel torque limiting. Needs the `Manager` data and motor feedback calls.
- `PowerLimitator` in `SteeringGear/SGPowerLimitator.cpp`: smallest version of the limiter, for any four motors with known constants. Needs `SGUtil.hpp`, a motor class and a PID class.
- `RLS` in `Utils/RLS.hpp`: general online parameter fitting. Needs `Matrix.hpp`, `arm_math.h` and FreeRTOS.
- `Manager::update()` in `Balance/AnalyticalPowerManager.cpp`: power limiting that keeps leg and pitch torque intact on a two-wheel robot. The math is easy to separate from the task.
- Link-loss logic in `powerDaemon`: switches between supercapacitor, referee and estimated power. Depends on your supercapacitor and referee drivers.

## Watch out

- License: the library index lists this as technical exchange only, and `Utils/Matrix.hpp` says all rights reserved by Team JiaoLong-SJTU. Ask before reusing the code.
- About 6,200 characters of `PowerController.cpp` were not read for this tour: the part of `powerDaemon` between the link checks and the power estimate. It should contain the code that sets `fullMaxPower` and `baseMaxPower`, so read it directly.
- With the supercapacitor offline, energy is integrated using an integer division of ticks by `configTICK_RATE_HZ`. For steps under one second this gives 0, so the estimate can only jump to 0 or 2100 J (`PowerController.cpp`, `SGChassisControl.cpp`).
- Swerve: if the referee system has never connected, the saved robot level is 0 and `updatePowerStatus()` reads outside the power limit table. Start `LATEST_FEEDBACK_JUDGE_ROBOT_LEVEL` at 1.
- Swerve: `capMode` has no initial value, `setLowPowerChargingEnabled()` has no effect, and no `subscribeMessage()` call appears for its referee messages. Reduced currents are also not clamped to a maximum.
- Swerve: the yaw term is divided by wheel radius twice, so `targetVw` is not plain rad/s. Check the real spin speed before trusting `SG_RC_MAX_ANGULAR_VEL` (15.0).
- Wheel-legged: if `Uyaw` is exactly 0 while over the limit, the code divides by zero and drives speed torque toward zero. With no supercapacitor it uses the referee limit with no margin or link check.
- `Manager` ignores its `lambda_` argument (0.99999 is hard-coded), and `ChassisController` never applies its acceleration limits. With omni wheels, `getMeasuredVelocity()` returns X with the opposite sign to the target.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
