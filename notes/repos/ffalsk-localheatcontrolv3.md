# LocalHeatControlV3: 17 mm barrel heat control from friction wheel speed dips (2023)

<!-- source: https://github.com/ffalsk/LocalHeatControlV3 -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: C code that counts 17 mm shots from friction wheel speed dips and stops the feeder wheel before the barrel heat limit is reached. -->

C snippets that count 17 mm shots on the robot by detecting the friction wheel speed drop at each shot, then keep a local barrel heat estimate and stop the feeder wheel near the limit. Version 3.12, shared as code in a README, not as a full firmware project. Team and robot type are not stated.

[Repository](https://github.com/ffalsk/LocalHeatControlV3) · C++ · 2023 · license: not stated · last change 2023-08-17

## What you need

- Friction wheel speed feedback over CAN (the code reads `CAN_Shoot[1].Current_Speed`)
- Feeder wheel motor with a speed PID (`PID_Trigger[0]`, `CAN_Trigger`)
- Referee system data: 17 mm speed limit, cooling rate, heat limit and current heat
- A 1000 Hz timer interrupt; the example uses TIM6 in an STM32 HAL style callback
- Operator keyboard input for the R key override (`DBUS.PC.Keyboard`)

## Build and run

1. Copy `Shoot_Fric_data_process()` from `readme.md` into your shooter code, with the header defines `MAX_HISTROY 10` and `Fliter_windowSize 5.0f`.
2. Add the globals: `heat_control = 12`, `local_heat = 0`, `One_bullet_heat = 10`, plus the referee data struct.
3. In a 1000 Hz timer callback, subtract cooling rate / 1000 from `local_heat`, clamp it at 0, apply the referee correction, then call `Shoot_Fric_data_process()`.
4. In the shooter task, set the feeder wheel speed target to 0 when heat limit minus `local_heat` is at or below `heat_control`, unless R is held.
5. Rename the motor, referee and keyboard variables to match your own firmware.
6. Record friction wheel speed while firing and adjust the detection thresholds if shots are missed or counted twice.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/ffalsk/LocalHeatControlV3/blob/main/readme.md) | Method, plots at 18 m/s and 30 m/s, and all the C source for V3.12 |
| [`3.1_to_3.11.md`](https://github.com/ffalsk/LocalHeatControlV3/blob/main/3.1_to_3.11.md) | By its name, notes on versions 3.1 to 3.11; content not reviewed |
| [`heat_test/`](https://github.com/ffalsk/LocalHeatControlV3/tree/main/heat_test) | By its name, heat test material; content not reviewed |
| [`readme.assets/`](https://github.com/ffalsk/LocalHeatControlV3/tree/main/readme.assets) | By its name, the images used in the README |

## Good to know

- Detection: a 5-sample moving average of wheel speed is differenced between consecutive samples. A shot is armed when the result falls below -1.65 x the speed limit and counted when it rises above -1.2 x the limit.
- The author chose the derivative because comparing raw speed missed some irregular bumps, while the slope of the dip was similar for every shot.
- The thresholds scale with the referee speed limit in m/s, not measured muzzle speed. They were shown at 18 m/s and 30 m/s, so other speeds need checking.
- `heat_control` is the heat margin kept in reserve. The author recommends 12 after testing, 10 for more aggressive fire, and 15 or 20 for a safer margin.
- If the referee system reports heat 15 or more above the limit, the local value is overwritten with the referee value. Smaller errors are not corrected.
- Holding R bypasses the limit for both single and continuous fire, so the operator can overheat the barrel.
- Friction wheels differ between robots. The author advises recording and analyzing wheel speed on each robot if needed.
- Only one friction wheel and one 17 mm barrel (`shooter_id1`) are handled. Dual barrels or 42 mm need changes, including the heat per shot, set here to 10.
- The README gives plots but no counting accuracy figure, build steps, or board and motor models. No license is stated, and the last change was in August 2023, so check referee field names against the current protocol.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
