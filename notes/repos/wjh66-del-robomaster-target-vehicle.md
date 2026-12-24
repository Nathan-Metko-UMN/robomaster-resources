# RoboMaster TargetVehicle v1.0: firmware for a moving, rotating practice target

<!-- source: https://github.com/WJH66-del/robomaster-target-vehicle -->
<!-- section: mechanical/field-props -->
<!-- about: Type C board firmware for a remote-controlled practice target that slides on two M3508 motors and spins on a third; manual control only, no CAD. -->

Firmware for a practice target rig: two M3508 motors slide it sideways and one M3508 spins the target face, all driven by hand from a DJI DBUS remote. The author reports v1.0 working on the real rig on 2026-08-08. Automatic motion is not implemented. Team not stated.

[Repository](https://github.com/WJH66-del/robomaster-target-vehicle) · C · license: MIT · last change 2026-08-08

## What you need

- RoboMaster Type C development board (STM32F407)
- 3 x M3508 motors with C620 ESCs: two for sliding, one for rotation
- DJI remote and receiver using DBUS
- Keil (project file is .uvprojx; version not stated)
- FreeRTOS (folder included in the repository)
- USB-TTL serial adapter and VOFA+ on a PC, for the first-start checks and live plots; not part of the control path

## Build and run

1. Wire the motors: slide motor M1 on CAN1 with feedback ID `0x201`, slide motor M2 on CAN1 with `0x202`, rotation motor M3 on CAN2 with `0x203`. Connect the receiver to the onboard DBUS port.
2. In `TARGET_VEHICLE/tv_config.h`, set `TV_ALLOW_MOTOR_OUTPUT` to `0U` for the first test on new hardware or wiring.
3. Open `USER/TargetVehicle_v1.0.uvprojx` in Keil, build and flash.
4. Connect TXD and GND of the 4-pin port marked UART2 on the board case to RX and GND of the USB-TTL adapter. In VOFA+ choose JustFloat, 460800 baud, 8 data bits, no parity, 1 stop bit.
5. Check that `remote_fresh` (channel 12) and `all_motors_fresh` (channel 13) read 1. Move CH2 and CH3, then turn the mechanism by hand and confirm that all three feedback speeds change.
6. Set `TV_ALLOW_MOTOR_OUTPUT` back to `1U` and reflash. Start with low speed limits and small stick movements, and confirm target and feedback rpm have the same sign on each motor.
7. Operate with SW2 in the middle for manual mode: CH2 slides the rig, CH3 rotates the face. SW2 down stops all three motors. SW2 up is reserved for auto mode and also keeps them stopped.
8. Raise the limits step by step to the author's values: 800 rpm for sliding and 1500 rpm for rotation (motor rpm).

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/WJH66-del/robomaster-target-vehicle/blob/main/README.md) | Controls, wiring, parameters, VOFA+ channel list and first-start procedure (Chinese) |
| `TARGET_VEHICLE/tv_config.h` | All user settings: speed limits, motor directions, PID gains, current limit, timeouts |
| [`TARGET_VEHICLE/`](https://github.com/WJH66-del/robomaster-target-vehicle/tree/main/TARGET_VEHICLE) | Application code for the target rig |
| `tv_control.c` | One control cycle: input snapshot, freshness check, output permission, target speed, PID |
| `tv_motor.c` | M3508 CAN feedback parsing and current commands |
| `tv_remote.c` | DBUS reception by DMA with idle-line detection, and remote parsing |
| `tv_vofa.c` | Debug data sent to VOFA+; not part of the control path |
| `tv_task.c` | FreeRTOS control task scheduling |
| `USER/TargetVehicle_v1.0.uvprojx` | Keil project file |
| [`CODE_GUIDE_CN.md`](https://github.com/WJH66-del/robomaster-target-vehicle/blob/main/CODE_GUIDE_CN.md) | Design details of the code (Chinese) |
| [`RELEASE_NOTES_v1.0.md`](https://github.com/WJH66-del/robomaster-target-vehicle/blob/main/RELEASE_NOTES_v1.0.md) | Release notes for v1.0 |
| [`tests/`](https://github.com/WJH66-del/robomaster-target-vehicle/tree/main/tests) | Tests; contents not described in the README |

## Good to know

- No physical left/right hard stops, software travel limits, or full stall and overheat protection. The operator must keep the rig inside its track.
- Not included: automatic back-and-forth motion, automatic or random rotation, encoder position control, and position synchronization between the two slide motors.
- Output is gated on fresh data: the timeout is 50 ms for the remote and 20 ms for motor feedback. VOFA+ channel 11 (`stop_reason`) is nonzero when a condition is holding the motors stopped.
- Each motor has its own speed PID with a 2 ms control period. Kp is 8.0 for sliding and rotation, and the PID current command is limited to 3000 (unit not stated).
- The port marked UART2 on the board case is actually USART1_TX (PA9) on the MCU. DBUS uses USART3_RX (PC11).
- If a motor turns the wrong way, change only its `*_DIRECTION` value in `tv_config.h`. Defaults are +1 for M1, -1 for M2 and +1 for M3. If target and feedback rpm have opposite signs, stop at once and do not raise Kp.
- The README does not give the Keil version, compiler, flashing tool or debug probe.
- No CAD, parts list, track dimensions or wiring diagram appears in the README or top-level file list, so the mechanical rig must be designed separately.
- MIT license. The repository was created and last changed on the same day, 2026-08-08.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
