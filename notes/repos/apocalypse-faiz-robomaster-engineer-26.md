# Robomaster-Engineer_26: 7-joint engineer arm firmware, STM32F405 (team not stated, 2026)

<!-- source: https://github.com/Apocalypse-Faiz/Robomaster-Engineer_26 -->
<!-- section: embedded/engineer-control -->
<!-- about: STM32F405 firmware for a 7-joint engineer arm with gravity compensation, smooth trajectories and a vision link; a full build needs the private SRML library. -->

STM32F405 firmware for a RoboMaster engineer with a 7-joint arm, gripper, telescoping gimbal and chassis link. It covers operator, action-sequence and vision control. The team is not named. The public code does not build fully, because the lab's internal SRML library is left out.

[Repository](https://github.com/Apocalypse-Faiz/Robomaster-Engineer_26) · C · 2026 · license: not stated · last change 2026-10-18

## What you need

- STM32F405RGTx main controller (Cortex-M4F)
- Keil MDK with Arm Compiler 6 and the STM32F4 device pack
- STM32 HAL and FreeRTOS (1000 Hz tick)
- SRML, a private lab library, restored locally in `SRML/`
- Joint motors on CAN1/CAN2 that accept torque commands (models not stated in the README)
- UART links to the remote control, referee system and chassis board
- Onboard computer on USB CDC for vision control

## Build and run

1. Get a compatible version of SRML with its owner's permission and place it in `SRML/` at the project root. Keep the ignore rule so it is not published.
2. Install the STM32F4 device pack in Keil MDK, open `MDK-ARM/Template.uvprojx`, and keep the project's AC6 and FPU settings.
3. Check CAN motor IDs, feedback units, joint directions, mounting zero points, reduction ratios and soft joint limits against your arm.
4. Replace link masses, centers of mass, lengths, inertia and payload with your own values. Check both gravity gain sets: `gravity_J2` to `gravity_J7` (controller mode) and `NON_CONTROLLER_GRAVITY_GAIN` (other modes).
5. Test each axis alone for direction and for correct disable behavior, then check that the arm holds still against gravity.
6. Add trajectory speed and acceleration feedforward one term at a time. Leave the zero compensation coefficients at zero until you have identified them.
7. Log target and actual joint position and speed, feedback and feedforward torque, saturation, CRC errors, dropped bytes and timeouts.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Apocalypse-Faiz/Robomaster-Engineer_26/blob/main/README.md) | Derivations, control structure, protocol and porting checks (Chinese, with equations) |
| `USP/Application/Compension/Compension.cpp` | Gravity, friction, back-EMF and J1 inertia compensation |
| `USP/Application/Actuators_Space/Motor/Motor.cpp` | Cascaded position and speed loops, torque summing and limits |
| `USP/Application/System_DataPool.cpp` | Control and feedforward gains, one trajectory planner per joint |
| `USP/Application/Joint_Space/Traj/cqc.h` | Cubic-quintic-cubic trajectory planner |
| `USP/Application/Joint_Space/Joint/Joint.cpp` | Joint layer: planner takeover and soft limits |
| `USP/Application/StateMachine` | Top-level states plus energy unit pickup and exchange logic |
| `USP/Middlewares/StateMachine_Kit/hfsm.h` | Hierarchical state machine with enter, action and exit callbacks |
| `USP/Application/Communication/VisualCom.h` | 67-byte vision packet; decoding is in `VisualCom.cpp` |
| `USP/Application/Service_Communication.cpp` | Communication queues and interrupt interfaces |
| `MDK-ARM/Template.uvprojx` | Keil project file |
| `docs/legacy-template-guide.md` | Guide kept from the original project template |

## Good to know

- No license is stated, and the README says SRML needs authorization. Without SRML, the repository is mainly useful as a reference for the arm math, trajectory code and state machine.
- Gravity compensation covers J2 to J7; J1 is a vertical yaw axis and needs none. Wrist mass is split into three bodies (0.490, 0.397 and 1.072 kg) so each joint carries only the mass beyond it.
- Link lengths are 0.300, 0.150 and 0.097 m. The README says masses, centers of mass and some lengths are still estimates or await calibration.
- Back-EMF, Coulomb and viscous friction coefficients are all zero, and `inertia_J1` is 0. These terms are wired in but add no torque by default.
- The position loop is PID, but the speed loop is P only because `setPidParameters()` zeroes its I and D. Motor and state machine tasks request a 1 ms period; worst-case timing is not given.
- Trajectory segments split time 15/70/15 percent into cubic, quintic and cubic parts. There is no obstacle avoidance, collision check, time optimization or speed, acceleration or jerk limit solver.
- Vision frames are 67 bytes: header `FE EE`, little-endian sequence number, command flag, 7 joint and 7 torque floats, chassis height, CRC16 (init `0xFFFF`, polynomial `0xA001`, low byte first). Pickup mode has a link timeout of about 100 ms.
- A valid vision frame does not give the vision computer control: in pickup mode the operator must first press Z. Completion, failure and auto-retry branches in the exchange code are commented out.
- The README gives no measured tracking or holding results, and no mechanical drawings, wiring diagram or vision-side code are mentioned.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
