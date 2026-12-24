# omni-hole-infantry: omni wheel infantry firmware with tunnel mode (TUT-TeamNirvana)

<!-- source: https://github.com/TUT-TeamNirvana/omni-hole-infantry -->
<!-- section: embedded/robot-code -->
<!-- about: FreeRTOS firmware for a two-board STM32F407 omni wheel infantry, with a one-key tunnel mode that levels pitch, blocks firing and caps speed at 55%. -->

Embedded control firmware for an omni wheel infantry that drives through the tunnel, published under the GitHub account TUT-TeamNirvana. It runs FreeRTOS on two STM32F407 C boards, one for the chassis and one for the gimbal. Supercapacitor and power limit code exists but is switched off by default.

[Repository](https://github.com/TUT-TeamNirvana/omni-hole-infantry) · C · Nirvana (Tianjin University of Technology) · license: MIT · last change 2026-12-19

## What you need

- 2x STM32F407 C board (one chassis, one gimbal), linked over CAN2
- 4x M3508 motors for the omni wheels
- 2x M3508 for the friction wheels and 1x M2006 for the feeder wheel
- 2x DM-J4310 motors: one pitch, one yaw
- DT7 remote, the input the README prioritizes for testing; keyboard and mouse mappings are also defined
- Referee system serial connection to USART6 on the chassis board
- Optional: onboard computer for auto-aim over USB CDC using `sp_vision_protocol`
- Optional: supercapacitor on the chassis board's CAN2 (IDs `0x061`/`0x051`)
- CMake to build; gcc on the PATH and PowerShell for the PC unit tests

## Build and run

1. Chassis board firmware: `cmake --preset Debug`, then `cmake --build --preset Debug`.
2. Gimbal board firmware without vision: `cmake --preset Gimbal-Debug`, then `cmake --build --preset Gimbal-Debug`.
3. Gimbal board firmware with USB vision: `cmake --preset Gimbal-Vision-Debug`, then `cmake --build --preset Gimbal-Vision-Debug`.
4. Run the PC unit tests: `powershell -ExecutionPolicy Bypass -File tests/control/run_hole_infantry.ps1`.
5. Tune the gimbal and shooter in `application/robot_param_omni_gimbal.h` and the chassis in `application/robot_param_omni_infantry.h`. Tune the yaw motor's inner speed loop in the DM motor vendor's PC tool.
6. On the DT7, right switch: down = disabled, middle = chassis follows gimbal, up = spinning. Left switch: down = manual, middle = auto-aim allowed, up = tunnel mode.
7. On the DT7 dial: up starts the friction wheels, fully up fires, down stops the friction wheels. On the keyboard, `V` toggles tunnel mode, `F` spinning and `R` the friction wheels.
8. After testing on the robot, set `SUP_CAP_ENABLE`, `CHASSIS_POWER_LIMIT_ENABLE` and `REFEREE_POWER_LIMIT_ENABLE` to `1` as needed.

## Where things are

| Path | What is there |
|---|---|
| `application/robot_param_omni_gimbal.h` | Gimbal board settings: yaw, pitch, friction wheel and feeder wheel loops |
| `application/robot_param_omni_infantry.h` | Chassis board settings: wheel PID, body speed and heading loops, power switches |
| `application/robot_cmd/` | Central command logic that decides modes, including tunnel mode |
| `application/chassis/` | Omni wheel chassis control |
| `application/gimbal/` | Yaw and pitch control |
| `application/shoot/` | Friction wheels, feeder wheel jam handling, barrel heat protection |
| `modules/can_comm/board_link.h` | CAN2 protocol between the two boards |
| `modules/remote/control_input.h` | All DT7, keyboard and mouse mappings |
| `modules/motor/` | DJI and DM motor drivers, plus the pitch motor interface |
| `modules/super_cap/` | Supercapacitor driver and chassis power limiting |
| [`tests/`](https://github.com/TUT-TeamNirvana/omni-hole-infantry/tree/main/tests) | PC unit tests for tunnel mode, messaging and cascaded PID |
| [`GLOSSARY.md`](https://github.com/TUT-TeamNirvana/omni-hole-infantry/blob/main/GLOSSARY.md) | Project glossary (content not reviewed) |

## Good to know

- Tunnel mode holds pitch at a level target (default 0.0 rad), ignores manual pitch, blocks auto-aim and firing, stops spinning, aligns the chassis with the gimbal and caps drive speed at 55%.
- Tunnel mode is software only. The README does not describe the robot's mechanical design, dimensions or tunnel clearance.
- Code is split into `bsp`, `modules` and `application`. Application parts exchange data through an in-memory publish/subscribe message center that does not allocate heap memory.
- The pitch DM-J4310 is driven by torque commands in MIT mode, with gravity feedforward. The yaw DM-J4310 uses its built-in speed mode.
- Body speed, rotation rate and heading hold loops each have their own 0/1 switch, so they can be brought up one at a time.
- To port it, check motor CAN IDs, PID gains, gravity feedforward and the level pitch angle. A different pitch motor should go behind `modules/motor/pitch_actuator.[ch]`.
- Not finished: control over the video link (`0x0304` / VT03) has only a reserved interface, and the custom referee UI is planned for a second phase.
- The README gives no flashing steps, compiler version, wiring diagram or measured results. OpenOCD configs for DAP and J-Link probes are in the top folder.
- MIT license. The repository was created and last changed on 2026-12-19, and no season or competition use is stated.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
