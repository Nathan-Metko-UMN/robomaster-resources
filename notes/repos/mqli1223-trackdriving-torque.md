# TrackDriving Firmware: STM32F427 tracked chassis control for two M2006 motors

<!-- source: https://github.com/mqLi1223/TrackDriving-torque -->
<!-- section: embedded/chassis-control -->
<!-- about: STM32F427 Keil firmware for a twin-track chassis with two M2006 motors and C610 ESCs, with speed PID and direct torque modes over UART. -->

Embedded firmware for a twin-track chassis that drives two RoboMaster M2006 P36 motors through C610 ESCs. It offers a speed mode and a direct wheel torque mode, both commanded over UART by an onboard computer. The README names no team, season or specific RoboMaster robot.

[Repository](https://github.com/mqLi1223/TrackDriving-torque) · C · license: not stated · last change 2026-08-29

## What you need

- STM32F427 main controller (board model not stated)
- 2 x RoboMaster M2006 P36 geared brushless motors
- 2 x RoboMaster C610 ESCs, set to ID 1 (left) and ID 2 (right)
- CAN1 motor bus at 1 Mbps
- Onboard computer on USART6, 115200 baud, 8-N-1
- Remote control receiver on USART1 (model not stated)
- Keil MDK-ARM (version not stated)

## Build and run

1. Set the left C610 to ID 1 (feedback CAN ID `0x201`) and the right C610 to ID 2 (feedback `0x202`), and connect both to CAN1.
2. Connect the onboard computer to USART6 at 115200 baud, 8-N-1.
3. Review torque settings in `Inc/torque_control.h` and speed settings in `Inc/diff_control.h`.
4. Open `MDK-ARM/demo.uvprojx` in Keil MDK-ARM and build. The output is `MDK-ARM/demo/demo.hex`.
5. Flash `demo.hex` to the STM32F427. The README does not name a programmer or flashing tool.
6. After power-up the firmware is in speed mode. Send linear and angular velocity in `0x5A` command frames; feedback returns in `0xA5` frames.
7. For torque mode, follow `TORQUE_PROTOCOL.md`: enter the mode explicitly, complete the zero-torque handshake, enable, then send right and left wheel torque targets.

## Where things are

| Path | What is there |
|---|---|
| [`TORQUE_PROTOCOL.md`](https://github.com/mqLi1223/TrackDriving-torque/blob/main/TORQUE_PROTOCOL.md) | Full torque UART protocol: frames, commands, CRC, sequence rules, fault bits, startup handshake and timeouts |
| `Inc/torque_control.h` | Main torque control parameters |
| `Inc/diff_control.h` | Main speed control parameters |
| `Src/main.c` | Peripheral setup, main loop and mode scheduling |
| `Src/torque_control.c` | Torque state machine, torque-to-current conversion, limits and safety interlocks |
| `Src/diff_control.c` | Left and right wheel speed calculation, speed PID and drive enable |
| `Src/torque_protocol.c` | Torque command parsing, CRC, sequence numbers and ACK |
| `Src/protocol_parser.c` | Parser for the original 0x5A speed commands |
| `Src/telemetry.c` | Speed feedback and torque status feedback |
| `MDK-ARM/bsp/bsp_can.c` | C610 message sending, feedback parsing and CAN diagnostics |
| `MDK-ARM/bsp/pid.c` | PID implementation |
| `MDK-ARM/demo.uvprojx` | Keil project file |

## Good to know

- The two modes are mutually exclusive and never drive the motors at the same time. Switching modes clears earlier commands.
- Torque mode bypasses the speed PID and converts wheel torque targets directly to C610 current commands, sent on CAN ID `0x200`. Direction is configurable separately for each side.
- Torque mode limits both current and its rate of change. Command timeout, motor feedback timeout and CAN or UART faults cut torque to zero; faults latch until cleared manually.
- Torque frames start with `0x5B 0xB5` (command), `0x5C 0xC5` (status, sent at 50 Hz) and `0x5D 0xD5` (ACK). They use CRC16-Modbus, little-endian fields and IEEE 754 float32.
- Torque targets are listed as right wheel first, then left. Check the field order in `TORQUE_PROTOCOL.md` before writing the sender.
- The README gives no numeric current limits, timeout lengths, PID gains, track dimensions or test results. Look for the settings in the two parameter headers and tune them for your chassis.
- The README does not describe the original `0x5A`/`0xA5` speed frame layout. Read `Src/protocol_parser.c` and `Src/telemetry.c` for it.
- No wiring diagram, board model, onboard computer code or flashing instructions are mentioned.
- No license is stated. The repository was created and last changed on 2026-08-29.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
